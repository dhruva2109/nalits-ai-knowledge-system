# AI Usage

I used ChatGPT as an engineering assistant while developing this take-home challenge.

## What I used AI for

- Breaking the challenge requirements into smaller engineering tasks.
- Comparing simple retrieval approaches such as keyword search and TF-IDF.
- Reviewing the proposed project structure.
- Generating an initial test plan and identifying edge cases.
- Reviewing documentation wording and repository organisation.

## Example of changing an AI suggestion

An initial AI-assisted direction was to build a full RAG application using an LLM, embeddings, and a vector database.

I did not use that approach for the core prototype.

### Why I changed it

The challenge explicitly says that an LLM, RAG framework, vector database, or other specific AI technology is not required. The stated goal is a small, explainable prototype, and the suggested time budget is 2–4 hours.

### What I changed

I chose TF-IDF retrieval with source-aware chunks instead. This gives deterministic retrieval, avoids API keys and external model dependencies, keeps the project easy to run locally, and makes the decision easier to test and explain.

I would consider hybrid lexical + semantic retrieval as a later improvement after measuring retrieval quality.

## Human verification

AI-generated suggestions were reviewed and adapted rather than copied blindly. The final implementation decisions were made against the challenge requirements, with tests used to verify important behaviour.
