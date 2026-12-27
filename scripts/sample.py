import requests
import json

api_key = open("key.txt").read().strip()
works = []

for page in [1, 2]:
    params = {
        "filter": "authorships.institutions.country_code:JO,language:ar|en,publication_year:>2015",
        "sample": 200,
        "seed": 42,
        "per_page": 100,
        "page": page,
        "api_key": api_key,
    }
    response = requests.get("https://api.openalex.org/works", params=params, timeout=30)
    if response.status_code != 200:
        raise SystemExit(f"المشكلة: {response.status_code}")
    works.extend(response.json()["results"])

with open("works_200.json", "w", encoding="utf-8") as f:
    json.dump(works, f, ensure_ascii=False, indent=2)

ids = {w["id"] for w in works}
print("عدد الأبحاث:", len(works), "| بدون تكرار:", len(ids))