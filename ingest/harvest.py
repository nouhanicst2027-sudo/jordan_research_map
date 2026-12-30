import argparse
import csv
import json
import os
import time

from datetime import datetime, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv
from tqdm import tqdm


# Configuration
ROOT = Path(__file__).resolve().parents[1]

load_dotenv(ROOT / ".env")

API_URL = "https://api.openalex.org/works"

API_KEY = os.getenv("OPENALEX_API_KEY")

if not API_KEY:
    API_KEY = (ROOT / "key.txt").read_text(
        encoding="utf-8-sig"
    ).strip()

RAW_DIR = ROOT / "data" / "raw"
LOG_DIR = ROOT / "logs"

START_YEAR = 2016
END_YEAR = 2026

PER_PAGE = 200
MAX_RETRIES = 5

BASE_FILTER = (
    f"publication_year:{START_YEAR}-{END_YEAR},"
    "language:ar|en"
)

SESSION = requests.Session()


# API requests and retry
def request_data(params):

    params = {**params, "api_key": API_KEY}

    for attempt in range(MAX_RETRIES):

        try:
            response = SESSION.get(
                API_URL,
                params=params,
                timeout=90
            )

            if response.status_code == 200:
                return response.json()

            if response.status_code not in (
                429, 500, 502, 503, 504
            ):
                raise RuntimeError(
                    f"API error: HTTP {response.status_code}"
                )

            delay = 2 ** (attempt + 1)

            retry_after = response.headers.get(
                "Retry-After", ""
            )

            if retry_after.isdigit():
                delay = max(delay, int(retry_after))

        except requests.RequestException:
            delay = 2 ** (attempt + 1)

        print(
            f"Retry {attempt + 1}: waiting {delay}s"
        )

        time.sleep(delay)

    raise RuntimeError("Maximum retries reached")


# Save progress
def save_checkpoint(path, state):

    temporary = path.with_suffix(".tmp")

    temporary.write_text(
        json.dumps(state, indent=2),
        encoding="utf-8"
    )

    temporary.replace(path)


# Harvest log
def write_log(layer, expected, collected, status):

    LOG_DIR.mkdir(parents=True, exist_ok=True)

    path = LOG_DIR / "harvest_log.csv"

    new_file = not path.exists()

    with path.open(
        "a", newline="", encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if new_file:
            writer.writerow([
                "timestamp",
                "layer",
                "expected_count",
                "collected_count",
                "status"
            ])

        writer.writerow([
            datetime.now(timezone.utc).isoformat(),
            layer,
            expected,
            collected,
            status
        ])


# Main harvesting function
def harvest(layer, filters, max_pages=None):

    folder = RAW_DIR / layer

    if max_pages is not None:
        folder = folder / "test"

    folder.mkdir(parents=True, exist_ok=True)

    checkpoint = folder / "checkpoint.json"

    if checkpoint.exists():

        state = json.loads(
            checkpoint.read_text(encoding="utf-8")
        )

        if state["filters"] != filters:
            raise RuntimeError(
                "Filters changed. Use a new output folder."
            )

        print("Resuming previous harvest...")

    else:

        metadata = request_data({
            "filter": filters,
            "per_page": 1
        })

        state = {
            "filters": filters,
            "cursor": "*",
            "page": 0,
            "collected": 0,
            "expected": metadata["meta"]["count"],
            "completed": False
        }

        save_checkpoint(checkpoint, state)

    expected = state["expected"]

    print(f"Layer: {layer}")
    print(f"Expected records: {expected}")

    if state["completed"]:
        print("Harvest already completed.")
        return

    with tqdm(
        total=expected,
        initial=state["collected"],
        unit="works"
    ) as progress:

        while state["cursor"]:

            if (
                max_pages is not None
                and state["page"] >= max_pages
            ):
                break

            data = request_data({
                "filter": filters,
                "per_page": PER_PAGE,
                "cursor": state["cursor"]
            })

            works = data.get("results", [])

            next_cursor = data["meta"].get(
                "next_cursor"
            )

            if not works:

                state["cursor"] = None
                state["completed"] = True

                save_checkpoint(checkpoint, state)

                break

            page_number = state["page"] + 1

            output = folder / (
                f"page_{page_number:06d}.jsonl"
            )

            temporary = output.with_suffix(".tmp")

            with temporary.open(
                "w", encoding="utf-8"
            ) as file:

                for work in works:

                    file.write(
                        json.dumps(
                            work,
                            ensure_ascii=False
                        ) + "\n"
                    )

            temporary.replace(output)

            state["page"] = page_number
            state["collected"] += len(works)
            state["cursor"] = next_cursor
            state["completed"] = not bool(next_cursor)

            save_checkpoint(checkpoint, state)

            progress.update(len(works))

            time.sleep(0.2)

    status = (
        "completed"
        if state["completed"]
        else "partial"
    )

    if max_pages is not None:
        status = "test_" + status

    write_log(
        layer,
        expected,
        state["collected"],
        status
    )

    print("\nHarvest summary")
    print("Pages:", state["page"])
    print("Collected:", state["collected"])
    print("Expected:", expected)
    print("Status:", status)

    if state["completed"] and expected:

        difference = (
            abs(expected - state["collected"])
            / expected * 100
        )

        print(f"Count difference: {difference:.2f}%")

        print(
            "Count validation: PASSED"
            if difference < 2
            else "Count validation: FAILED"
        )


# Layer 1: Jordanian institutions
def harvest_layer1(max_pages=None):

    filters = (
        "institutions.country_code:JO,"
        + BASE_FILTER
    )

    harvest("layer1", filters, max_pages)


# Entry point
if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--test",
        action="store_true"
    )

    args = parser.parse_args()

    harvest_layer1(
        max_pages=5 if args.test else None
    )