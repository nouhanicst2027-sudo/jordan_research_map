#!/usr/bin/env python3
"""BIT-04: reproduce DS-01 / layer 1 counts by primary OpenAlex subfield.
No third-party packages required. Optional OPENALEX_API_KEY environment variable.
Does not harvest individual works, edit the mapping, or merge DS-04 layers.
"""
import argparse
import csv
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen

BASE = "https://api.openalex.org"
FILTER = "authorships.institutions.country_code:JO,language:ar|en,publication_year:2016-2026"


def get_json(endpoint, params):
    params = dict(params)
    key = os.getenv("OPENALEX_API_KEY")
    if key:
        params["api_key"] = key
    url = BASE + endpoint + "?" + urlencode(params)
    for attempt in range(1, 4):
        try:
            with urlopen(url, timeout=60) as response:
                data = json.load(response)
            time.sleep(1.05)
            return data
        except HTTPError as exc:
            # Never print the request URL: it may contain a private API key.
            if exc.code not in (429, 500, 502, 503, 504) or attempt == 3:
                raise RuntimeError(f"OpenAlex HTTP {exc.code}; query stopped.") from None
        except (URLError, TimeoutError):
            if attempt == 3:
                raise RuntimeError("OpenAlex connection failed; query stopped.") from None
        time.sleep(2 ** attempt)
    raise RuntimeError("OpenAlex request failed.")


def grouping(filters, field, *, cursor=None):
    params = {"filter": filters, "group_by": field + ":include_unknown", "per_page": 200}
    if cursor is not None:
        params["cursor"] = cursor
    return get_json("/works", params)


def unknown(group):
    return str(group["key"]).rsplit("/", 1)[-1].lower() in ("unknown", "null", "-111")


def count_sum(groups):
    return sum(int(group["count"]) for group in groups)


def collect():
    first = grouping(FILTER, "primary_topic.subfield.id", cursor="*")
    domains = grouping(FILTER, "primary_topic.domain.id")
    total = int(domains["meta"]["count"])
    if int(first["meta"]["count"]) != total or count_sum(domains["group_by"]) != total:
        raise RuntimeError("Population changed or domain groups were incomplete; rerun.")
    groups = {}
    missing = sum(int(g["count"]) for g in domains["group_by"] if unknown(g))
    partitions = []
    for domain in domains["group_by"]:
        if unknown(domain):
            continue
        domain_id = str(domain["key"]).rsplit("/", 1)[-1]
        resp = grouping(FILTER + ",primary_topic.domain.id:" + domain_id, "primary_topic.subfield.id")
        subgroups = resp["group_by"]
        expected = int(domain["count"])
        if int(resp["meta"]["count"]) != expected or count_sum(subgroups) != expected:
            raise RuntimeError(f"Incomplete or changed domain {domain_id}; rerun.")
        partitions.append({"domain_id": domain_id, "domain_name": domain["key_display_name"],
                           "total": expected, "group_count": len(subgroups)})
        for g in subgroups:
            if unknown(g):
                missing += int(g["count"])
                continue
            if g["key"] in groups:
                raise RuntimeError("Subfield found in more than one domain; cannot combine.")
            groups[g["key"]] = g
    if count_sum(groups.values()) + missing != total:
        raise RuntimeError("Known and unknown subfield counts do not reconcile.")
    # Independent partial-page reconciliation, including unknown if returned.
    for g in first["group_by"]:
        actual = missing if unknown(g) else int(groups[g["key"]]["count"])
        if actual != int(g["count"]):
            raise RuntimeError("Counts changed between requests; rerun.")
    taxonomy = {}
    page = 1
    while True:
        data = get_json("/subfields", {"per_page": 200, "page": page,
                                      "select": "id,display_name,domain,field"})
        expected = int(data["meta"]["count"])
        batch = data["results"]
        for g in batch:
            if g["id"] in taxonomy:
                raise RuntimeError("Duplicate taxonomy ID; rerun.")
            taxonomy[g["id"]] = g
        if len(taxonomy) == expected:
            break
        if not batch or len(taxonomy) > expected:
            raise RuntimeError("Incomplete or changed taxonomy; rerun.")
        page += 1
    if not set(groups) <= set(taxonomy):
        raise RuntimeError("Observed group is missing from taxonomy; review before output.")
    rows = []
    for id_, g in sorted(taxonomy.items(), key=lambda pair: pair[0]):
        value = int(groups[id_]["count"]) if id_ in groups else 0
        rows.append({"subfield_id": id_, "subfield_name": g["display_name"],
                     "layer1_work_count": value, "status": "observed" if value else "not_observed"})
    rows.append({"subfield_id": "", "subfield_name": "unknown",
                 "layer1_work_count": missing, "status": "no_primary_subfield"})
    if sum(r["layer1_work_count"] for r in rows) != total:
        raise RuntimeError("Output count mismatch.")
    metadata = {"source": BASE, "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
                "filter": FILTER, "group_by": "primary_topic.subfield.id:include_unknown",
                "scope": "DS-01 / DS-04 layer 1 only", "api_total": total,
                "missing_primary_subfield": missing, "taxonomy_subfields": len(taxonomy),
                "observed_subfields": len(groups), "partitions": partitions,
                "checks": {"domain_counts_reconciled": True, "first_page_reconciled": True,
                           "subfield_plus_missing_equal_total": True}}
    return rows, metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("data/mappings"))
    args = parser.parse_args()
    rows, meta = collect()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = args.output_dir / "subfield_counts_layer1.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["subfield_id", "subfield_name", "layer1_work_count", "status"])
        writer.writeheader()
        writer.writerows(rows)
    (args.output_dir / "subfield_counts_layer1.metadata.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Layer 1: {meta['api_total']:,} works; {meta['observed_subfields']} observed subfields; "
          f"{meta['missing_primary_subfield']} missing primary subfield.")
    print(csv_path)


if __name__ == "__main__":
    main()
