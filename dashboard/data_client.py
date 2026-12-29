"""BIT-05: one data client for AI-02 fixtures and HTTP API."""
from __future__ import annotations

import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen

PROJECT_MIN_YEAR = 2016
PROJECT_MAX_YEAR = 2026
FIXTURE_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"
ENDPOINTS = {
    "K1": "publications-by-year",
    "K2": "publications-by-sector",
}
SECTOR_LABELS = {
    "S01": "المياه",
    "S02": "الطاقة والطاقة المتجددة",
    "S03": "الصحة والعلوم الطبية",
    "S04": "الزراعة والأمن الغذائي",
    "S05": "البيئة والتغير المناخي",
    "S06": "تكنولوجيا المعلومات والذكاء الاصطناعي",
    "S07": "الهندسة والصناعة",
    "S08": "التعليم",
    "S09": "الاقتصاد والأعمال والريادة",
    "S10": "القانون والحوكمة",
    "S11": "العلوم الاجتماعية والإنسانية",
    "S12": "العلوم الأساسية",
    "OTHER": "أخرى",
    "UNCLASSIFIED": "غير مصنفة",
}


class DataError(Exception):
    """Missing, unavailable or incompatible data; never a successful zero."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise DataError(message)


def _integer(value: object) -> bool:
    return type(value) is int


def validate_range(start: int, end: int) -> None:
    _require(
        _integer(start) and _integer(end)
        and PROJECT_MIN_YEAR <= start <= end <= PROJECT_MAX_YEAR,
        "Invalid year range: use 2016–2026 inclusive.",
    )


def validate_response(payload: dict, kpi: str, start: int, end: int) -> dict:
    """Validate AI-02's response shape and arithmetic without changing it."""
    _require(isinstance(payload, dict), "Expected a JSON object.")
    _require(payload.get("publication_year_from") == start
             and payload.get("publication_year_to") == end,
             "Response year bounds do not match the requested period.")
    total = payload.get("total_works")
    items = payload.get("items")
    _require(_integer(total) and total >= 0 and isinstance(items, list),
             "Invalid total_works or items.")
    _require(total != 0 or not items, "Empty population must have an empty items array.")
    seen = set()
    counts = 0
    for item in items:
        _require(isinstance(item, dict), "Invalid item.")
        count = item.get("work_count")
        _require(_integer(count) and count >= 0, "Invalid work_count.")
        if kpi == "K1":
            key = item.get("publication_year")
            _require(_integer(key) and start <= key <= end, "Invalid publication_year.")
        elif kpi == "K2":
            key = item.get("sector")
            _require(isinstance(key, str) and key in SECTOR_LABELS, "Unknown sector code.")
            pct = item.get("percentage")
            _require(type(pct) in (int, float) and 0 <= pct <= 100, "Invalid percentage.")
            _require(total > 0 and abs(pct - 100 * count / total) <= 0.00500001,
                     "Percentage does not match the AI-02 denominator.")
        else:
            raise DataError("Unknown KPI.")
        _require(key not in seen, "Duplicate year or sector.")
        seen.add(key)
        counts += count
    _require(counts == total, "Item counts do not add up to total_works.")
    return payload


class DataClient:
    def __init__(self, source: str | None = None, api_base_url: str | None = None,
                 fixture_dir: Path = FIXTURE_DIR):
        self.source = source if source is not None else os.getenv("DATA_SOURCE", "fixtures")
        _require(self.source in ("fixtures", "api"), "DATA_SOURCE must be fixtures or api.")
        self.api_base_url = (api_base_url or os.getenv("API_BASE_URL", "http://127.0.0.1:8000")).rstrip("/")
        self.fixture_dir = Path(fixture_dir)

    def _fixture(self, kpi: str) -> dict:
        try:
            return json.loads((self.fixture_dir / f"{ENDPOINTS[kpi]}.response.json").read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise DataError(f"Cannot read the original AI-02 fixture for {kpi}.") from exc

    def fixture_period(self) -> tuple[int, int]:
        doc = self._fixture("K1")
        _require(isinstance(doc, dict), "Invalid fixture.")
        start, end = doc.get("publication_year_from"), doc.get("publication_year_to")
        validate_range(start, end)
        return start, end

    def _fetch(self, kpi: str, start: int, end: int) -> dict:
        if self.source == "fixtures":
            return self._fixture(kpi)
        url = f"{self.api_base_url}/analytics/{ENDPOINTS[kpi]}?{urlencode({'year_from': start, 'year_to': end})}"
        try:
            with urlopen(url, timeout=8) as response:
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            raise DataError(f"{kpi}: API returned HTTP {exc.code}.") from exc
        except (URLError, OSError, ValueError) as exc:
            raise DataError(f"{kpi}: API is unavailable or returned invalid JSON.") from exc

    def publications(self, start: int, end: int) -> tuple[dict, dict]:
        validate_range(start, end)
        k1 = validate_response(self._fetch("K1", start, end), "K1", start, end)
        k2 = validate_response(self._fetch("K2", start, end), "K2", start, end)
        _require(k1["total_works"] == k2["total_works"], "K1 and K2 populations do not match.")
        return k1, k2
