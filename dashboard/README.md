# BIT-05 — Jordan Research Map Dashboard

**Version:** 0.2 · **Scope:** Epoch 1, week 2 · **Reviewer:** Batool

A runnable Arabic RTL Streamlit dashboard based on the BIT-03 wireframes and the AI-02 draft API contract. This task delivers the dashboard shell, common controls, working K1/K2 charts, and one data-source switch. It does not implement the production API, database loading, or the other KPI calculations.

## Run locally

Use Python 3.12, from the repository root (the directory containing both `dashboard/` and `data/`):

```bash
python -m pip install -r dashboard/requirements.txt
python -m streamlit run dashboard/app.py --theme.base light
```

The second command starts the dashboard locally. Open http://localhost:8501 if the browser does not open automatically.

On Windows, use `py` instead of `python` if the Python launcher is installed.

## Data sources and filters

- **Fixtures (default):** Reads the existing AI-02 JSON responses at `data/fixtures/publications-by-year.response.json` and `data/fixtures/publications-by-sector.response.json`. Their contents are unchanged. The two fixtures are synthetic and cover 2023–2024 only: 5 works, 2 in 2023 and 3 in 2024; sector S03 = 2 (40%), S04 = 2 (40%), UNCLASSIFIED = 1 (20%). No actual project totals are inferred.
- **API:** Select API in the sidebar. The same data client requests `GET /analytics/publications-by-year` and `GET /analytics/publications-by-sector` from the configured API base URL, passing inclusive `year_from` and `year_to`. Only 2016–2026 is selectable. No 2027 data is accepted.
- Set `DATA_SOURCE=fixtures` or `DATA_SOURCE=api` in the environment to change the initial source. The sidebar provides the single runtime source switch; the plots do not change implementation.
- `API_BASE_URL` defaults to `http://127.0.0.1:8000`. For API mode the matching service must be running. An unavailable API displays an error, not a fake zero or a silent fallback.
- Fixture mode locks the year filters to the aggregate fixture period because these files cannot recompute a subset. API mode enables year filtering. The sector and language controls are visible but disabled in both modes because AI-02 has not defined those query parameters.
- The client validates echoed years, nonnegative counts, sector codes, percentages, and that K1/K2 share the same total. Missing K1 years are not treated as zero. OTHER and UNCLASSIFIED are separate categories; a missing category is not invented.
- Labels follow the updated BIT-01 taxonomy (S01–S12); implementation must be checked against the reviewed AI-03 taxonomy if it changes.

### Seven pages

| Page | Implemented now | Reserved for later implementation |
|---|---|---|
| Overview | K1 and K2 | K3, K8, K9, K12, K15, K16 |
| Sectors | K2 | K3, K4, K7, K11 |
| Institutions | Navigation and layout | K5, K6 |
| Collaboration | Navigation and layout | K8, K9, K10 |
| Law & Constitution | Navigation and layout | K13, K14 |
| Research Gaps | Navigation and layout | K12 |
| Research Assistant | Disabled input and sources panel | Grounded answers and supporting sources |

No fabricated values are displayed for unsupported indicators. K1 and K2 are the only working KPI charts in this task.

## Revision 0.2

Integer count-axis ticks prevent duplicate rounded labels in K1 and K2. Explicit left-to-right year spans prevent reversed dates in Arabic text. Captions and font fallbacks are adjusted for Arabic readability. No fixtures, KPI definitions, or API contracts changed.

## Verification

```bash
python -m unittest discover -s dashboard/tests -v
```

Tests cover the original fixture values, request parameter names and both GET routes using a local HTTP test server, unavailable API handling, invalid ranges, percentage and total validation, missing years, empty responses, distinct sector categories, all seven Streamlit pages, source switching, and integer count-axis ticks.

The test server is not DS-07, and no real production API integration is claimed. The dashboard starts successfully and automated Streamlit tests pass. Capture the running dashboard in a browser and attach the screenshot to the pull request before requesting review.

## GitHub delivery

Upload the `dashboard/` folder to the repository root on `feature/bit-05-dashboard`. The fixture files are already present on this branch; copies included in the downloadable package are only for standalone local testing and should not be re-uploaded. The existing AI-02 contract remains in `docs/api_contract.md`.

Dependencies: BIT-03 (wireframes), AI-02 (contract and fixtures). Integration with the live analytics API is a later task (BIT-07).
