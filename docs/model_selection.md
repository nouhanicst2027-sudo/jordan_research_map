# AI-01: Local Model Selection

## Method

We benchmarked four Ollama models on the same 30 research titles, using only the title as input. The 30 titles came from a 200-record sample and excluded the five titles used to refine the prompt. Reference sector labels were set before the benchmark and are preliminary, not independently validated.

All runs used the same prompt, allowed sector codes, JSON schema, and CPU-only settings (`num_gpu: 0`, temperature 0). We excluded the warm-up request from timing. We scored an answer as correct when its sector code matched the reference label. Valid JSON measures output format separately from classification accuracy.

## Results

| Model | Correct / 30 | Valid JSON | Seconds / work | Estimated hours for 5,000 |
|---|---:|---:|---:|---:|
| qwen2.5:1.5b | 3/30 (10.0%) | 100% | 3.54 | 4.91 |
| qwen2.5:3b | 16/30 (53.3%) | 100% | 4.76 | 6.61 |
| llama3.2:3b | 19/30 (63.3%) | 100% | 4.65 | 6.45 |
| gemma3:4b | 19/30 (63.3%) | 100% | 15.18 | 21.09 |

Estimated hours = mean seconds per work × 5,000 ÷ 3,600. These are projections from the benchmark, not measured runtimes for a 5,000-record run.

## Decision

Select `llama3.2:3b` for the next evaluation. It tied Gemma for the highest score and stayed under the 20-hour target, while Gemma exceeded it. Llama still disagreed with 11 of the 30 reference labels, so this is a preliminary selection, not approval for unattended batch classification.

Next: validate the reference labels and test titles plus abstracts where available on a fresh set of reviewed records.

## Reproduce the benchmark

1. Start Ollama locally and pull the four model tags listed above.
2. Place the same `ai01_labels_30.csv` next to `bench_models.py`. Use the original evaluation labels for a like-for-like comparison.
3. From the directory containing the script, run this in PowerShell:

```powershell
foreach ($model in @("qwen2.5:1.5b", "qwen2.5:3b", "llama3.2:3b", "gemma3:4b")) {
    py -3 .\bench_models.py --model $model
}
```