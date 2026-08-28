# AI-Ready Knowledge System

A small Python knowledge-base assistant for answering employee questions from supplied Markdown documents.

## Approach

This prototype uses TF-IDF retrieval rather than an LLM or vector database.

Flow:

1. Load Markdown documents from `data/`.
2. Split documents into paragraph/section chunks.
3. Build a TF-IDF index over the chunks.
4. Compare the user's question with each chunk using cosine similarity.
5. Return the most relevant answer text and its source file/section.
6. Refuse to answer when the best match is below a conservative relevance threshold.

This keeps the prototype deterministic, inexpensive, easy to test, and easy to explain.

## Requirements

- Python 3.10+
- pip

## Installation

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Run

```bash
python -m src.main
```

Then enter a question, for example:

```text
How many days of annual leave do employees get?
```

Type `exit` to stop.

## Run tests

```bash
pytest -q
```

## Project structure

```text
ai-knowledge-system/
├── README.md
├── AI_USAGE.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── knowledge_base.py
│   ├── retriever.py
│   └── main.py
├── tests/
│   ├── test_knowledge_base.py
│   └── test_retriever.py
└── data/
    ├── holiday_policy.md
    ├── working_arrangements.md
    └── it_support.md
```

## Important note about the data

The files currently in `data/` are small demonstration documents so the project can be run and tested immediately. Before submitting, replace them with the official knowledge-base documents supplied by NALITS, preserving the source filenames where practical.

Do not invent company policy when the supplied knowledge base does not contain an answer.

## Handling unknown questions

If the highest retrieval score is below the configured threshold, the application says that it cannot find enough evidence in the knowledge base. This is preferable to producing a confident but unsupported answer.

## Assumptions

- The knowledge base consists of Markdown/text documents.
- Headings beginning with `#` are treated as section context.
- Blank-line-separated blocks are treated as searchable chunks.
- TF-IDF is sufficient for a small prototype.
- Source attribution is more important than producing a fluent unsupported answer.

## Limitations

- TF-IDF is lexical, so it can miss semantically similar wording.
- There is no persistent vector database.
- There is no authentication or web API.
- The current CLI is intentionally simple.
- The demo data is not the official NALITS knowledge base.

## What I would improve with more time

1. Add a richer document parser and better chunking.
2. Evaluate retrieval quality with a small labelled question set.
3. Add semantic embeddings alongside lexical retrieval.
4. Add a simple API/web interface.
5. Add structured logging, monitoring, and deployment configuration.

## Production question

If I had another two weeks to turn this prototype into a production system used by 1,000 employees, the first five improvements would be:

1. **Evaluate and improve retrieval quality** — create representative questions and expected source sections, then measure recall/precision before changing the retrieval stack.
2. **Add semantic retrieval and hybrid search** — combine embeddings with lexical search so the system handles both exact policy terminology and natural-language questions.
3. **Add security and access control** — authenticate employees and ensure users can only retrieve documents they are authorised to see.
4. **Add an API, observability and reliability controls** — expose a stable service interface and add structured logs, metrics, tracing, timeouts and health checks.
5. **Introduce a controlled answer-generation layer** — optionally use an LLM only after retrieval, requiring it to answer from retrieved evidence and expose the supporting sources; add evaluation and guardrails before production use.
