# AI-04 - Classification Service

Model: llama3.2:3b (CPU, Ollama, temperature 0).
Endpoint: POST /classify. Accepts title and optional abstract.
Returns one sector: S01-S12 or OTHER. No database writes.
Taxonomy and API contract remain subject to team approval.

## Run from repository root
pip install -r ai/requirements-classify.txt
ollama pull llama3.2:3b
python -m uvicorn ai.classify:app --host 127.0.0.1 --port 8001

Swagger: http://127.0.0.1:8001/docs

## Tests
python -m pytest tests/test_classify.py -q

Results (2026-12-27): 28 automated tests passed.
Live smoke test: first 20 titled works from works_200.json,
title-only requests, 20/20 valid API outputs.
This measures output validity, not classification accuracy.
