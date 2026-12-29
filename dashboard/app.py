"""Jordan Research Map — BIT-05, Streamlit dashboard shell and K1/K2."""
from __future__ import annotations

import os
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

from data_client import (DataClient, DataError, PROJECT_MIN_YEAR,
                         PROJECT_MAX_YEAR, SECTOR_LABELS)

st.set_page_config(page_title="خريطة البحث العلمي في الأردن", page_icon="📊",
                   layout="wide", initial_sidebar_state="expanded")
st.markdown(Path(__file__).with_name("style.css").read_text(encoding="utf-8"),
            unsafe_allow_html=True)

PAGES = {
    "النظرة العامة": "لمحة موحّدة عن الإنتاج البحثي وتوزيعه والتعاون والفجوات.",
    "القطاعات": "مقارنة القطاعات حسب حجم النشر ولغته وإتاحة الأبحاث.",
    "المؤسسات البحثية": "استعراض الإنتاج البحثي للمؤسسات الأردنية وأثر الاستشهادات.",
    "التعاون البحثي": "التعاون المحلي والشركاء الدوليون وشبكة المؤسسات.",
    "القانون والدستور الأردني": "أبحاث القانون والحوكمة وفروع القانون والموضوعات الدستورية.",
    "الفجوات البحثية": "مقارنة القطاعات وفق منهجية مؤشر الفجوة البحثية.",
    "المساعد البحثي": "طرح الأسئلة بالعربية والرجوع إلى الأبحاث الداعمة للإجابة.",
}
TEAL = "#18796e"
INK = "#17323e"
MUTED = "#526b73"
GRID = "#e3ecea"

with st.sidebar:
    st.markdown('<div class="brand-title">خريطة البحث العلمي<br>في الأردن</div>'
                '<div class="brand-subtitle">المجلس الأعلى للعلوم والتكنولوجيا</div>',
                unsafe_allow_html=True)
    st.divider()
    page = st.radio("الصفحات", list(PAGES), label_visibility="collapsed", key="page")
    st.divider()
    default = os.getenv("DATA_SOURCE", "fixtures")
    if default not in ("fixtures", "api"):
        st.warning("قيمة DATA_SOURCE غير صالحة. اختر المصدر.")
        default = "fixtures"
    source = st.radio("مصدر البيانات", ["fixtures", "api"],
                      index=["fixtures", "api"].index(default),
                      format_func=lambda x: "ملفات الاختبار (Fixtures)" if x == "fixtures" else "واجهة API",
                      key="data_source")
    st.caption("BIT-05 · Epoch 1")

client = DataClient(source=source)
st.markdown(f'<div class="scope">لوحة مؤشرات البحث العلمي · نطاق المشروع: '
            f'<bdi dir="ltr">{PROJECT_MIN_YEAR}–{PROJECT_MAX_YEAR}</bdi> &nbsp;'
            + ('<span class="source-note">بيانات افتراضية للاختبار — AI-02</span>'
               if source == "fixtures" else '<span class="api-note">مصدر البيانات: API</span>')
            + '</div>', unsafe_allow_html=True)
st.title(page)
st.caption(PAGES[page])

period_error = None
if page != "المساعد البحثي":
    with st.container(border=True):
        st.markdown("**نطاق العرض**")
        cols = st.columns([1, 1, 1.3, 1.3])
        if source == "fixtures":
            try:
                start, end = client.fixture_period()
            except DataError as exc:
                period_error = exc
                start, end = PROJECT_MIN_YEAR, PROJECT_MAX_YEAR
            cols[0].selectbox("من سنة", [start], disabled=True, key="fixture_start")
            cols[1].selectbox("إلى سنة", [end], disabled=True, key="fixture_end")
        else:
            years = list(range(PROJECT_MIN_YEAR, PROJECT_MAX_YEAR + 1))
            start = cols[0].selectbox("من سنة", years, index=0, key="api_start")
            end = cols[1].selectbox("إلى سنة", years, index=len(years)-1, key="api_end")
        cols[2].selectbox("القطاع", ["جميع القطاعات"], disabled=True)
        cols[3].selectbox("اللغة", ["العربية والإنجليزية"], disabled=True)
        if source == "fixtures":
            st.caption("ملفات AI-02 مجمّعة للفترة المعروضة فقط؛ لا يمكن تصفيتها لفترات أصغر. "
                       "فلتر القطاع واللغة ينتظر توسعة عقد API.")
        else:
            st.caption("حدود السنوات شاملة. فلتر القطاع واللغة ينتظر توسعة عقد API.")
else:
    start, end = PROJECT_MIN_YEAR, PROJECT_MAX_YEAR

k1 = k2 = None
if page in ("النظرة العامة", "القطاعات"):
    try:
        if period_error:
            raise period_error
        k1, k2 = client.publications(start, end)
    except DataError as exc:
        st.error("تعذّر عرض المؤشرين K1 وK2 من المصدر المختار. لم تُستبدل البيانات بأرقام تجريبية أو صفر.")
        st.caption(str(exc))


def heading(code, title):
    st.markdown(f'<span class="kpi-code">{code}</span>', unsafe_allow_html=True)
    st.subheader(title)


def pending(code, title, note):
    with st.container(border=True):
        heading(code, title)
        st.markdown(f'<div class="status-note"><strong>غير منفّذ ضمن BIT-05</strong><br>{note}</div>',
                    unsafe_allow_html=True)


def base_fig(fig, height):
    fig.update_layout(height=height, margin=dict(l=15, r=15, t=10, b=35),
                      paper_bgcolor="white", plot_bgcolor="white",
                      font=dict(family="Tahoma, Arial, Noto Sans Arabic, sans-serif", color=INK, size=13),
                      showlegend=False, hoverlabel=dict(bgcolor="white", font_color=INK))
    return fig


def count_axis_step(max_count: int) -> int:
    """Whole-number ticks with a readable number of grid lines at any data volume."""
    return max(1, (max_count + 4) // 5)


def unavailable(payload):
    if payload is None:
        st.info("لا توجد استجابة صالحة من المصدر.")
        return True
    if not payload["items"]:
        st.info("لم ترجع بيانات مطابقة للفترة المختارة.")
        return True
    return False


def k1_chart(payload):
    with st.container(border=True):
        heading("K1", "الإنتاج البحثي السنوي")
        if unavailable(payload):
            return
        st.markdown(f'<div class="total-note">إجمالي الأعمال الفريدة: {payload["total_works"]:,}</div>',
                    unsafe_allow_html=True)
        rows = sorted(payload["items"], key=lambda i: i["publication_year"])
        # A gap is a missing observation, not a zero or an interpolated value.
        year_counts = {i["publication_year"]: i["work_count"] for i in rows}
        years = list(range(min(year_counts), max(year_counts) + 1))
        fig = go.Figure(go.Scatter(x=years, y=[year_counts.get(y) for y in years],
                        mode="lines+markers", connectgaps=False,
                        marker=dict(size=9, color=TEAL), line=dict(color=TEAL, width=3),
                        hovertemplate="%{x}: %{y:,}<extra></extra>"))
        base_fig(fig, 265)
        fig.update_xaxes(tickmode="linear", dtick=1, tickformat="d", showgrid=False)
        fig.update_yaxes(rangemode="tozero", gridcolor=GRID, tickformat=",d",
                         tickmode="linear", tick0=0, dtick=count_axis_step(max(year_counts.values())))
        st.plotly_chart(fig, width="stretch", config={"displayModeBar":False})
        st.caption("السنة التي لا تظهر في الاستجابة لا تُمثّل صفراً.")


def k2_chart(payload):
    with st.container(border=True):
        heading("K2", "توزيع الأبحاث حسب القطاع")
        if unavailable(payload):
            return
        st.markdown(f'<div class="total-note">إجمالي الأعمال في الفترة: {payload["total_works"]:,}</div>',
                    unsafe_allow_html=True)
        rows = sorted(payload["items"], key=lambda i: (-i["work_count"], i["sector"]))
        labels = [SECTOR_LABELS[i["sector"]] for i in rows]
        colors = ["#8398a1" if i["sector"] == "UNCLASSIFIED" else "#b48b3c" if i["sector"] == "OTHER" else TEAL for i in rows]
        fig = go.Figure(go.Bar(x=[i["work_count"] for i in rows], y=labels,
                               orientation="h", marker_color=colors,
                               text=[f'{i["work_count"]:,} · {i["percentage"]:.2f}%' for i in rows],
                               textposition="auto", customdata=[i["sector"] for i in rows],
                               hovertemplate="%{customdata}: %{x:,}<extra></extra>"))
        base_fig(fig, max(265, 38 * len(rows) + 65))
        fig.update_layout(margin=dict(l=15,r=15,t=12,b=35))
        fig.update_yaxes(autorange="reversed", side="right", automargin=True)
        fig.update_xaxes(rangemode="tozero", gridcolor=GRID, tickformat=",d",
                         tickmode="linear", tick0=0, dtick=count_axis_step(max(i["work_count"] for i in rows)))
        st.plotly_chart(fig, width="stretch", config={"displayModeBar":False})
        st.caption("أخرى: تصنيف مقصود خارج القطاعات. غير مصنفة: لا تصنيف نهائي بعد. "
                   "كلاهما ضمن الإجمالي عند وروده، ولا نفترض صفراً للفئات غير المعادة.")


if page == "النظرة العامة":
    a,b = st.columns(2)
    with a:
        k1_chart(k1)
    with b:
        k2_chart(k2)
    a,b,c = st.columns(3)
    with a:
        pending("K3","معدل النمو السنوي المركب","بانتظار قواعد الحساب وبيانات النمو.")
    with b:
        pending("K8 / K9","التعاون البحثي","بانتظار مؤشرات التعاون المحلي والدولي.")
    with c:
        pending("K12","مؤشر الفجوة البحثية","بانتظار المنهجية والأوزان المعتمدة.")
    st.subheader("عن البيانات")
    a,b = st.columns(2)
    with a:
        pending("K15","دقة التصنيف","بانتظار نتائج التقييم البشري.")
    with b:
        pending("K16","جودة البيانات","بانتظار مؤشرات اكتمال الحقول.")
elif page == "القطاعات":
    k2_chart(k2)
    a,b = st.columns(2)
    with a:
        pending("K4","لغة النشر العلمي","بانتظار بيانات توزيع اللغات حسب القطاع.")
        pending("K3","النمو حسب القطاع","بانتظار قواعد النمو والبيانات السنوية.")
    with b:
        pending("K7","الوصول المفتوح","بانتظار بيانات حالة الوصول.")
        pending("K11","المجلات الأردنية والدولية","بانتظار توفر بلد مصدر النشر وقاعدة التصنيف.")
elif page == "المؤسسات البحثية":
    a,b = st.columns(2)
    with a:
        pending("K5","المؤسسات الأكثر إنتاجاً للأبحاث","بانتظار تجميع الأعمال الفريدة بحسب المؤسسة.")
    with b:
        pending("K6","أثر الاستشهادات المرجعية","بانتظار قاعدة تطبيع الأثر وبيانات الاستشهادات.")
elif page == "التعاون البحثي":
    a,b = st.columns(2)
    with a:
        pending("K8","اتجاه التعاون المحلي","بانتظار بيانات الأعمال المشتركة بين المؤسسات الأردنية.")
        pending("K10","شبكة التعاون بين المؤسسات","بانتظار علاقات التأليف المشترك.")
    with b:
        pending("K9","الشركاء الدوليون","بانتظار بيانات التعاون مع المؤسسات خارج الأردن.")
        pending("K10","مركزية المؤسسات","بانتظار بيانات الشبكة ومقياس المركزية.")
elif page == "القانون والدستور الأردني":
    a,b = st.columns(2)
    with a:
        pending("K13","توزيع الأبحاث القانونية حسب الفروع","بانتظار قائمة الفروع ونتائج تصنيف الأعمال.")
    with b:
        pending("K14","الموضوعات الدستورية قليلة الأبحاث","بانتظار قائمة الموضوعات وطريقة تطبيق نافذة السنوات.")
elif page == "الفجوات البحثية":
    a,b = st.columns(2)
    with a:
        pending("K12","ترتيب القطاعات حسب الفجوة البحثية","بانتظار الأوزان والتطبيع ومعالجة القيم الناقصة.")
    with b:
        with st.container(border=True):
            heading("K12","المكونات المقترحة للمؤشر")
            st.markdown("انخفاض الإنتاج البحثي · انخفاض معدل النمو · انخفاض التعاون الدولي · انخفاض الوصول المفتوح")
            st.caption("المكونات مقترحة؛ لا تُحسب نتائج قبل تثبيت المنهجية.")
else:
    a,b = st.columns([2,1])
    with a:
        with st.container(border=True):
            st.subheader("المحادثة")
            st.text_area("السؤال البحثي", placeholder="اكتب سؤالك البحثي هنا", disabled=True)
            st.button("إرسال", disabled=True)
            st.info("المساعد البحثي غير متصل بعد. سيتم تفعيله مع خدمة الإجابات الموثقة.")
    with b:
        with st.container(border=True):
            st.subheader("المصادر المستشهد بها")
            st.caption("ستظهر هنا الأعمال الداعمة للإجابة مع عنوان العمل وسنة النشر والرابط.")

st.markdown('<div class="footer">Jordan Research Map · BIT-05 · مصدر الاختبار: AI-02 · نطاق النشر <bdi dir="ltr">2016–2026</bdi></div>',
            unsafe_allow_html=True)
