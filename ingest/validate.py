import json
from pathlib import Path

from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[1]

folder = ROOT / "data" / "raw" / "layer1"

files = sorted(folder.glob("*.jsonl"))

ids = set()
total = 0

for path in tqdm(files, desc="Validating files"):

    with path.open(encoding="utf-8") as file:

        for line in file:

            work = json.loads(line)

            total += 1

            ids.add(work["id"])

print("\nValidation summary")
print("Files:", len(files))
print("Total records:", total)
print("Unique IDs:", len(ids))
print("Duplicates:", total - len(ids))

print(
    "Validation: PASSED"
    if total == len(ids) == 126595
    else "Validation: FAILED"
)