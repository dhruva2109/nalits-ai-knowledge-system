from src.knowledge_base import DocumentChunk
from src.retriever import Retriever


def build_retriever():
    chunks = [
        DocumentChunk(
            text="Employees receive 25 days of annual leave.",
            source="holiday_policy.md",
            section="Annual Leave",
        ),
        DocumentChunk(
            text="Employees should report laptop hardware or software problems "
                 "to the IT service desk.",
            source="it_support.md",
            section="Laptop Problems",
        ),
        DocumentChunk(
            text="Employees may work remotely on Fridays where this has been "
                 "agreed with their manager.",
            source="working_arrangements.md",
            section="Working Arrangements",
        ),
    ]

    return Retriever(chunks, threshold=0.10)


def test_returns_relevant_source():
    retriever = build_retriever()

    results = retriever.search(
        "How many days of leave do I get?",
        top_k=1,
    )

    assert results
    assert results[0].chunk.source == "holiday_policy.md"


def test_laptop_question_returns_correct_source():
    retriever = build_retriever()

    results = retriever.search(
        "Where do I report a laptop problem?",
        top_k=1,
    )

    assert results
    assert results[0].chunk.source == "it_support.md"


def test_remote_work_question_returns_correct_source():
    retriever = build_retriever()

    results = retriever.search(
        "Can I work remotely on Friday?",
        top_k=1,
    )

    assert results
    assert results[0].chunk.source == "working_arrangements.md"


def test_unknown_question_returns_no_results():
    retriever = build_retriever()

    results = retriever.search(
        "What is the company's maternity leave policy?",
        top_k=1,
    )

    assert results == []


def test_unknown_relocation_policy_returns_no_results():
    retriever = build_retriever()

    results = retriever.search(
        "What is the company's relocation policy?",
        top_k=1,
    )

    assert results == []


def test_answer_contains_source():
    retriever = build_retriever()

    answer = retriever.answer(
        "Where do I report a laptop problem?"
    )

    assert "it_support.md" in answer
    assert "Laptop Problems" in answer


def test_unknown_answer_explains_missing_evidence():
    retriever = build_retriever()

    answer = retriever.answer(
        "What is the company's maternity leave policy?"
    )

    assert "couldn't find enough evidence" in answer


def test_empty_question_returns_no_results():
    retriever = build_retriever()

    results = retriever.search("")

    assert results == []