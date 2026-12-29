AI-03 — Research Sector Labeling Guide



Status: Draft for team review (Abdulkareem and Ayman).

Scope: Jordan Research Map, Epoch 1. BIT-01 v0.3 restricts the project population to Arabic/English works published in 2016–2026 inclusive. Scope is enforced upstream; year and language do not change the sector taxonomy.



1\. Objective



Assign exactly one primary sector to each research work using a consistent, reviewable methodology. The taxonomy follows BIT-01 v0.3 and must be approved before production classification.



2\. Sector taxonomy

Code	Sector	Arabic	Classification criteria

S01	Water	المياه	Water resources, quality, groundwater, desalination and wastewater treatment.

S02	Energy and Renewable Energy	الطاقة والطاقة المتجددة	Energy generation, renewables, storage, efficiency and electricity grids.

S03	Health and Medical Sciences	الصحة والعلوم الطبية	Medicine, pharmacy, nursing, diagnosis, treatment and public health.

S04	Agriculture and Food Security	الزراعة والأمن الغذائي	Crops, livestock, food production, farming and food supply.

S05	Environment and Climate Change	البيئة والتغير المناخي	Pollution, climate, biodiversity, conservation and waste management.

S06	Information Technology and AI	تكنولوجيا المعلومات والذكاء الاصطناعي	Computing, software, AI methods, cybersecurity and information systems.

S07	Engineering and Industry	الهندسة والصناعة	Engineering design, manufacturing, infrastructure and industrial materials.

S08	Education	التعليم	Teaching, learning, curricula, educational outcomes and institutions.

S09	Economy, Business and Entrepreneurship	الاقتصاد والأعمال والريادة	Finance, accounting, economics, management, marketing and entrepreneurship.

S10	Law and Governance	القانون والحوكمة	Law, legislation, constitutional studies, public administration and policy.

S11	Social Sciences and Humanities	العلوم الاجتماعية والإنسانية	Sociology, psychology, language, literature, religion, culture and media.

S12	Basic Sciences	العلوم الأساسية	Fundamental mathematics, physics, chemistry and biology.

OTHER	Other	أخرى	Works that genuinely fall outside all twelve sectors.

3\. Labeling procedure

1\. Read the title and abstract, where available, in their original language.

2\. Identify the main research objective, not merely keywords, tools or the author's affiliation.

3\. Use OpenAlex primary subfield and topic as supporting evidence, not unquestionable ground truth.

4\. If a reviewed subfield mapping is unambiguous and consistent with the text, use its sector.

5\. For ambiguous or conflicting mappings, evaluate the title and abstract and record the competing sectors and reason.

6\. Choose the sector that best represents the research contribution. Assign one code only.

7\. If evidence is insufficient, flag the work for manual review. Do not silently convert uncertainty into OTHER.

4\. Boundary cases

\- AI for clinical diagnosis: S03 when the primary contribution is clinical; S06 when it develops a general AI method.

\- E-learning technology: S08 for learning outcomes; S06 for software or algorithm development.

\- Digital marketing or banking: S09 for business outcomes; S06 for a primarily technical computing contribution.

\- Water treatment: S01 for water quality or supply; S05 for environmental impact; S07 for general engineering design.

\- Renewable energy and sustainability: S02 for energy generation or efficiency; S05 for environmental or climate outcomes.

\- Agricultural biology: S04 for farming outcomes; S12 for fundamental biological mechanisms.

\- Biomedical engineering: S03 for healthcare outcomes; S07 for engineering design.

\- Legal research: S10. Apply legal subcategories separately when relevant.

\- Political science/sociology: S10 for governance, law or policy; S11 for social behavior and institutions.

\- Materials chemistry: S07 for industrial materials/design; S12 for fundamental chemistry.

\- Modeling and simulation / operations research: choose the research objective (S12 for mathematical theory, S07 for engineering, S06 for general computational methods, S09 for business decisions), not the method alone.

\- Health informatics: S03 for healthcare outcomes; S06 for general computing or information-system methods.

5\. Ambiguous and missing classifications



OTHER is an intentional final label, not a substitute for missing data. UNCLASSIFIED represents a work that has not received a classification and is used for analytics only. Missing abstracts do not automatically imply OTHER. Flag uncertain cases for review rather than inventing evidence.



The BIT-04 mapping is preliminary. Ambiguous subfields should receive work-level classification using the title and abstract; their ambiguity must not be removed simply to meet the target percentage.



6\. Legal deep dive



For S10 works, retain the primary sector and, when appropriate, assign a separate law branch: L01 constitutional, L02 administrative, L03 criminal, L04 civil and commercial, L05 personal status, L06 international, or L07 other law. Constitutional topics require a separately approved reference list. Do not infer a constitutional topic without evidence.



7\. Model output and review



The AI-04 classification endpoint returns a JSON object containing one sector code, for example: {"sector": "S03"}. Invalid output must be rejected. A model prediction is not a verified human label.



Keep predicted, manual and final sector labels separate, consistent with DS-03. A predicted sector is not automatically a verified final label. Preserve model_name and classified_at when available. Store confidence as NULL if no calibrated score is provided; never invent it.

Proposed workflow for team agreement (not yet database constraints or API changes):
- classification_method: direct_mapping / model / manual; records the method used for the final decision.
- review_status: pending / approved / needs_review. Conflicting or insufficient evidence must stay pending/needs_review until resolved; leave final sector NULL if unresolved.
- For K15 compare independently labeled human references against model predictions, not predictions copied into manual labels. Agree on handling missing references/predictions before evaluating the separate 100-work set.



8\. Validation



Abdulkareem and Ayman independently label the same ten research works using the guide, without seeing each other's choices.



Agreement = matching sector codes / 10 × 100.



Acceptance criterion: at least 8 out of 10 matching labels. Record disagreements and revise the guide if necessary. This measures inter-reviewer agreement, not model accuracy. A separate reviewed 100-work sample will support KPI K15.



Review outcome (2026-12-27): Abdulkareem and Ayman independently compared 10 works by OpenAlex Work ID; 10/10 matching primary sectors (100%), zero disagreements. The 8/10 acceptance threshold was achieved. This is inter-reviewer agreement, not AI accuracy. Formal team approval and merge of PR #6 are still pending.

