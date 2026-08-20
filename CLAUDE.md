# Project: hybrid-search

## Stack
- Python 3.x, Qdrant (Docker) or ChromaDB, sentence-transformers, rank-bm25 or FastEmbed sparse
- Tests: pytest

## Conventions
- Type hints on all function signatures
- Ingestion in `ingest/`, retrieval/fusion logic in `retrieval/`, API in `api/`

## HILP rules
- Today's drill is a controlled experiment (see "Fire-and-Forget" plan file) — 
  Task A is deliberately UNSUPERVISED (no plan mode, accept everything). 
  Task B is the normal full-HILP process (plan approval, diff review, verification).
- After Task A completes, do NOT fix or clean it up — leave it as-is for comparison.