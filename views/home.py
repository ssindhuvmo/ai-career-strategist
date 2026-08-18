"""Landing page introducing AI Career Strategist."""

from __future__ import annotations

import streamlit as st

from utils.session import load_sample_into_session, reset_assessment, set_page

VALUE_CARDS = [
    {
        "icon": "◎",
        "title": "Personalized Career Strategy",
        "description": "A role-specific plan grounded in your experience, domain, and constraints.",
    },
    {
        "icon": "▦",
        "title": "Skill Gap Analysis",
        "description": "See current strengths against the capabilities your target AI role requires.",
    },
    {
        "icon": "⤷",
        "title": "Learning Roadmaps",
        "description": "A realistic 6-month sequence of projects, courses, and milestones.",
    },
    {
        "icon": "↗",
        "title": "Progress Tracking",
        "description": "Measure readiness, coverage, and weekly execution as you move.",
    },
]


def _card(icon: str, title: str, description: str) -> str:
    return f"""
    <div class="acs-card">
      <div class="acs-icon">{icon}</div>
      <h3>{title}</h3>
      <p>{description}</p>
    </div>
    """


def render_home() -> None:
    st.markdown(
        """
        <div class="acs-hero">
          <div class="acs-kicker">AI Career Operating System</div>
          <h1>AI Career Strategist</h1>
          <p>From "I want to move into AI" to a realistic 6-month roadmap.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, col_primary, col_secondary, _ = st.columns([1.2, 1.4, 1.4, 1.2])
    with col_primary:
        if st.button("Start Assessment", type="primary", use_container_width=True):
            reset_assessment()
            set_page("assessment")
            st.rerun()
    with col_secondary:
        if st.button("View Sample Roadmap", type="secondary", use_container_width=True):
            load_sample_into_session()
            set_page("roadmap")
            st.rerun()

    st.write("")
    cards = st.columns(4)
    for column, card in zip(cards, VALUE_CARDS):
        with column:
            st.markdown(_card(**card), unsafe_allow_html=True)

    st.markdown('<div class="acs-cta"></div>', unsafe_allow_html=True)
    _, cta, _ = st.columns([1.4, 1.6, 1.4])
    with cta:
        if st.button(
            "Start My AI Transition",
            type="primary",
            use_container_width=True,
            key="cta_start_transition",
        ):
            reset_assessment()
            set_page("assessment")
            st.rerun()
