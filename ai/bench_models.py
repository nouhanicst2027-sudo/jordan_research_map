import argparse
import csv
import json
from pathlib import Path
from time import perf_counter
from urllib.request import Request, urlopen

parser = argparse.ArgumentParser(description="Benchmark one Ollama model on labeled research titles.")
parser.add_argument("--model", default="llama3.2:3b", help="Ollama model tag")
MODEL = parser.parse_args().modelSECTORS = {
    "S01": "Water", "S02": "Energy and Renewable Energy",
    "S03": "Health and Medical Sciences", "S04": "Agriculture and Food Security",
    "S05": "Environment and Climate Change", "S06": "Information Technology and AI",
    "S07": "Engineering and Industry", "S08": "Education",
    "S09": "Economy, Business and Entrepreneurship", "S10": "Law and Governance",
    "S11": "Social Sciences and Humanities", "S12": "Basic Sciences",
    "OTHER": "Other",
}
SCHEMA = {
    "type": "object",
    "properties": {"sector": {"type": "string", "enum": list(SECTORS)}},
    "required": ["sector"],
    "additionalProperties": False,
}


def classify(title):
    body = {
        "model": MODEL, "stream": False, "format": SCHEMA,
        "options": {"temperature": 0, "num_predict": 32, "num_gpu": 0},
        "prompt": (
            "Classify the research title by its main subject. "
            "Choose exactly one sector code. Use OTHER only if none fits.\n"
      + """Classify by the main research question, not just a keyword.
S01: Water resources, groundwater, desalination, wastewater treatment.
S02: Energy generation, renewables, power grids, energy efficiency.
S03: Medicine, pharmacy, public health, nursing, health effects.
S04: Agriculture, livestock, food security and food supply chains.
S05: Pollution, biodiversity, climate adaptation, waste management.
S06: Computing methods, software, AI, cybersecurity and digital systems.
S07: Engineering design, materials, manufacturing and industry.
S08: Teaching, curricula, schools, universities and e-learning.
S09: Economics, finance, banking, marketing and business outcomes.
S10: Law, constitutions, public administration and governance.
S11: Society, migration, media, literature and languages.
S12: Fundamental mathematics, physics, chemistry and biology.
OTHER: None of the above."""
            + f"\nTitle: {title}"
        ),
    }
    request = Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urlopen(request, timeout=120) as response:
        raw = json.load(response)["response"]
    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        return None
    if isinstance(result, dict) and set(result) == {"sector"}:
        sector = result["sector"]
        if isinstance(sector, str) and sector in SECTORS:
            return sector
    return None


with Path(__file__).with_name("ai01_labels_30.csv").open(
    encoding="utf-8-sig", newline=""
) as file:
    rows = list(csv.DictReader(file))

if not rows:
    raise SystemExit("No labeled examples found.")

classify("Solar power generation")  # Warm-up, not scored.
valid = correct = 0
start = perf_counter()
for row in rows:
    predicted = classify(row["title"])
    expected = row["expected_sector"].strip()
    valid += predicted is not None
    correct += predicted == expected
    print(f"Expected: {expected} | Got: {predicted or 'INVALID'} | {row['title']}")

seconds = (perf_counter() - start) / len(rows)
print(f"\nCorrect: {correct}/{len(rows)} | Valid: {valid / len(rows):.0%}")
print(f"Seconds/work: {seconds:.2f} | Estimated hours for 5,000: {seconds * 5000 / 3600:.2f}")