import streamlit as st

from app.components.footer import render_footer
from app.components.navbar import render_navbar
from app.components.sidebar import render_sidebar
from app.runtime import get_agent_service, initialize_state, load_styles
from src.exceptions import AppError


st.set_page_config(page_title="Maintenance Advisor | AI_FOIS", page_icon="✈️", layout="wide")
initialize_state(); load_styles(); render_sidebar(); render_navbar()
st.markdown("<div class='hero compact-hero'><div class='eyebrow'>Maintenance workspace / inspection planning</div><h1>Maintenance advisor</h1><p>Turn a field observation into a structured troubleshooting and inspection request.</p></div>", unsafe_allow_html=True)

system = st.text_input("System or component", placeholder="Fuel control unit")
request = st.text_area("Repair or inspection question", placeholder="What should I inspect first and what precautions apply?")
if st.button("Generate maintenance guidance", type="primary"):
    if not system or not request:
        st.warning("Add a system and maintenance question.")
    else:
        try:
            with st.spinner("Preparing maintenance guidance..."):
                answer = get_agent_service().analyze(f"Maintenance failure: {system}. {request}")
            with st.container(border=True):
                if not isinstance(answer, dict):
                    st.markdown("### Recommended Guidance")
                    st.markdown(answer)
                else:
                    st.markdown("### Recommended Guidance")
                    st.markdown("**System**")
                    st.write(answer.get("system", "Not identified"))
                    st.markdown("**Engineering Assessment**")
                    st.write(answer.get("summary", "No assessment available"))

                    st.markdown("**Maintenance Actions**")
                    for item in answer.get("maintenance", []):
                        st.markdown(f"- {item}")

                    st.markdown("**Troubleshooting**")
                    for item in answer.get("troubleshooting", []):
                        st.markdown(f"- {item}")

                    st.markdown("**Likely Root Causes**")
                    for cause in answer.get("root_causes", []):
                        if isinstance(cause, dict):
                            name = cause.get("cause", "Unknown")
                            confidence = cause.get("probability", "Unavailable")
                            st.markdown(f"- **{name}** ({confidence})")
                        else:
                            st.markdown(f"- {cause}")

                    st.markdown("**Flight Impact**")
                    for item in answer.get("flight_impact", []):
                        st.markdown(f"- {item}")

                    st.markdown("**Recommended Procedures**")
                    for item in answer.get("procedures", []):
                        st.markdown(f"- {item}")

                    st.markdown("**Risk Level**")
                    st.info(answer.get("risk", "Unable to determine"))
        except AppError as error:
            st.error(str(error))
render_footer()
