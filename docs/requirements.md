# Requirements and KPIs Document

## Document Information

| Item | Details |
|---|---|
| Project | خريطة البحث العلمي في الأردن |
| Author | Ayman |
| Track | Business Information Technology (BIT) |
| Task ID | BIT-01 |
| Version | 0.3 |
| Status | Updated for review — year range fixed (2016–2026) |
| Date | 2026-12-28 |
| Reviewer | Batool |

---

## 0. Data Scope and Review Decisions

- **Data scope:** الأبحاث الأردنية باللغتين العربية والإنجليزية ضمن طبقات جمع البيانات المحددة في خطة المشروع، مع إزالة التكرار. عينة DS-01 المكونة من 200 عمل لأغراض الاستكشاف والتحقق الأولي وليست كامل بيانات المشروع.
- **Year range:** النطاق المحدد للمشروع هو 2016–2026 شاملاً سنتي البداية والنهاية، أي 11 سنة نشر تقويمية. يُعتمد حقل publication_year، وتُستبعد تماماً الأعمال التي تقع خارج هذا النطاق، بما فيها أعمال 2027 حتى إن أُنجزت في 2026. يجب تطبيق النطاق على جمع البيانات وتحميلها وتصنيفها وحساب المؤشرات والفلاتر. لا يُفترض اكتمال بيانات سنة 2026؛ يُوثق تاريخ الاستخراج ومدى اكتمال التغطية. هذا التحديد يحل محل نطاق 2016–2025 المفترض في خطة الأسبوع الثاني، بحسب توجيه أيمن في 2026-12-28.
- **Population:** مجموع الأبحاث العربية والإنجليزية خلال 2016–2026 بحسب الأعداد السنوية في تقرير DS-01 هو 125,497 عملاً قبل التنظيف وإزالة التكرار. لا تدخل أعمال 2027 في هذا العدد ولا في حساب المؤشرات. يُحدد الإجمالي النهائي من الأعمال الفريدة المطابقة للنطاق والفلاتر المعتمدة بعد تنظيف البيانات.
- **K1 / K2 consistency:** يتبع المؤشران عقد AI-02 في احتساب الأعمال الفريدة، وتطبيق حدود السنوات الشاملة، واستبعاد الأعمال بلا سنة نشر من المؤشرين. لا يفسر غياب بيانات سنة على أنه صفر فعلي.
- **Sector codes:** القطاعات S01–S12 بالإضافة إلى OTHER. يستخدم UNCLASSIFIED للعرض التحليلي فقط لتمييز الأعمال التي لم تحصل على تصنيف نهائي، وفق التفصيل في K2 والقسم 3.1.

## 1. User Stories

### US-01 — Research Production and Growth

بصفتي صانع قرار، أريد الاطلاع على عدد الأبحاث المنشورة سنوياً ومعدل نمو الإنتاج البحثي لكل قطاع، لكي أتمكن من متابعة تطور البحث العلمي في الأردن.

**Related KPIs:** K1, K3

### US-02 — Research Distribution by Sector

بصفتي صانع قرار، أريد معرفة عدد الأبحاث ونسبتها في كل قطاع، لكي أتمكن من تحديد المجالات التي يتركز فيها النشاط البحثي.

**Related KPI:** K2

### US-03 — Publication Language

بصفتي صانع قرار، أريد مقارنة الأبحاث المنشورة باللغة العربية والإنجليزية حسب القطاع والسنة، لكي أتمكن من فهم توجهات النشر العلمي.

**Related KPI:** K4

### US-04 — Institutional Research Output

بصفتي صانع قرار، أريد الاطلاع على المؤسسات الأكثر إنتاجاً للأبحاث ومؤشرات الاستشهادات المرجعية، لكي أتمكن من فهم توزيع النشاط والأثر البحثي على المستوى المؤسسي.

**Related KPIs:** K5, K6

### US-05 — Open Access and Publication Venues

بصفتي صانع قرار، أريد معرفة نسبة الأبحاث ذات الوصول المفتوح وتوزيع النشر بين المجلات الأردنية والدولية، لكي أتمكن من فهم مدى إتاحة الأبحاث وتوجهات نشرها.

**Related KPIs:** K7, K11

### US-06 — Local Research Collaboration

بصفتي صانع قرار، أريد معرفة نسبة الأبحاث المشتركة بين المؤسسات الأردنية ومواقع المؤسسات في شبكة التعاون، لكي أتمكن من تحديد فرص تعزيز التعاون البحثي المحلي.

**Related KPIs:** K8, K10

### US-07 — International Research Collaboration

بصفتي صانع قرار، أريد معرفة نسبة التعاون البحثي الدولي وأكثر الدول تعاوناً مع المؤسسات الأردنية، لكي أتمكن من فهم الشراكات البحثية الدولية وتحديد فرص تطويرها.

**Related KPI:** K9

### US-08 — Research Gap Analysis

بصفتي صانع قرار، أريد الاطلاع على مؤشر الفجوة البحثية لكل قطاع، لكي أتمكن من تحديد القطاعات التي تستحق مزيداً من الدراسة والاهتمام.

**Related KPI:** K12

### US-09 — Law and Jordanian Constitution

بصفتي صانع قرار، أريد معرفة توزيع الأبحاث القانونية حسب فروعها والموضوعات الدستورية قليلة الدراسة، لكي أتمكن من تحديد الفجوات البحثية المحتملة في قطاع القانون والدستور الأردني.

**Related KPIs:** K13, K14

### US-10 — Data and Classification Quality

بصفتي صانع قرار، أريد الاطلاع على دقة تصنيف الأبحاث ونسب البيانات الناقصة، لكي أتمكن من فهم حدود المؤشرات ومدى موثوقية النتائج قبل اتخاذ القرارات.

**Related KPIs:** K15, K16

---


## 2. KPI Definitions

المؤشرات التالية مبنية على خطة التدريب الكاملة للمشروع.
طرق الحساب وحقول البيانات وطرق العرض مقترحة مبدئياً،
وتخضع للمراجعة الفنية واعتماد المشرفة.

### K1 — Research Production by Year

- **Name:** الإنتاج البحثي السنوي.
- **Question:** كم ننتج من الأبحاث سنوياً؟
- **Calculation:** عدد معرّفات الأبحاث الفريدة لكل سنة نشر معلومة داخل نطاق السنوات المحدد، مع شمول سنة البداية والنهاية واستبعاد الأعمال بلا سنة نشر. يُحسب كل عمل مرة واحدة.
- **Required Fields:** id, publication_year.
- **Note:** لا يعني غياب سنة من البيانات أن إنتاجها يساوي صفراً؛ يجب تمييز غياب البيانات عن الصفر الفعلي.
- **Visualization:** Line Chart.
- **Calculation Owner:** Batool.

### K2 — Research Distribution by Sector

- **Name:** توزيع الأبحاث حسب القطاع.
- **Question:** أين يتركز البحث العلمي؟
- **Calculation:** عدد الأبحاث الفريدة في كل قطاع أو فئة تحليلية، ونسبتها = (عدد الأبحاث الفريدة في الفئة / إجمالي الأبحاث الفريدة في النطاق نفسه) × 100. يستخدم المقام مجموعة الأعمال ذات سنة النشر المعلومة نفسها التي يعتمدها K1، بعد تطبيق نطاق السنوات المختار؛ ويشمل OTHER وUNCLASSIFIED. يحتسب كل عمل مرة واحدة وفق تصنيفه النهائي، أو ضمن UNCLASSIFIED عند غياب تصنيف نهائي. إذا لم توجد أعمال مطابقة للنطاق، تُعرض حالة عدم توفر بيانات ولا تُجرى قسمة على صفر.
- **Required Fields:** id, publication_year, final sector identifier (sector_id in the database; sector in the API).
- **Note:** تعرض الفئتان OTHER وUNCLASSIFIED بصورة منفصلة؛ ولا تجمعان في فئة واحدة. UNCLASSIFIED تسمية تحليلية فقط وليست قطاعاً إضافياً.
- **Visualization:** Horizontal Bar Chart.
- **Calculation Owner:** Batool.

### K3 — Compound Annual Growth Rate (CAGR)

- **Name:** معدل النمو السنوي المركب.
- **Question:** كيف يتغير الإنتاج البحثي لكل قطاع؟
- **Calculation:** ((Final Count / Initial Count) ^ (1 / Number of Years) - 1) × 100.
- **Required Fields:** id, publication_year, sector.
- **Visualization:** Bar Chart.
- **Calculation Owner:** Batool.
- **Note:** تحديد عدد الفترات الزمنية ومعالجة القطاعات ذات الإنتاج الابتدائي الصفري قبل اعتماد الحساب.

### K4 — Publication Language

- **Name:** لغة النشر العلمي.
- **Question:** ما لغة النشر في كل قطاع وسنة؟
- **Calculation:** عدد الأبحاث بكل لغة ونسبتها من مجموع الأبحاث العربية والإنجليزية، مع حساب نسبة العربية إلى الإنجليزية.
- **Required Fields:** id, language, publication_year, sector.
- **Visualization:** Stacked Bar Chart.
- **Calculation Owner:** Batool.

### K5 — Top 15 Research Institutions

- **Name:** المؤسسات الأكثر إنتاجاً للأبحاث.
- **Question:** من ينتج أكثر؟
- **Calculation:** عدد الأبحاث الفريدة المرتبطة بكل مؤسسة أردنية، وترتيب المؤسسات تنازلياً واختيار أعلى 15 مؤسسة.
- **Required Fields:** id, institution_id, institution_name, country_code.
- **Visualization:** Horizontal Bar Chart.
- **Calculation Owner:** Batool.

### K6 — Citation Impact

- **Name:** أثر الاستشهادات المرجعية.
- **Question:** كيف يختلف أثر الاستشهادات بين المؤسسات والقطاعات؟
- **Calculation:** حساب الاستشهادات لكل بحث نسبة إلى عمره، ثم حساب المتوسط والوسيط لكل مؤسسة وقطاع.
- **Required Fields:** id, cited_by_count, publication_year, institution_id, sector.
- **Visualization:** Bar Chart and Table.
- **Calculation Owner:** Batool.
- **Note:** الاتفاق على طريقة تطبيع عمر البحث ومعالجة أبحاث السنة الحالية. لا يستخدم المؤشر لتقييم جودة الباحثين بأعيانهم.

### K7 — Open Access Rate

- **Name:** نسبة الأبحاث ذات الوصول المفتوح.
- **Question:** هل النشر العلمي مفتوح؟
- **Calculation:** (عدد الأبحاث ذات الوصول المفتوح / عدد الأبحاث ذات حالة الوصول المعروفة) × 100 لكل قطاع.
- **Required Fields:** id, open_access.is_oa, sector.
- **Visualization:** Bar Chart.
- **Calculation Owner:** Batool.

### K8 — Local Research Collaboration

- **Name:** التعاون البحثي المحلي.
- **Question:** هل تتعاون المؤسسات الأردنية محلياً؟
- **Calculation:** (عدد الأبحاث المرتبطة بمؤسستين أردنيتين مختلفتين أو أكثر / إجمالي الأبحاث ضمن النطاق) × 100.
- **Required Fields:** id, institution_id, country_code.
- **Visualization:** KPI Card and Trend Chart.
- **Calculation Owner:** Batool.

### K9 — International Research Collaboration

- **Name:** التعاون البحثي الدولي.
- **Question:** هل تتعاون المؤسسات الأردنية دولياً؟
- **Calculation:** (عدد الأبحاث التي تتضمن مؤسسة من خارج الأردن / إجمالي الأبحاث ضمن النطاق) × 100، مع ترتيب أعلى 10 دول حسب عدد الأبحاث المشتركة.
- **Required Fields:** id, institution_id, country_code.
- **Visualization:** KPI Card and Horizontal Bar Chart.
- **Calculation Owner:** Batool.

### K10 — Collaboration Network Centrality

- **Name:** مركزية المؤسسات في شبكة التعاون.
- **Question:** من يحتل موقعاً مركزياً في شبكة التعاون؟
- **Calculation:** حساب عدد المؤسسات المختلفة المرتبطة بكل مؤسسة من خلال الأبحاث المشتركة باستخدام Degree Centrality.
- **Required Fields:** id, institution_id, institution_name.
- **Visualization:** Network Graph and Ranking Table.
- **Calculation Owner:** Batool.

### K11 — Jordanian vs. International Journals

- **Name:** النشر في المجلات الأردنية والدولية.
- **Question:** أين ننشر الأبحاث؟
- **Calculation:** حساب عدد ونسبة الأبحاث المنشورة في المجلات الأردنية والدولية لكل قطاع، مع فصل الحالات غير المعروفة.
- **Required Fields:** id, source_id, source_type, source_country, sector.
- **Visualization:** Stacked Bar Chart.
- **Calculation Owner:** Batool.
- **Note:** التحقق من توفر بيانات بلد المجلة وتحديد قاعدة تصنيف المجلات.

### K12 — Research Gap Index

- **Name:** مؤشر الفجوة البحثية المركب.
- **Question:** أين توجد الفجوات البحثية؟
- **Calculation:** دمج أربعة مكونات بعد تطبيعها وتوحيد اتجاهها:
  1. انخفاض الإنتاج البحثي.
  2. انخفاض معدل النمو.
  3. انخفاض التعاون الدولي.
  4. انخفاض الوصول المفتوح.
- **Required Fields:** id, sector, publication_year, country_code, open_access.is_oa.
- **Visualization:** Ranked Bar Chart and KPI Card.
- **Design Owner:** Ayman.
- **Calculation Owner:** Batool.
- **Note:** طريقة التطبيع والأوزان ومعالجة القيم الناقصة تحتاج إلى اتفاق واعتماد.

### K13 — Legal Research Distribution

- **Name:** توزيع الأبحاث القانونية حسب الفروع.
- **Question:** ماذا يدرس الباحثون في القانون؟
- **Calculation:** عدد الأبحاث القانونية ونسبتها لكل فرع من فروع القانون السبعة عبر السنوات.
- **Required Fields:** id, publication_year, sector, law_branch.
- **Visualization:** Stacked Bar Chart.
- **Calculation Owner:** Abdulkareem.

### K14 — Constitutional Research Gaps

- **Name:** الموضوعات الدستورية قليلة الأبحاث.
- **Question:** ما الموضوعات الدستورية قليلة الدراسة؟
- **Calculation:** تحديد الموضوعات الدستورية التي يقل عدد أبحاثها عن خمسة أبحاث خلال عشر سنوات.
- **Required Fields:** id, title, abstract, publication_year, law_branch, constitutional_topic.
- **Visualization:** Table and Horizontal Bar Chart.
- **Owners:** Abdulkareem and Ayman.
- **Note:** اعتماد قائمة الموضوعات الدستورية المرجعية وآلية تصنيفها. قلة الأبحاث ضمن البيانات لا تعني بالضرورة غيابها بالكامل.

### K15 — Classification Accuracy

- **Name:** دقة التصنيف.
- **Question:** هل التصنيف موثوق؟
- **Calculation:** (عدد التصنيفات المطابقة للمراجعة اليدوية / إجمالي الأبحاث المراجعة يدوياً) × 100، باستخدام عينة من 100 بحث، بالإضافة إلى حساب نسبة الأبحاث المصنفة ضمن "أخرى".
- **Required Fields:** id, predicted_sector, manual_sector, sector.
- **Visualization:** KPI Cards and Comparison Chart.
- **Calculation Owner:** Abdulkareem.
- **Manual Review Owner:** Ayman.
- **Target:** نسبة الأبحاث المصنفة ضمن "أخرى" أقل من 10%.
- **Note:** نسبة OTHER مستقلة عن نسبة الأعمال غير المصنفة؛ لا تُحسب UNCLASSIFIED ضمن بسط نسبة OTHER. عند حساب نسبة OTHER على مستوى البيانات المعروضة، يُستخدم إجمالي الأعمال الفريدة في النطاق نفسه، بما فيها الأعمال غير المصنفة. تبقى معالجة غياب التنبؤ أو التصنيف المرجعي في عينة قياس الدقة بحاجة إلى اتفاق فني قبل اعتماد الحساب النهائي.

### K16 — Data Quality

- **Name:** جودة البيانات.
- **Question:** ما جودة البيانات المتوفرة؟
- **Calculation:** حساب نسبة الأبحاث التي تفتقد كل عنصر من العناصر التالية بشكل منفصل:
  1. الملخص.
  2. الانتماء المؤسسي.
  3. التصنيف الموضوعي.
- **Required Fields:** id, abstract, institution_id, topic_id.
- **Visualization:** KPI Cards and Bar Chart.
- **Calculation Owner:** Batool.

---

## 3. Priority Sectors

تعتمد وثيقة المتطلبات على القطاعات الاثني عشر المقترحة
في خطة التدريب الكاملة، وتخضع للاعتماد من المشرفة.

| ID | Sector | القطاع | المجالات المشمولة |
|---|---|---|---|
| S01 | Water | المياه | إدارة الموارد المائية، التحلية، المياه الجوفية، معالجة المياه العادمة |
| S02 | Energy and Renewable Energy | الطاقة والطاقة المتجددة | الطاقة الشمسية والرياح، كفاءة الطاقة، الصخر الزيتي، الشبكات |
| S03 | Health and Medical Sciences | الصحة والعلوم الطبية | الطب، الصيدلة، التمريض، الصحة العامة، الأمراض المزمنة |
| S04 | Agriculture and Food Security | الزراعة والأمن الغذائي | الإنتاج الزراعي، الثروة الحيوانية، التصحر، سلاسل الغذاء |
| S05 | Environment and Climate Change | البيئة والتغير المناخي | التلوث، التنوع الحيوي، التكيف مع المناخ، إدارة النفايات |
| S06 | Information Technology and AI | تكنولوجيا المعلومات والذكاء الاصطناعي | البرمجيات، الذكاء الاصطناعي، الأمن السيبراني، التحول الرقمي |
| S07 | Engineering and Industry | الهندسة والصناعة | الهندسة المدنية والميكانيكية والكهربائية، المواد، التصنيع |
| S08 | Education | التعليم | التعليم العام والعالي، المناهج، التعلم الإلكتروني |
| S09 | Economy, Business and Entrepreneurship | الاقتصاد والأعمال والريادة | الاقتصاد، المالية، المحاسبة، التسويق، الريادة، السياحة |
| S10 | Law and Governance | القانون والحوكمة | القانون، الدستور، الإدارة العامة، السياسات |
| S11 | Social Sciences and Humanities | العلوم الاجتماعية والإنسانية | علم الاجتماع، اللجوء والهجرة، الإعلام، الدراسات الدينية، الأدب، اللغة |
| S12 | Basic Sciences | العلوم الأساسية | الرياضيات، الفيزياء، الكيمياء، الأحياء |

### 3.1 Other and Unclassified Categories

| Code | المعنى | المعاملة |
|---|---|---|
| OTHER | أخرى: عمل تمت دراسته وتبين أنه خارج القطاعات الاثني عشر. | تصنيف نهائي مقصود، يظهر مستقلاً في K2 ويُحتسب في نسبة OTHER. |
| UNCLASSIFIED | غير مصنف: عمل لا يتوفر له تصنيف نهائي بعد. | تسمية تحليلية فقط، تظهر مستقلة في K2؛ ليست معرّف قطاع في جدول القطاعات ولا مخرج تصنيف صالحاً للنموذج. |

- لا يؤدي غياب الملخص أو عدم كفاية الأدلة تلقائياً إلى التصنيف OTHER؛ تُحال الحالات الملتبسة إلى المراجعة وفق دليل التصنيف AI-03.
- يشمل مقام K2 الفئتين، مع عرض كل فئة منفصلة.
- النسبة المستهدفة للأبحاث المصنفة ضمن "أخرى" تبقى أقل من 10%، دون خلطها بالأعمال غير المصنفة.

### 3.2 Deep-Dive Sector: Law and Governance

القانون والحوكمة هو قطاع التعمق المعتمد في المشروع،
مع التركيز على القانون والدستور الأردني.

| ID | Law Branch | الفرع القانوني |
|---|---|---|
| L01 | Constitutional Law | القانون الدستوري |
| L02 | Administrative Law | القانون الإداري |
| L03 | Criminal Law | القانون الجزائي |
| L04 | Civil and Commercial Law | القانون المدني والتجاري |
| L05 | Personal Status Law | الأحوال الشخصية |
| L06 | International Law | القانون الدولي |
| L07 | Other | أخرى |

### 3.3 Classification Requirements

- استخدام جدول مطابقة بين تخصصات OpenAlex والقطاعات.
- استخدام نموذج Ollama المحلي وفق نطاق التصنيف المحدد في الخطة.
- مراجعة عينة من 100 بحث يدوياً لقياس دقة التصنيف.
- توثيق قواعد التصنيف والحالات الملتبسة بالتنسيق مع الفريق.
- دعم تعديل القطاعات مستقبلاً دون تغيير بنية النظام.

---

## 4. Main Dashboard KPIs

تعرض الصفحة الرئيسية للوحة المؤشرات المؤشرات الستة التالية،
وفقاً لخطة التدريب الكاملة للمشروع.

| KPI | Indicator | المؤشر | Proposed Visualization |
|---|---|---|---|
| K1 | Research Production | الإنتاج البحثي السنوي | Line Chart |
| K2 | Research Distribution | توزيع الأبحاث حسب القطاع | Horizontal Bar Chart |
| K3 | CAGR | معدل النمو السنوي المركب | Bar Chart |
| K8 | Local Collaboration | التعاون البحثي المحلي | KPI Card |
| K9 | International Collaboration | التعاون البحثي الدولي | KPI Card |
| K12 | Research Gap Index | مؤشر الفجوة البحثية | Ranked Bar Chart |

### 4.1 Detailed Indicators

تعرض المؤشرات التالية في صفحات التفاصيل:

- K4: Publication Language
- K5: Top 15 Research Institutions
- K6: Citation Impact
- K7: Open Access Rate
- K10: Collaboration Network Centrality
- K11: Jordanian vs. International Journals
- K13: Legal Research Distribution
- K14: Constitutional Research Gaps

### 4.2 About the Data

تعرض صفحة "عن البيانات" المؤشرين التاليين:

- K15: Classification Accuracy
- K16: Data Quality

تهدف هذه الصفحة إلى توضيح جودة البيانات وحدود النتائج
لمساعدة صانع القرار على تفسير المؤشرات بصورة صحيحة.

---

## 5. Revision History and References

| Version | Date | Changes |
|---|---|---|
| 0.1 | 2026-12-16 | Initial user stories, KPI definitions and priority sectors. |
| 0.2 | 2026-12-28 | Clarified data scope, K1 and K2 counting, OTHER and UNCLASSIFIED, and the OTHER quality ratio. Preserved the original 10 user stories, 16 KPIs, 12 priority sectors and 7 law branches. Year range was pending confirmation at this version. |
| 0.3 | 2026-12-28 | Fixed the inclusive publication-year scope to 2016–2026, excluded 2027 from the project and KPI population, and documented the preliminary in-scope count of 125,497 from DS-01. |

- [BIT-01 — Requirements and KPI definitions, PR #2](https://github.com/nouhanicst2027-sudo/jordan_research_map/pull/2)
- [AI-02 — API contract](https://github.com/nouhanicst2027-sudo/jordan_research_map/blob/main/docs/api_contract.md)
- [AI-03 — Labeling guide, PR #6](https://github.com/nouhanicst2027-sudo/jordan_research_map/pull/6)
- [DS-01 — Data exploration, PR #10](https://github.com/nouhanicst2027-sudo/jordan_research_map/pull/10)
- Week 2 Plan: Epoch 1, Days 4–6 (Reaching Milestone 1), p. 3 — decisions and year range.
