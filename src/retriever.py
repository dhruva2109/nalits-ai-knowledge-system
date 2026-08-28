from dataclasses import dataclass
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .knowledge_base import DocumentChunk


@dataclass(frozen=True)
class SearchResult:
    chunk: DocumentChunk
    score: float


class Retriever:
    def __init__(
        self,
        chunks: list[DocumentChunk],
        threshold: float = 0.12,
    ):
        if not chunks:
            raise ValueError(
                "Retriever requires at least one knowledge-base chunk"
            )

        self.chunks = chunks
        self.threshold = threshold

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
        )

        self.matrix = self.vectorizer.fit_transform(
            chunk.text for chunk in chunks
        )

    @staticmethod
    def _meaningful_words(text: str) -> set[str]:
        """Return useful words while ignoring common filler words."""

        words = re.findall(
            r"\b[a-zA-Z]{3,}\b",
            text.lower(),
        )

        stop_words = {
            "what",
            "where",
            "when",
            "which",
            "who",
            "whom",
            "whose",
            "does",
            "doing",
            "did",
            "how",
            "many",
            "much",
            "can",
            "could",
            "would",
            "should",
            "will",
            "the",
            "this",
            "that",
            "company",
            "companies",
            "employees",
            "employee",
            "policy",
            "please",
            "tell",
            "give",
            "about",
            "there",
            "their",
            "they",
            "them",
            "you",
            "your",
            "are",
            "was",
            "were",
            "have",
            "has",
            "had",
            "for",
            "from",
            "with",
            "into",
            "does",
        }

        return {
            word
            for word in words
            if word not in stop_words
        }

    def _has_meaningful_overlap(
        self,
        question: str,
        chunk: DocumentChunk,
    ) -> bool:
        """
        Check whether the question contains at least one
        specific term that is supported by the knowledge chunk.

        Generic terms such as 'leave', 'policy', and 'employee'
        are ignored because they can create false matches.
        """

        question_words = self._meaningful_words(question)
        chunk_words = self._meaningful_words(chunk.text)

        overlap = question_words.intersection(chunk_words)

        generic_terms = {
            "leave",
            "work",
            "working",
            "company",
            "employee",
            "employees",
            "policy",
            "process",
            "support",
            "issue",
            "issues",
            "problem",
            "problems",
            "request",
            "requests",
        }

        specific_overlap = overlap - generic_terms

        return bool(specific_overlap)

    def search(
        self,
        question: str,
        top_k: int = 3,
    ) -> list[SearchResult]:

        question = question.strip()

        if not question:
            return []

        query_vector = self.vectorizer.transform(
            [question]
        )

        scores = cosine_similarity(
            query_vector,
            self.matrix,
        ).ravel()

        ranked = sorted(
            enumerate(scores),
            key=lambda item: item[1],
            reverse=True,
        )[:top_k]

        results = []

        for index, score in ranked:
            chunk = self.chunks[index]

            # First check the minimum similarity score.
            if score < self.threshold:
                continue

            # Then check whether the question contains
            # meaningful terms supported by this chunk.
            if not self._has_meaningful_overlap(
                question,
                chunk,
            ):
                continue

            results.append(
                SearchResult(
                    chunk=chunk,
                    score=float(score),
                )
            )

        return results

    def answer(self, question: str) -> str:
        results = self.search(
            question,
            top_k=1,
        )

        if not results:
            return (
                "I couldn't find enough evidence in the "
                "knowledge base to answer that question. "
                "Please check the relevant company "
                "documentation."
            )

        result = results[0]

        return (
            f"Answer:\n"
            f"{result.chunk.text}\n\n"
            f"Source:\n"
            f"{result.chunk.source} — "
            f"{result.chunk.section}\n"
            f"Relevance score: {result.score:.2f}"
        )