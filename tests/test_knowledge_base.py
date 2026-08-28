from src.knowledge_base import KnowledgeBase


def test_loads_markdown_chunks(tmp_path):
    (tmp_path / "policy.md").write_text(
        "# Leave\n\nEmployees receive 25 days of annual leave.",
        encoding="utf-8",
    )

    chunks = KnowledgeBase(tmp_path).load()

    assert len(chunks) == 1
    assert chunks[0].source == "policy.md"
    assert chunks[0].section == "Leave"
    assert "25 days" in chunks[0].text


def test_empty_knowledge_base_raises(tmp_path):
    try:
        KnowledgeBase(tmp_path).load()
    except ValueError as exc:
        assert "No Markdown" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
