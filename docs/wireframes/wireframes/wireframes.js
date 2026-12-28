
const pages = [
  ["01-overview", "النظرة العامة", "لمحة موحّدة عن الإنتاج البحثي وتوزيعه والتعاون والفجوات.", "▦"],
  ["02-sectors", "القطاعات", "مقارنة القطاعات حسب حجم النشر ولغته وإتاحة الأبحاث.", "▥"],
  ["03-institutions", "المؤسسات البحثية", "استعراض الإنتاج البحثي للمؤسسات الأردنية وموقع قياس أثر الاستشهادات.", "▤"],
  ["04-collaboration", "التعاون البحثي", "اتجاه التعاون المحلي، والشركاء الدوليون، وشبكة المؤسسات.", "◎"],
  ["05-law-constitution", "القانون والدستور الأردني", "تعمّق في أبحاث القانون والحوكمة وفروع القانون والموضوعات الدستورية.", "§"],
  ["06-research-gaps", "الفجوات البحثية", "موضع مقارنة القطاعات بعد اعتماد منهجية مؤشر الفجوة المركب.", "◫"],
  ["07-research-assistant", "المساعد البحثي", "طرح أسئلة بالعربية والرجوع إلى الأبحاث التي تدعم الإجابة.", "◇"],
];

const sectors = ["الصحة والعلوم الطبية", "الهندسة والصناعة", "التعليم", "المياه"];
const number = value => Number(value).toLocaleString("en-US");
const ltr = value => '<bdi dir="ltr">' + value + '</bdi>';
const badge = id => '<span class="kpi" dir="ltr">' + id + '</span>';
const note = text => '<p class="note">' + text + '</p>';
const panel = (title, id, caption, body, modifier = "") =>
  '<section class="panel ' + modifier + '"><div class="panel-head"><h2>' + title + '</h2>' +
  (id ? badge(id) : "") + '</div><p class="caption">' + caption + '</p>' + body + '</section>';

const pending = text => '<div class="blank"><span class="pending">بانتظار الاعتماد</span><p>' + text + '</p></div>';
const metric = (value, text) => '<bdi class="metric" dir="ltr">' + value + '</bdi><p class="caption">' + text + '</p>';

function bars(labels, values, maximum, format = number) {
  return '<div class="rows">' + labels.map((label, index) =>
    '<div class="bar-row"><span>' + label + '</span><div class="track"><span style="width:' +
    (values[index] / maximum * 100) + '%"></span></div><b>' + ltr(format(values[index], index)) + '</b></div>'
  ).join("") + '</div>';
}

function stacked(labels, groups, formats = groups.map(group => group.join(" / "))) {
  return '<div class="rows">' + labels.map((label, index) =>
    '<div class="bar-row"><span>' + label + '</span><div class="track">' +
    groups[index].map(value => '<span style="width:' + value + '%"></span>').join("") +
    '</div><b>' + ltr(formats[index]) + '</b></div>'
  ).join("") + '</div>';
}

function legend(items) {
  return '<div class="legend">' + items.map(([label, color]) =>
    '<span><i class="dot" style="background:' + color + '"></i>' + label + '</span>'
  ).join("") + '</div>';
}

function trend(values, ceiling, ticks, suffix = "") {
  const axis = ticks.map(value => {
    const y = 112 - value / ceiling * 92;
    return '<path d="M48 ' + y + 'H367" stroke="#dbe5e7"/><text x="41" y="' +
      (y + 4) + '" text-anchor="end">' + number(value) + suffix + '</text>';
  }).join("");
  const points = values.map((value, index) => [52 + index * 76, 112 - value / ceiling * 92]);
  return '<svg class="plot" dir="ltr" viewBox="0 0 378 140" aria-label="رسم خطي توضيحي">' + axis +
    '<polyline fill="none" stroke="#197568" stroke-width="3" stroke-linejoin="round" points="' +
    points.map(point => point.join(",")).join(" ") + '"/>' +
    points.map(([x,y], i) => '<circle cx="' + x + '" cy="' + y + '" r="4" fill="#197568"/>' +
      '<text x="' + x + '" y="132" text-anchor="middle">' + (2020 + i) + '</text>').join("") + '</svg>';
}

function table(headers, rows) {
  return '<table><thead><tr>' + headers.map(x => '<th>' + x + '</th>').join("") +
    '</tr></thead><tbody>' + rows.map(row => '<tr>' + row.map(x => '<td>' + x + '</td>').join("") +
      '</tr>').join("") + '</tbody></table>';
}

// Illustrative values for the displayed period only; not project statistics.
const projectRange = "2016–2026";
const displayRange = "2020–2024";
const yearCounts = [820,920,970,1110,1240];
const totalWorks = yearCounts.reduce((sum,count)=>sum+count,0);
const sectorDistribution = [
  ["S03","الصحة والعلوم الطبية",1240],["S07","الهندسة والصناعة",890],
  ["S08","التعليم",620],["S01","المياه",480],["S10","القانون والحوكمة",388],
  ["UNCLASSIFIED","غير مصنفة",280],["S06","تكنولوجيا المعلومات والذكاء الاصطناعي",270],
  ["OTHER","أخرى",220],["S09","الاقتصاد والأعمال والريادة",190],
  ["S05","البيئة والتغير المناخي",130],["S02","الطاقة والطاقة المتجددة",100],
  ["S04","الزراعة والأمن الغذائي",95],["S11","العلوم الاجتماعية والإنسانية",85],
  ["S12","العلوم الأساسية",72]
].sort((a,b)=>b[2]-a[2]||a[0].localeCompare(b[0]));
const share = count => (100 * count / totalWorks).toFixed(2) + "%";
const distributionCount = code => sectorDistribution.find(item=>item[0]===code)[2];
function sectorBars(entries) {
  return '<div class="rows sector-rows">' + entries.map(([code,label,count]) => {
    const type = code === "OTHER" ? " other" : code === "UNCLASSIFIED" ? " unclassified" : "";
    return '<div class="bar-row' + type + '"><span>' + label +
      '</span><div class="track"><span style="width:' + (count / 1500 * 100) +
      '%"></span></div><b>' + ltr(number(count) + " · " + share(count)) + '</b></div>';
  }).join("") + '</div>';
}
function sectorPanel(full=false) {
  const selected = sectorDistribution.filter((item,i)=>i<4||["OTHER","UNCLASSIFIED"].includes(item[0]));
  const graph = full ? '<div class="sector-columns">' + sectorBars(sectorDistribution.slice(0,7)) +
    sectorBars(sectorDistribution.slice(7)) + '</div>' : sectorBars(selected);
  return panel("توزيع الأبحاث حسب القطاع","K2","إجمالي الأعمال في الفترة: " + ltr(number(totalWorks)) +
    (full ? " · جميع القطاعات والفئتين" : " · أعلى 4 قطاعات والفئتان"),graph +
    note((full ? "" : "ثمانية قطاعات مسجّلة غير معروضة، لكنها ضمن المقام. ") +
      "«أخرى»: خارج القطاعات. «غير مصنفة»: بلا تصنيف نهائي."), full ? "wide" : "");
}

const growth = pending("موضع رسم الأعمدة حسب القطاع. تُعرض القيم بعد تحديد الفترات ومعالجة سنة البداية ذات الإنتاج الصفري.");
const gap = pending("موضع ترتيب القطاعات بعد اعتماد الأوزان والتطبيع ومعالجة القيم الناقصة.");

function overview() {
  return '<div class="grid three">' +
    panel("الإنتاج البحثي السنوي", "K1", "إجمالي الأعمال الفريدة في الفترة: " + ltr(number(totalWorks)),
      trend(yearCounts,1500,[0,500,1000,1500])) +
    sectorPanel() +
    panel("معدل النمو السنوي المركب", "K3", "مقارنة النمو حسب القطاع", growth) +
    panel("التعاون البحثي المحلي", "K8", "حصة الأعمال المشتركة محلياً", metric("21%", "أعمال تربط مؤسستين أردنيتين أو أكثر")) +
    panel("التعاون البحثي الدولي", "K9", "حصة الأعمال ذات التعاون الدولي", metric("31%", "أعمال شاركت فيها مؤسسة خارج الأردن")) +
    panel("مؤشر الفجوة البحثية", "K12", "مقارنة الفجوة المركبة حسب القطاع", gap) +
    panel("عن البيانات", "", "ملخص جودة البيانات والتصنيف",
      '<div class="quality"><div><h3>' + badge("K15") + 'دقة التصنيف</h3>' +
      note("دقة التصنيف: بانتظار تقييم العينة المراجعة يدوياً. حصة «أخرى» " + ltr(share(distributionCount("OTHER"))) + "، وحصة «غير مصنفة» " + ltr(share(distributionCount("UNCLASSIFIED"))) + " في المثال الافتراضي؛ الفئتان منفصلتان.") +
      '</div><div><h3>' + badge("K16") + 'جودة البيانات</h3>' +
      bars(["الملخص", "الانتماء المؤسسي", "التصنيف الموضوعي"],[18,9,5],100,value=>value+"%") +
      note("نسب النقص التوضيحية لكل حقل على حدة.") + '</div></div>', "wide") + '</div>';
}

function sectorPage() {
  return '<div class="grid two">' + sectorPanel(true) +
    panel("لغة النشر العلمي", "K4", "مثال يقارن حصتي العربية والإنجليزية ضمن كل قطاع",
      stacked(sectors, [[26,74],[18,82],[61,39],[33,67]], ["26% / 74%","18% / 82%","61% / 39%","33% / 67%"]) +
      legend([["العربية","var(--teal)"],["الإنجليزية","var(--blue)"]]) +
      note("النطاق المعتمد عربي وإنجليزي فقط؛ اللغات الأخرى وغير المحددة خارج نطاق العرض.")) +
    panel("الوصول المفتوح حسب القطاع", "K7", "الأشرطة توزّع جميع الأعمال حسب حالة الوصول",
      stacked(sectors, [[52,38,10],[42,48,10],[59,30,11],[47,43,10]],
        ["58%","47%","66%","52%"]) +
      legend([["مفتوح","var(--teal)"],["مغلق","var(--blue)"],["غير معروف","var(--unknown-access)"]]) +
      note("النسبة بجانب كل شريط هي حصة الوصول المفتوح من الأعمال ذات الحالة المعروفة فقط."), "access-state") +
    panel("المجلات الأردنية والدولية", "K11", "مكان المقارنة حسب القطاع",
      pending("موضع أعمدة مكدّسة للمجلات الأردنية والدولية والحالات غير المعروفة. يلزم التحقق من إثراء بلد المصدر واعتماد قاعدة التصنيف.")) +
    panel("النمو حسب القطاع", "K3", "التفصيل بحسب الفترة المختارة", growth) + '</div>';
}

function institutions() {
  const names = ["المؤسسة أ", "المؤسسة ب", "المؤسسة ج", "المؤسسة د", "المؤسسة هـ", "المؤسسة و"];
  return '<div class="grid two">' +
    panel("المؤسسات الأكثر إنتاجاً للأبحاث", "K5", "عدد الأعمال لكل مؤسسة · مثال على عرض أول 6 من ترتيب أعلى 15",
      bars(names,[720,610,455,390,280,210],800) + note("أسماء المؤسسات افتراضية. قد يرتبط العمل بأكثر من مؤسسة.")) +
    panel("أثر الاستشهادات المرجعية", "K6", "موضع مقارنة متوسط ووسيط الأثر حسب المؤسسة والقطاع",
      pending("يُعرض رسم الأعمدة والجدول بعد اعتماد تطبيع عمر البحث ومعالجة أبحاث السنة الحالية.") +
      table(["المؤسسة","المتوسط","الوسيط"], names.slice(0,3).map(name=>[name,"—","—"]))) +
    '</div>';
}

function collaboration() {
  const network = '<svg class="network" viewBox="0 0 440 190" aria-label="مثال افتراضي لشبكة التعاون">' +
    '<path d="M210 88L83 55L109 137L210 88L352 48L340 137L210 88L195 152" fill="none" stroke="#8db2ba" stroke-width="2"/>' +
    [[210,88,"أ"],[83,55,"ب"],[109,137,"ج"],[352,48,"د"],[340,137,"هـ"],[195,152,"و"]].map(([x,y,label],i)=>
      '<circle cx="'+x+'" cy="'+y+'" r="'+(i===0?20:14)+'" fill="'+(i===0?"#197568":"#d8efea")+'"/>' +
      '<text x="'+x+'" y="'+(y+4)+'" text-anchor="middle" style="font-weight:bold;fill:'+(i===0?"#fff":"#192f3b")+'">'+label+'</text>').join("") +
    '</svg>';
  return '<div class="grid two">' +
    panel("اتجاه التعاون المحلي", "K8", "النسبة الإجمالية 21% للفترة · آخر سنة 24%",
      trend([17,20,19,22,24],30,[0,10,20,30],"%")) +
    panel("الشركاء الدوليون", "K9", "نسبة التعاون 31% للفترة · أول 4 من ترتيب أعلى 10 دول",
      bars(["الدولة أ","الدولة ب","الدولة ج","الدولة د"],[180,136,108,76],200) +
      note("عدد الأعمال المشتركة لكل شريك افتراضي. العمل الواحد قد يظهر لدى أكثر من شريك.")) +
    panel("شبكة التعاون بين المؤسسات", "K10", "العقد تمثل المؤسسات والخطوط تمثل التأليف المشترك", network +
      note("قد يجتمع التعاون المحلي والدولي في العمل نفسه.")) +
    panel("مركزية المؤسسات في الشبكة", "K10", "مثال لجدول الترتيب حسب عدد المؤسسات المرتبطة",
      table(["المؤسسة","عدد المؤسسات المرتبطة"],[["المؤسسة أ",5],["المؤسسة ب",2],["المؤسسة ج",2],["المؤسسة د",2]])) +
    '</div>';
}

const branches = ["القانون الدستوري","القانون الإداري","القانون الجزائي","القانون المدني والتجاري","الأحوال الشخصية","القانون الدولي","أخرى"];
const branchColors = ["#197568","#4181a5","#5b477d","#a96033","#678744","#9e4570","#71828e"];

function law() {
  const sample = [[9,12,10,13,6,4,2],[11,15,9,15,7,5,4],[13,17,14,16,8,7,3],[14,19,15,19,8,8,5],[17,20,18,21,10,9,5]];
  const chart = '<div class="rows">' + sample.map((row,index) => '<div class="bar-row"><span>' + (2020+index) +
    '</span><div class="track">' + row.map((value,i)=>'<span style="width:' + (value/1.1) +
      '%;background:' + branchColors[i] + '"></span>').join("") + '</div><b>' + row.reduce((a,b)=>a+b,0) + '</b></div>').join("") + '</div>';
  return '<div class="grid two">' +
    panel("توزيع الأبحاث القانونية حسب الفروع", "K13", "مثال شكلي لعدد الأعمال في كل سنة قبل اعتماد قائمة الفروع والتصنيف.",
      chart + legend(branches.map((label,i)=>[label,branchColors[i]]))) +
    panel("الموضوعات الدستورية قليلة الأبحاث", "K14", "قاعدة الخطة الرسمية: أقل من 5 أبحاث خلال 10 سنوات.",
      pending("نافذة K14 عشر سنوات مستقلة عن مثال فلتر الفترة. تحتاج حدودها الدقيقة وآلية التصنيف والقائمة المرجعية إلى مراجعة الفريق.") +
      table(["الموضوع الدستوري","عدد الأعمال"],[["موضع اسم الموضوع","—"],["موضع اسم الموضوع","—"]]) +
      note("قلة الأعمال المفهرسة تتأثر بتغطية البيانات والتصنيف.")) +
    '</div>';
}

function researchGaps() {
  return '<div class="grid two">' +
    panel("ترتيب القطاعات حسب الفجوة البحثية", "K12", "موضع رسم الأعمدة الأفقية المرتبة",
      gap + table(["القطاع","قيمة المؤشر"],[["موضع القطاع","—"],["موضع القطاع","—"],["موضع القطاع","—"]])) +
    panel("المكونات المقترحة للمؤشر", "K12", "عناصر للمراجعة مع الفريق",
      '<div class="chips"><span>انخفاض الإنتاج البحثي</span><span>انخفاض معدل النمو</span>' +
      '<span>انخفاض التعاون الدولي</span><span>انخفاض الوصول المفتوح</span></div>' +
      note("تُوضح طريقة التعامل مع البيانات الناقصة واتجاه المؤشر عند اعتماد المنهجية.")) +
    '</div>';
}

function assistant() {
  return '<div class="chat">' +
    panel("المحادثة", "", "مثال على تنسيق السؤال والإجابة بالعربية",
      '<div class="chat-message"><h3>السؤال</h3><p>كيف أستكشف الأبحاث التي تتناول الدستور الأردني؟</p></div>' +
      '<h3>موضع الإجابة الموثقة</h3><p class="note">يظهر هنا نص الإجابة مع إحالات مرقّمة إلى الأعمال الداعمة. عند عدم توفر أدلة كافية، يظهر تنبيه يوضح حدود الإجابة.</p>' +
      '<div class="input"><span>اكتب سؤالك البحثي هنا</span><b>إرسال</b></div>') +
    '<div class="grid">' +
    panel("المصادر المستشهد بها", "", "معاينة بطاقة مصدر",
      '<div class="blank"><h3>عنوان العمل البحثي</h3><p>سنة النشر · جهة النشر</p><p>موضع رابط العمل أو معرّف DOI</p></div>') +
    panel("أسئلة مقترحة", "", "مداخل لاستكشاف البيانات",
      '<div class="rows"><span class="prompt">ما فروع القانون التي تغطيها قاعدة الأبحاث؟</span><span class="prompt">كيف تتوزع الأبحاث حسب لغة النشر؟</span></div>') +
    '</div></div>';
}

const views = [overview, sectorPage, institutions, collaboration, law, researchGaps, assistant];
function render() {
  const selected = location.hash.slice(1) || pages[0][0];
  const index = Math.max(0, pages.findIndex(([slug]) => slug === selected));
  const [slug,title,description] = pages[index];
  const filter = (label,value,arrow=true) => '<div class="filter"><small>' + label + '</small><b>' +
    (arrow ? '<i>⌄</i>' : '') + value + '</b></div>';
  const filters = index === 6 ? "" : '<section class="filters" aria-label="معاينة الفلاتر">' +
    '<span class="filter-label">نطاق العرض</span>' + filter("الفترة المعروضة",ltr(displayRange)) +
    filter("القطاع",index === 4 ? "القانون والحوكمة" : "جميع القطاعات",index !== 4) +
    filter("اللغة","العربية والإنجليزية") + '</section>';
  document.title = title + " | BIT-03";
  document.querySelector("#navigation").innerHTML =
    '<div class="brand"><span class="mark" aria-hidden="true">JRM</span><div><strong>خريطة البحث العلمي في الأردن</strong>' +
    '<small>المجلس الأعلى للعلوم والتكنولوجيا</small></div></div><nav aria-label="صفحات اللوحة">' +
    pages.map(([id,label,,icon]) => '<a href="#' + id + '"' + (slug === id ? ' aria-current="page"' : '') +
      '><span class="nav-ico" aria-hidden="true">' + icon + '</span>' + label + '</a>').join("") +
    '</nav><div class="side-end"><strong dir="ltr">BIT-03 · Epoch 1</strong><br>التصميم المحدث للمراجعة</div>';
  document.querySelector("#page").innerHTML =
    '<header class="top"><span>لوحة مؤشرات البحث العلمي · نطاق المشروع: ' + ltr(projectRange) + '</span><span class="sample">بيانات افتراضية لأغراض التصميم</span></header>' +
    '<div class="hero"><h1>' + title + '</h1><p>' + description + '</p></div>' + filters + views[index]() +
    '<footer class="footer"><span>المصدر المخطط للبيانات: OpenAlex</span><span>التصميم المحدث · v0.2</span></footer>';
}

window.addEventListener("hashchange", render);
render();


