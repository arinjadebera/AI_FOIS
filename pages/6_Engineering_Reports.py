import streamlit as st
import re
from html import escape

from app.components.footer import render_footer
from app.components.navbar import render_navbar
from app.components.sidebar import render_sidebar
from app.runtime import (
    get_export_service,
    get_query_service,
    initialize_state,
    load_styles,
)

st.set_page_config(
    page_title="Engineering Reports | AI_FOIS",
    page_icon="✈️",
    layout="wide",
)

initialize_state()
load_styles()
render_sidebar()
render_navbar()

st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">Decision archive / traceable outputs</div>
        <h1>Engineering Reports</h1>
        <p>
            Review engineering conclusions, recommendations,
            exported reports, and operational risk assessments.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

reports = get_query_service().report_service.recent()
export_service = get_export_service()

if not reports:
    st.info("No engineering reports have been generated yet.")
    render_footer()
    st.stop()

search = st.text_input(
    "Search reports",
    placeholder="Search by question, summary, recommendation or risk..."
)

visible_reports = []
for report in reports:
    searchable = " ".join([
        str(report.get("question", "")),
        str(report.get("summary", "")),
        str(report.get("recommendation", "")),
        str(report.get("risk", "")),
    ]).lower()
    if not search or search.lower() in searchable:
        visible_reports.append(report)

st.caption(f"{len(visible_reports)} of {len(reports)} reports shown")

for report in visible_reports:
    question = str(report.get("question") or "Engineering query")
    invalid_titles = {"engineering query", "engineering report", "n/a", "unknown"}
    if question.strip().lower() in invalid_titles:
        title = f"Engineering Report #{report['report_id']}"
    else:
        title = question[:72] + ("..." if len(question) > 72 else "")
    summary = str(report.get("summary") or "No summary available.")
    clean_preview = re.sub(r"(?m)^[-=]{3,}\s*$", "", summary)
    clean_preview = re.sub(r"(?im)^#*\s*AI_FOIS.*REPORT\s*$", "", clean_preview)
    clean_preview = re.sub(r"\s+", " ", clean_preview).strip()
    preview = clean_preview[:260] + ("..." if len(clean_preview) > 260 else "")
    risk = str(report.get("risk") or "").strip()
    if not risk:
        severity_match = re.search(
            r"(?im)^\s*Severity\s*[:\-]\s*(.+?)\s*$",
            summary,
        )
        risk = severity_match.group(1).strip() if severity_match else "Not specified"
    recommendation = str(report.get("recommendation") or "")

    st.markdown(
        f"""
        <article class="report-card">
          <div class="report-card-top">
            <span class="report-kind">Engineering analysis</span>
            <span class="report-date">{escape(str(report.get("created_at", "Date unavailable")))}</span>
          </div>
          <h2>{escape(title)}</h2>
          <p class="report-preview">{escape(preview)}</p>
          <div class="report-meta">
            <span><small>RISK</small><strong>{escape(risk)}</strong></span>
            <span><small>SUMMARY</small><strong>{len(summary.split())} words</strong></span>
          </div>
        </article>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Open report", expanded=False):
        clean_summary = re.sub(r"(?m)^[-=]{3,}\s*$", "", summary)
        clean_summary = re.sub(r"(?im)^#*\s*AI_FOIS.*REPORT\s*$", "", clean_summary)
        clean_summary = re.sub(r"(?m)^#{1,6}\s*", "#### ", clean_summary)
        st.markdown(clean_summary)
        if report.get("recommendation"):
            st.markdown("### Recommendation")
            st.write(report["recommendation"])
        if report.get("risk"):
            st.markdown("### Risk Assessment")
            st.write(report["risk"])
        if report.get("references"):
            st.markdown("### References")
            st.write(report["references"])

        c1, c2, c3 = st.columns(3, gap="small")
        with c1:
            st.download_button(
                "Markdown",
                data=export_service.export(report, "markdown"),
                file_name=f"engineering_report_{report['report_id']}.md",
                mime="text/markdown",
                key=f"md_{report['report_id']}",
                use_container_width=True,
            )
        with c2:
            st.download_button(
                "JSON",
                data=export_service.export(report, "json"),
                file_name=f"engineering_report_{report['report_id']}.json",
                mime="application/json",
                key=f"json_{report['report_id']}",
                use_container_width=True,
            )
        with c3:
            st.download_button(
                "PDF",
                data=export_service.export(report, "pdf"),
                file_name=f"engineering_report_{report['report_id']}.pdf",
                mime="application/pdf",
                key=f"pdf_{report['report_id']}",
                use_container_width=True,
            )

render_footer()