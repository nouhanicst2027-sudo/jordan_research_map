import argparse
import json
import math
from pathlib import Path
from time import perf_counter
from urllib.request import Request, urlopen

p = argparse.ArgumentParser()
p.add_argument("--model", default="embeddinggemma:300m")
p.add_argument("--data", default=str(Path.home() / "Downloads" / "works_200.json"))
args = p.parse_args()

QUERIES = [
    ("W4400402252", "تمويل المشاريع الصغيرة والمتوسطة عبر المصارف الإسلامية"),
    ("W7233549232", "Clinical methods of pain relief after surgical procedures"),
    ("W4406285324", "العوامل المؤثرة في خصوبة الأبقار المنتجة للحليب"),
    ("W4415911713", "Arabic inscriptions and calligraphic aesthetics at the Dome of the Rock"),
    ("W7167046084", "اختيار الأفراد ضمن الخوارزميات الجينية"),
    ("W7127266105", "Fundamental gravitation and stellar physics"),
    ("W4323569162", "مقاومة القص في الكمرات الخرسانية"),
    ("W7160615850", "Predicting severe weather for disaster preparedness"),
    ("W3095905318", "استخدام الحاسوب من قبل المرشدين التربويين"),
    ("W4378551063", "Legal rules governing Jordanian nationality"),
]

def embed(inputs):
    body = {"model": args.model, "input": inputs,
            "truncate": True, "options": {"num_gpu": 0}}
    request = Request("http://127.0.0.1:11434/api/embed",
                      data=json.dumps(body).encode("utf-8"),
                      headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=180) as response:
        vectors = json.load(response)["embeddings"]
    assert len(vectors) == len(inputs)
    assert all(v and all(math.isfinite(x) for x in v) for v in vectors)
    return vectors

def abstract(work):
    positions = work.get("abstract_inverted_index") or {}
    return " ".join(word for _, word in sorted(
        (pos, word) for word, indexes in positions.items() for pos in indexes
    ))

def document(work):
    title = work["title"]
    text = abstract(work) or title
    if args.model.startswith("embeddinggemma"):
        return f"title: {title} | text: {text}"
    return title + "\n" + text

def query_text(q):
    return "task: search result | query: " + q if args.model.startswith("embeddinggemma") else q

def cosine(a, b):
    assert len(a) == len(b)
    norm = math.sqrt(sum(x*x for x in a) * sum(x*x for x in b))
    return sum(x*y for x, y in zip(a, b)) / norm if norm else 0

with open(args.data, encoding="utf-8-sig") as f:
    data = json.load(f)
if isinstance(data, dict):
    data = data["results"]

works = {}
for w in data:
    if w.get("id") and w.get("title"):
        works[w["id"].rsplit("/", 1)[-1]] = w

assert all(key in works for key, _ in QUERIES), "Missing expected work IDs"
ids = list(works)
embed(["Warm-up"])
start = perf_counter()
vectors = []
for i in range(0, len(ids), 4):
    vectors.extend(embed([document(works[k]) for k in ids[i:i+4]]))
    if (i + 4) % 20 == 0:
        print(f"Indexed {min(i+4, len(ids))}/{len(ids)}", flush=True)
elapsed = perf_counter() - start

hits = 0
reciprocal = 0
for expected, q in QUERIES:
    start_query = perf_counter()
    v = embed([query_text(q)])[0]
    ranked = sorted(zip(ids, vectors), key=lambda pair: cosine(v, pair[1]), reverse=True)
    rank = [key for key, _ in ranked].index(expected) + 1
    hits += int(rank <= 5)
    reciprocal += 1/rank
    print(f"{expected}: Rank={rank} | {perf_counter()-start_query:.2f}s", flush=True)

print(f"Indexed: {len(ids)} | Dimensions: {len(vectors[0])}")
print(f"Hit@5: {hits}/{len(QUERIES)} | MRR: {reciprocal/len(QUERIES):.3f}")
print(f"Indexing seconds: {elapsed:.2f}")
print(f"Seconds/work: {elapsed/len(ids):.3f}")
print(f"Estimated hours for 5000: {elapsed/len(ids)*5000/3600:.2f}")
print(f"Estimated hours for 125522: {elapsed/len(ids)*125522/3600:.2f}")
