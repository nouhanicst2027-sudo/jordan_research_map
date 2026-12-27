# AI-05 - Embedding Model Selection

## Experiment (2026-12-27)
CPU-only; 200 unique works from works_200.json; title and available abstract.
Same ten pre-defined Arabic/English retrieval queries with known target IDs.
Cosine similarity ranks targets against the full 200-work sample.

| Metric | EmbeddingGemma 300M | BGE-M3 |
|---|---:|---:|
| Dimensions | 768 | 1024 |
| Hit@1 | 10/10 | 9/10 |
| Hit@5 | 10/10 | 10/10 |
| MRR | 1.000 | 0.933 |
| Indexing seconds | 116.87 | 456.40 |
| Seconds/work | 0.584 | 2.282 |
| Estimated hours: 5,000 | 0.81 | 3.17 |
| Estimated hours: 125,522 | 20.37 | 79.57 |
| Query latency (seconds) | 0.11-0.13 | 0.18-0.24 |

## Recommendation
Select EmbeddingGemma 300M as the preliminary model. Both models exceeded the 7/10 Hit@5 target, but EmbeddingGemma had higher Hit@1 and MRR, about 3.9x faster indexing, and smaller vectors.

## Reproduce
ollama pull embeddinggemma:300m
ollama pull bge-m3
python ai/embed_bench.py --model embeddinggemma:300m --data path/to/works_200.json
python ai/embed_bench.py --model bge-m3 --data path/to/works_200.json

References: https://ollama.com/library/embeddinggemma and https://ollama.com/library/bge-m3

Limitations: small known-target retrieval pilot, not blind or exhaustive evaluation. Estimated times exclude storage and larger-scale indexing overhead. Validate on a broader independently reviewed query set before production use.
