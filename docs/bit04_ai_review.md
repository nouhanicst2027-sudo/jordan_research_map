# AI review of BIT-04 v0.2 (PR #5)

Date: 2026-12-29. Reviewer: Abdulkareem (AI workstream).

## Verified snapshot

- 252 subfields: 196 provisionally direct, 56 ambiguous.
- Layer 1 only: 126,382 works = 109,038 directly mapped + 17,235 ambiguous + 109 without a primary subfield.
- Conservative additional-classification rate: 17,344 / 126,382 = 13.72%. Below the 15% target for this snapshot only; recompute after DS-05 deduplicates all four layers.
- The 56 ambiguous rows have reasons consistent with the one-primary-sector principle. Retain their ambiguity; do not force a sector to hit the target.
- The 10 highest-volume ambiguous fields account for 11,329 of 17,235 ambiguous works (~65.7%). Prioritize these at work level rather than guessing from the field name.

## Direct assignments requiring targeted validation

| Subfield | Current mapping | Layer-1 count | Review recommendation |
|---|---|---:|---|
| Materials Chemistry | S07 | 2,536 | Industrial material design S07 vs fundamental chemistry S12. |
| Management Science and Operations Research | S09 | 1,767 | Business decision S09 vs mathematical methods S12 or engineering applications S07. |
| Modeling and Simulation | S12 | 1,165 | Method alone is insufficient; use the actual research objective. |
| Health Information Management | S03 | 654 | Keep S03 for health outcomes; check S06 for transferable information-system methods. |
| Health Informatics | S03 | 436 | S03 health contribution vs S06 computing methods. |
| Artificial Intelligence / Computer Vision and Pattern Recognition | S06 | 3,913 / 1,905 | Direct defaults are reasonable for computing contributions; override for a distinct domain-specific objective, e.g. clinical studies S03. |

These counts are entire subfields, not proven misclassifications. Sample their title/abstract before changing a mapping; retain the default only when consistent with AI-03. A change that increases the additional-classification rate is preferable to mislabeling research.

## Work-level classification and integration

1. For direct mappings, verify the research objective does not conflict with the default.
2. Route ambiguous, missing-primary-subfield and conflicting works to AI-06; record competing sectors/reason when reviewing.
3. Keep predicted/manual/final labels distinct; confidence null when unavailable. Agree review_status and classification_method values with Batool and Ayman.
4. Recompute counts and the conservative rate on the full cleaned dataset after DS-05; then finalize BIT-04.
5. Do not treat these mapping statistics as classification accuracy. K15 requires the independently reviewed reference sample.

Review status: recommendations for team decision; no changes to Ayman's mapping file.