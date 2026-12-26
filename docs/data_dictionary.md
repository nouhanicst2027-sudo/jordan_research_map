# Data Dictionary — Jordan Research Map

| Item | Details |
| --- | --- |
| Task | BIT-02 — Database Schema Design |
| Author | Ayman (BIT) |
| Reviewer | Batool |
| Version | 0.2 — Draft for review |
| Scope | 12 proposed tables |
| Companion | docs/erd.png (updated ERD draft: nullable author_id and raw_author_name) |
| Inputs | Full Training Plan, requirements.md (BIT-01 draft), data_profile.md (DS-01), works_200.json |

## 1. Conventions

- PK = Primary Key؛ FK = Foreign Key؛ NN = NOT NULL.
- الحقل الاختياري يسمح بـ NULL، أي قيمة غير متاحة أو لم تُحدد بعد؛ لا يستعاض عنها بصفر أو False أو تصنيف «أخرى».
- المسارات في عمود المصدر تشير إلى الحقول الفعلية داخل سجل العمل في عينة OpenAlex، إلا إذا ذُكر أن الحقل مشتق أو داخلي أو يحتاج إثراء.
- الأمثلة المستخرجة من العينة تستخدم معرّفات OpenAlex الكاملة. الأمثلة المختصرة الموسومة «توضيحي» ليست مخرجات معالجة معتمدة.
- أنواع البيانات مبدئية وفق DBML؛ يحدد تنفيذ DS-03 تفاصيل المحرك والقيود والفهارس بعد المراجعة.

## 2. Core research data

### works
سجل واحد لكل عمل بحثي.

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| work_id | varchar, PK | `id` | معرّف العمل الفريد؛ `https://openalex.org/W4241534370` |
| title | text, NN | `title` | عنوان العمل؛ Food Traceability in Jordan: Current Perspectives |
| doi | varchar, nullable | `doi` | المعرّف الرقمي؛ `https://doi.org/10.1007/978-3-030-66820-4` |
| publication_year | int, nullable | `publication_year` | سنة النشر؛ 2021 |
| publication_date | date, nullable | `publication_date` | تاريخ النشر كما ورد؛ 2021-01-01 |
| language | varchar(10), nullable | `language` | رمز اللغة؛ en أو ar |
| work_type | varchar, nullable | `type` | نوع العمل؛ book |
| cited_by_count | int, nullable | `cited_by_count` | عدد الاستشهادات؛ 15 |
| is_oa | boolean, nullable | `open_access.is_oa` | حالة الوصول المفتوح؛ false مغلق، true مفتوح، NULL غير معروف |
| abstract | text, nullable | `abstract_inverted_index` (derived) | إعادة بناء نص الملخص وفق مواقع الكلمات؛ مثال: NULL في العمل الأول |
| snapshot_date | date, nullable | ETL extraction date (internal) | تاريخ سحب القيم من المصدر؛ 2026-12-16 (توضيحي لا يثبت تاريخ سحب العينة) |
| primary_source_id | varchar, FK, nullable | `primary_location.source.id` | مرجع إلى sources؛ `https://openalex.org/S4210220008` |

### sources
مصادر النشر الرئيسية، بما فيها المجلات وغيرها.

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| source_id | varchar, PK | `primary_location.source.id` | معرّف مصدر النشر؛ `https://openalex.org/S4210220008` |
| name | varchar, nullable | `primary_location.source.display_name` | اسم المصدر؛ Springer briefs in molecular science |
| source_type | varchar, nullable | `primary_location.source.type` | نوع المصدر؛ book series |
| country_code | varchar(2), nullable | Source enrichment (not in sample) | دولة مصدر النشر، ليست دولة المؤلف أو المؤسسة؛ NULL بالعينة لغياب الحقل. التأكد من طريقة الإثراء مع بتول |

## 3. Authors and institutional affiliations

### authors
المؤلفون الذين تتوفر لهم معرّفات OpenAlex. لا ينشأ سجل بمُعرّف زائف لمؤلف مجهول.

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| author_id | varchar, PK | `authorships[].author.id` | معرّف المؤلف؛ `https://openalex.org/A5047086293` |
| name | varchar, nullable | `authorships[].author.display_name` | اسم المؤلف؛ Moawiya Ahmad Haddad |
| orcid | varchar, nullable | `authorships[].author.orcid` | معرّف ORCID إن توفر؛ `https://orcid.org/0000-0001-8616-2809` |

### work_authorships
سجل مشاركة تأليف يربط العمل بمؤلف معروف أو يحتفظ بمشاركة مؤلف غير معرّف.

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| authorship_id | bigint, PK, increment | Internal generated key | معرّف المشاركة؛ 1 (توضيحي) |
| work_id | varchar, FK, NN | `id` | معرّف العمل المرتبط؛ `https://openalex.org/W4241534370` |
| author_id | varchar, FK, nullable | `authorships[].author.id` | معرّف المؤلف؛ `https://openalex.org/A5047086293` أو NULL |
| raw_author_name | varchar, nullable | `authorships[].raw_author_name` | الاسم الخام للمشاركة، خصوصاً عند غياب معرف المؤلف؛ Moawiya A. Haddad |
| author_position | varchar, nullable | `authorships[].author_position` | موضع المؤلف؛ first |

Constraint proposal: unique `(work_id, author_id)` for known author IDs. عند NULL يجب السماح بعدة مشاركات مستقلة للعمل نفسه؛ لا تُدمج أسماء مجهولة تلقائياً. يتحقق التنفيذ من سلوك UNIQUE مع NULL ومن آلية إعادة التحميل الآمن، ويحتفظ بالمؤسسات المرتبطة بكل مشاركة.

### institutions

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| institution_id | varchar, PK | `authorships[].institutions[].id` | معرّف المؤسسة؛ `https://openalex.org/I33926330` |
| name | varchar, nullable | `authorships[].institutions[].display_name` | اسم المؤسسة؛ Al-Balqa Applied University |
| country_code | varchar(2), nullable | `authorships[].institutions[].country_code` | بلد المؤسسة؛ JO |
| institution_type | varchar, nullable | `authorships[].institutions[].type` | نوع المؤسسة؛ education |
| ror | varchar, nullable | `authorships[].institutions[].ror` | معرّف ROR؛ `https://ror.org/00qedmt22` |

### authorship_institutions

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| authorship_id | bigint, PK/FK, NN | Internal reference to work_authorships | المشاركة المرتبطة؛ 1 (توضيحي) |
| institution_id | varchar, PK/FK, NN | `authorships[].institutions[].id` | المؤسسة المرتبطة؛ `https://openalex.org/I33926330` |

Composite PK: `(authorship_id, institution_id)`. يحفظ ارتباط المؤسسة بالمشاركة في البحث نفسه، وليس انتماءً دائماً للمؤلف. مؤشرات المؤسسات والتعاون تستخدم معرّفات الأعمال والمؤسسات الفريدة بعد الربط.

## 4. OpenAlex subject topics

### topics

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| topic_id | varchar, PK | `topics[].id` | معرّف الموضوع؛ `https://openalex.org/T12486` |
| name | varchar, nullable | `topics[].display_name` | اسم الموضوع؛ Food Supply Chain Traceability |
| subfield_id | varchar, nullable | `topics[].subfield.id` | معرّف المجال الفرعي؛ `https://openalex.org/subfields/1106` |
| subfield_name | varchar, nullable | `topics[].subfield.display_name` | المجال الفرعي؛ Food Science |
| field_id | varchar, nullable | `topics[].field.id` | معرّف المجال؛ `https://openalex.org/fields/11` |
| field_name | varchar, nullable | `topics[].field.display_name` | المجال؛ Agricultural and Biological Sciences |
| domain_id | varchar, nullable | `topics[].domain.id` | معرّف النطاق؛ `https://openalex.org/domains/1` |
| domain_name | varchar, nullable | `topics[].domain.display_name` | النطاق؛ Life Sciences |

### work_topics

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| work_id | varchar, PK/FK, NN | `id` | العمل المرتبط؛ `https://openalex.org/W4241534370` |
| topic_id | varchar, PK/FK, NN | `topics[].id` | الموضوع المرتبط؛ `https://openalex.org/T12486` |
| is_primary | boolean, nullable | Compare `primary_topic.id` with `topics[].id` | هل هو الموضوع الرئيسي؟ true للمثال |
| score | float, nullable | `topics[].score` | درجة ارتباط الموضوع بالعمل؛ 0.9868 تقريباً |

Composite PK: `(work_id, topic_id)`. تُحفظ العلاقة مع الموضوع الرئيسي عند توفره حتى إذا تطلب ذلك إضافة موضوع من primary_topic إلى القائمة. لا تُخلط موضوعات OpenAlex مع قطاعات المشروع.

## 5. Project classifications

### sectors
قاموس القطاعات المرجعيّة للمشروع؛ لا تأتي أسماء القطاعات من OpenAlex مباشرة.

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| sector_id | varchar, PK | BIT-01 requirements (proposed list) | رمز القطاع؛ S04 |
| name_ar | varchar, nullable | BIT-01 requirements | الاسم العربي؛ الزراعة والأمن الغذائي |
| name_en | varchar, nullable | BIT-01 requirements | الاسم الإنجليزي؛ Agriculture and Food Security |

يحتاج القاموس اعتماد القطاعات الـ12 ورمز «أخرى» بتمييزه عن البحث الذي لم يُصنف بعد.

### classifications

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| work_id | varchar, PK/FK | Internal reference to works | معرّف العمل؛ `https://openalex.org/W4241534370` |
| sector_id | varchar, FK, nullable | Final project classification | القطاع النهائي؛ S04 (توضيحي) |
| predicted_sector_id | varchar, FK, nullable | AI classifier output | القطاع المتوقع آلياً؛ S04 (توضيحي) |
| manual_sector_id | varchar, FK, nullable | Manual review | القطاع الذي اختاره المراجع؛ S04 (توضيحي)؛ NULL قبل المراجعة |
| classification_method | varchar, nullable | Classification workflow (internal) | طريقة التصنيف؛ manual أو ai (توضيحي؛ التسمية تحتاج اتفاقاً) |
| law_branch | varchar, nullable | Legal classifier / reference list | فرع القانون؛ القانون الدستوري (توضيحي) |
| summary_ar | text, nullable | Project-generated summary | ملخص عربي للأغراض التطبيقية عند توفره؛ NULL قبل توليده |

التصميم يقترح صفاً واحداً لكل عمل في هذه المرحلة، وقطاعاً نهائياً واحداً. لا يجب استخدام NULL كقطاع «أخرى». إذا احتاج الفريق تصنيفاً متعدد القطاعات، أو تاريخاً لإصدارات النماذج والمراجعات، يلزم تعديل التصميم.

## 6. Constitutional research topics

### constitutional_topics

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| constitutional_topic_id | varchar, PK | Project reference list (pending approval) | رمز الموضوع؛ CT01 (توضيحي) |
| name_ar | varchar, nullable | Project reference list | عنوان الموضوع؛ الحقوق والحريات (توضيحي) |
| name_en | varchar, nullable | Project reference list | الحقوق والحريات بالإنجليزية؛ Rights and Freedoms (توضيحي) |

### work_constitutional_topics

| Field | Type / Constraints | Source | Description and example |
| --- | --- | --- | --- |
| work_id | varchar, PK/FK, NN | Internal reference to works | معرف العمل المصنف ضمن موضوع دستوري |
| constitutional_topic_id | varchar, PK/FK, NN | Project classification output | معرف الموضوع المرتبط؛ CT01 (توضيحي) |

Composite PK: `(work_id, constitutional_topic_id)`. يسمح بربط البحث بأكثر من موضوع دستوري وبعرض الموضوعات ذات صفر أبحاث عبر LEFT JOIN على القاموس. يلزم التحقق من اكتمال تصنيف الأعمال المؤهلة قبل تفسير صفر روابط على أنه عدم وجود أبحاث، أو إضافة حالة مراجعة إذا كانت المعالجة تدريجية.

## 7. KPI traceability

| KPI | Tables / main fields | Readiness and caveats |
| --- | --- | --- |
| K1 | works: work_id, publication_year | حساب العدد الفريد؛ نطاق السنوات يحتاج اتفاقاً |
| K2 | works, classifications, sectors: sector_id | يتطلب التصنيف النهائي |
| K3 | works, classifications: publication_year, sector_id | اعتماد طريقة التعامل مع البداية الصفرية والفترات |
| K4 | works, classifications: language, publication_year, sector_id | مراعاة اللغات غير المحددة والنطاق |
| K5 | works, work_authorships, authorship_institutions, institutions | COUNT DISTINCT work_id لكل مؤسسة أردنية |
| K6 | works: cited_by_count, publication_date, publication_year, snapshot_date؛ التصنيف والمؤسسات | اعتماد تطبيع عمر البحث وتاريخ القياس |
| K7 | works, classifications: is_oa, sector_id | عدم اعتبار NULL حالة مغلقة |
| K8 | works, work_authorships, authorship_institutions, institutions: institution_id, country_code | مؤسستان أردنيتان مختلفتان على الأقل؛ عدّ الأعمال الفريدة |
| K9 | نفس مسار K8 | التمييز بين المؤسسات الأردنية والدول الأخرى والقيم المجهولة |
| K10 | نفس مسار K8 | اشتقاق حواف التعاون من المؤسسات المختلفة في العمل نفسه |
| K11 | works, sources, classifications: primary_source_id, source_type, country_code, sector_id | بلد المصدر غائب من العينة؛ الإثراء وقاعدة تصنيف المجلات معلقان |
| K12 | works, classifications, sectors, work_authorships, authorship_institutions, institutions | الحقول تدعم المكونات المقترحة؛ الأوزان والتطبيع يحتاجان اعتماداً |
| K13 | works, classifications: publication_year, sector_id, law_branch | اعتماد فروع القانون وتصنيف الأبحاث |
| K14 | works, classifications, constitutional_topics, work_constitutional_topics | اعتماد القائمة والفترة والتحقق من اكتمال التصنيف |
| K15 | classifications: predicted_sector_id, manual_sector_id, sector_id | احتساب الدقة على الأعمال المراجعة يدوياً ذات التوقع المتاح؛ اعتماد طريقة معالجة الحالات المفقودة |
| K16 | works: abstract؛ روابط المؤسسات والموضوعات | حساب نقص كل عنصر على مستوى العمل وليس على عدد الروابط |

هذا الجدول يثبت إمكانية تتبع متطلبات الحقول على مستوى التصميم، وليس نجاح اختبار SQL أو تحقق صحة النتائج الفعلية.

## 8. Sample findings and review decisions

من الفحص المباشر لعينة `works_200.json`:

- 200 عمل، و1,139 مشاركة تأليف. 25 مشاركة تفتقد معرف المؤلف، منها 22 مرتبطة بمؤسسات. **التعديل المطبق في مسودة ERD للمراجعة:** أصبح work_authorships.author_id اختيارياً وأضيف raw_author_name. الحفاظ على المشاركة والمؤسسات حتى إذا لم تتوفر هوية المؤلف.
- لا يحتوي أي من سجلات المصادر الرئيسية في العينة على مفتاح country_code؛ وتفتقد 6 أعمال معرّف المصدر الرئيسي. لذلك primary_source_id وsources.country_code اختياريان، ولا يُستنتج بلد المجلة من بلد المؤلف.
- 35 عملاً بلا ملخص قابل لإعادة البناء من الحقل abstract_inverted_index؛ تحفظ القيمة NULL. كل الأعمال في العينة لها موضوعات في topics وحالة is_oa معروفة، لكن لا يُفترض هذا في البيانات الكاملة.
- DS-01 يذكر 25 عملاً بسنة نشر 2027 في النطاق العربي والإنجليزي الكامل؛ يلزم فحصها وتحديد الفترة النهائية مع الفريق، ولا تُحذف من المصدر تلقائياً.
- الاتفاق مع بتول على الإثراء والمعالجة ومفاتيح التحميل. الاتفاق مع عبد الكريم على مخرجات التصنيف والقطاعات وفروع القانون والموضوعات الدستورية.
- حفظ الجداول المقترحة بما يتوافق مع DBML؛ بعد مراجعة بتول، يحدّث المخطط والقاموس معاً ويُرفعان للمراجعة عبر PR. لا تمثل هذه المسودة قاعدة بيانات منفذة أو اعتماداً رسمياً.
