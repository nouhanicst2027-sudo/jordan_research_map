# AI-02: Jordan Research Map API Contract

Status: Draft for review by Batool and Ayman. The analytics routes below are proposals; AI-04 implements the separate classification prototype. This revision aligns the contract with BIT-01 v0.3 and the BIT-05 dashboard while retaining the existing response shapes. The JSON fixtures are synthetic examples for testing the dashboard and classification integration.
## Scope

- `GET /health`: align with Batool's DS-02 FastAPI bootstrap.
- `GET /analytics/publications-by-year`: K1, for Ayman's line chart.
- `GET /analytics/publications-by-sector`: K2, for Ayman's bar chart.
- `POST /classify`: single-work classification, implemented later in AI-04.
- Other KPIs, batch classification and semantic search are outside this first draft.

All successful responses are JSON with HTTP 200. The dashboard can swap each endpoint response with its matching fixture without transforming keys or types. The underlying data source is the project's curated Jordan-related research dataset, not an on-demand OpenAlex query.

## GET /health

Example: `GET /health`. Returns `{"status":"ok"}` if the server is reachable; does not assert that the database or Ollama is healthy.

Fixture: [response](../data/fixtures/health.response.json).

## GET /analytics/publications-by-year (K1)

Example: `GET /analytics/publications-by-year?year_from=2023&year_to=2024`.

Optional integer query parameters `year_from` and `year_to` are inclusive. The project population is restricted to publication years 2016–2026 (inclusive), in Arabic or English, after DS-05 cleaning and deduplication. Omitted bounds use the corresponding project boundary for filtering; the response still echoes the supplied bounds (null if omitted) as `publication_year_from` and `publication_year_to`. Reversed or explicitly out-of-scope bounds return 422. Sector and language query filters are not part of this revision.

Return `total_works` and `items`, ordered by `publication_year` ascending. Each item contains an integer year and `work_count` (distinct work IDs in that year). Return only years present in the filtered data. A missing year means the API returned no data for that year, not that Jordan published zero works. The dashboard should not fill missing years with zeros. Empty data returns zero and an empty array. Records without a known publication year are excluded from both K1 and K2 in this draft, to keep the same population.

Fixture: [response](../data/fixtures/publications-by-year.response.json).

## GET /analytics/publications-by-sector (K2)

Example: `GET /analytics/publications-by-sector?year_from=2023&year_to=2024`.

Same bounds and echo fields as K1. Count each distinct work ID exactly once using its final sector; an absent classification or null final sector goes in UNCLASSIFIED. Each item contains `sector` (code), `work_count` (integer), and `percentage` (number, 0–100). Compute percentage as 100 × sector count / total works in the filtered population, rounded to two decimals; rounded values may not sum to exactly 100. Sort by count descending, then code ascending. Return zero and an empty array if no records match.

`OTHER` is a deliberate classification. A work not yet classified is counted under `UNCLASSIFIED` in K2 only, so the chart does not hide pending work and its denominator matches K1. In alignment with BIT-01 v0.3, show UNCLASSIFIED separately from OTHER and include both in the percentage denominator. The final contract still requires team approval. For example, if 1 of 5 works is still unclassified, display UNCLASSIFIED as 1 work (20%).

Fixture: [response](../data/fixtures/publications-by-sector.response.json).

## POST /classify

The JSON request requires a nonblank string `title` and accepts optional string or null `abstract`. Title-only input is valid. Example request and response are linked below. The response is one `sector` string, with provisional values `S01`–`S12` and `OTHER` from the requirements draft. `UNCLASSIFIED` is not a valid model output. Use the reviewed taxonomy from AI-03 before implementation. No confidence score is exposed because the benchmark did not establish calibrated confidence. This route returns a proposed label only; it does not write to the database or certify a final label. Upstream classification/load orchestration must apply the project year/language scope and send unresolved or conflicting cases to human review. Do not infer confidence or turn uncertainty into OTHER. DS-03 may record confidence as null, and preserve predicted, manual and final labels separately. Agreement on review_status and classification_method is still required.

Fixtures: [request](../data/fixtures/classify.request.json), [response](../data/fixtures/classify.response.json). The example label illustrates the format, not a published evaluation result.

## Errors and review

- `422`: malformed or invalid input, and reversed or out-of-scope year bounds; use FastAPI validation errors.
- `503`: required data/model service unavailable; do not present it as a successful empty result.
- `502` for `/classify`: upstream returns an invalid or out-of-taxonomy result; do not silently label it `OTHER`.

Before merging this revision: Batool confirms available fields, DS-05 population and database aggregation rules; Ayman confirms chart keys, code labels, year validation and fixture compatibility. Both approve the final paths, error bodies and fixtures. No merge or API implementation is part of this draft.
