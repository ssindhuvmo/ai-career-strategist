"""AI Career Strategist — Streamlit UI MVP."""

from __future__ import annotations

import streamlit as st

from components.sidebar import render_sidebar
from utils.session import init_session_state
from utils.styles import inject_css
from views.assessment import render_assessment
from views.dashboard import render_dashboard
from views.home import render_home
from views.roadmap import render_roadmap
from views.skill_analysis import render_skill_analysis

st.set_page_config(
    page_title="AI Career Strategist",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()
init_session_state()
render_sidebar()

page = st.session_state.page
if page == "home":
    render_home()
elif page == "assessment":
    render_assessment()
elif page == "dashboard":
    render_dashboard()
elif page == "skill_analysis":
    render_skill_analysis()
elif page == "roadmap":
    render_roadmap()
else:
    render_home()
