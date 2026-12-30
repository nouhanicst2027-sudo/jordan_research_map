import json
import csv
from pathlib import Path
from collections import Counter
from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "layer1"
REPORTS = ROOT / "data" / "reports"

REPORTS.mkdir(parents=True, exist_ok=True)

files = sorted(RAW.glob("*.jsonl"))

subfields = Counter()
languages = Counter()
years = Counter()

seen = set()

total = 0
duplicates = 0
missing_subfield = 0
missing_abstract = 0
missing_affiliation = 0
missing_topic = 0

for path in tqdm(files, desc="Profiling data"):

    with path.open(encoding="utf-8") as file:

        for line in file:

            work = json.loads(line)
            work_id = work["id"]

            if work_id in seen:
                duplicates += 1
                continue

            seen.add(work_id)
            total += 1

            languages[work.get("language") or "unknown"] += 1
            years[str(work.get("publication_year") or "unknown")] += 1

            topic = work.get("primary_topic") or {}
            subfield = topic.get("subfield") or {}

            if not topic.get("id"):
                missing_topic += 1

            if subfield.get("id"):
                key = (
                    subfield["id"],
                    subfield.get("display_name", "")
                )
                subfields[key] += 1
            else:
                missing_subfield += 1

            if not work.get("abstract_inverted_index"):
                missing_abstract += 1

            authorships = work.get("authorships") or []

            if not any(
                author.get("institutions")
                for author in authorships
            ):
                missing_affiliation += 1

with (REPORTS / "subfield_counts.csv").open(
    "w", newline="", encoding="utf-8-sig"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "subfield_id",
        "subfield_name",
        "unique_works_count"
    ])

    for (sid, name), count in subfields.most_common():
        writer.writerow([sid, name, count])


def percentage(count):
    return round(count / total * 100, 2) if total else 0


report = {
    "source": "OpenAlex",
    "scope": "Layer 1 - Jordanian institutions",
    "period": "2016-2026",
    "total_unique_works": total,
    "duplicates": duplicates,
    "unique_subfields": len(subfields),
    "missing_subfield": missing_subfield,
    "missing_subfield_pct": percentage(missing_subfield),
    "missing_abstract": missing_abstract,
    "missing_abstract_pct": percentage(missing_abstract),
    "missing_affiliation": missing_affiliation,
    "missing_affiliation_pct": percentage(missing_affiliation),
    "missing_topic": missing_topic,
    "missing_topic_pct": percentage(missing_topic),
    "language_distribution": dict(languages),
    "year_distribution": dict(sorted(years.items()))
}

with (REPORTS / "data_quality_report.json").open(
    "w", encoding="utf-8"
) as file:

    json.dump(report, file, indent=4, ensure_ascii=False)

print(json.dumps(report, indent=4, ensure_ascii=False))

print("\nSubfield count validation:",
      "PASSED" if sum(subfields.values()) + missing_subfield == total
      else "FAILED")

print("\nReports saved to:", REPORTS)
