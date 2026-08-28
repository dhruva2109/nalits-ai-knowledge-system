from pathlib import Path

from .knowledge_base import KnowledgeBase
from .retriever import Retriever


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    data_dir = project_root / "data"

    chunks = KnowledgeBase(data_dir).load()
    retriever = Retriever(chunks)

    print("AI-Ready Knowledge System")
    print("Ask a question about the knowledge base. Type 'exit' to quit.\n")

    while True:
        question = input("Question: ").strip()

        if question.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        if not question:
            print("Please enter a question.\n")
            continue

        print()
        print(retriever.answer(question))
        print()


if __name__ == "__main__":
    main()
