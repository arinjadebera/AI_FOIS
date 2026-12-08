import streamlit as st

from app.components.navbar import render_navbar
from app.components.sidebar import render_sidebar
from app.runtime import initialize_state, load_styles

st.set_page_config(
    page_title="AI_FOIS | Flight Operations Intelligence",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

initialize_state()
load_styles()

render_sidebar()
render_navbar()
st.switch_page("pages/1_Home.py")