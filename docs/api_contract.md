# AI-02: Jordan Research Map API Contract

Status: Draft for review by Batool and Ayman. The routes below are proposals, not implemented endpoints. The JSON fixtures are synthetic examples for testing the dashboard and classification integration.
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

Optional integer query parameters `year_from` and `year_to` are inclusive; missing bounds are unbounded. Reversed bounds return 422. The response echoes them as `publication_year_from` and `publication_year_to` (null if omitted).

Return `total_works` and `items`, ordered by `publication_year` ascending. Each item contains an integer year and `work_count` (distinct work IDs in that year). Return only years present in the filtered data. A missing year means the API returned no data for that year, not that Jordan published zero works. The dashboard should not fill missing years with zeros.. Empty data returns zero and an empty array. Records without a known publication year are excluded from both K1 and K2 in this draft, to keep the same population.

Fixture: [response](../data/fixtures/publications-by-year.response.json).

## GET /analytics/publications-by-sector (K2)

Example: `GET /analytics/publications-by-sector?year_from=2023&year_to=2024`.

Same bounds and echo fields as K1. Count each distinct work ID in exactly one primary sector. Each item contains `sector` (code), `work_count` (integer), and `percentage` (number, 0–100). Compute percentage as 100 × sector count / total works in the filtered population, rounded to two decimals; rounded values may not sum to exactly 100. Sort by count descending, then code ascending. Return zero and an empty array if no records match.

`OTHER` is a deliberate classification. A work not yet classified is counted under `UNCLASSIFIED` in K2 only, so the chart does not hide pending work and its denominator matches K1. Pending team approval: show UNCLASSIFIED as a separate bar and include it in the percentage denominator. For example, if 1 of 5 works is still unclassified, display UNCLASSIFIED as 1 work (20%).

Fixture: [response](../data/fixtures/publications-by-sector.response.json).

## POST /classify

The JSON request requires a nonblank string `title` and accepts optional string or null `abstract`. Title-only input is valid. Example request and response are linked below. The response is one `sector` string, with provisional values `S01`–`S12` and `OTHER` from the requirements draft. `UNCLASSIFIED` is not a valid model output. Use the reviewed taxonomy from AI-03 before implementation. No confidence score is exposed because the benchmark did not establish calibrated confidence. This route returns a proposed label only; it does not write to the database.

Fixtures: [request](../data/fixtures/classify.request.json), [response](../data/fixtures/classify.response.json). The example label illustrates the format, not a published evaluation result.

## Errors and review

- `422`: malformed or invalid input, and reversed year bounds; use FastAPI validation errors.
- `503`: required data/model service unavailable; do not present it as a successful empty result.
- `502` for `/classify`: upstream returns an invalid or out-of-taxonomy result; do not silently label it `OTHER`.

Before merging: Batool confirms available fields and database aggregation rules; Ayman confirms chart keys, code labels and fixture compatibility. Both approve the final paths, error bodies and fixtures. No merge or API implementation is part of this draft.
