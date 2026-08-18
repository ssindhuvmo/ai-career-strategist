"""Persistent sidebar navigation and candidate summary."""

from __future__ import annotations

import streamlit as st

from utils.session import PAGE_KEYS, set_page


def _pending(value) -> str:
    if value in (None, "", [], 0):
        return "Not set"
    if isinstance(value, list):
        return " · ".join(str(item) for item in value) if value else "Not set"
    return str(value)


def render_sidebar() -> None:
    profile = st.session_state.candidate_profile
    metrics = st.session_state.career_metrics
    current_page = st.session_state.page

    with st.sidebar:
        st.markdown(
            """
            <div class="acs-brand">
              <div class="acs-mark">AI</div>
              <div class="acs-brand-text">
                <div class="acs-brand-title">Career Strategist</div>
                <div class="acs-brand-sub">6-month AI transition</div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        for label, key in PAGE_KEYS.items():
            is_active = current_page == key
            if st.button(
                label,
                key=f"nav_{key}",
                use_container_width=True,
                type="primary" if is_active else "secondary",
            ):
                if not is_active:
                    set_page(key)
                    st.rerun()

        readiness = metrics.get("readiness_score", 0)
        st.markdown(
            f"""
            <div class="acs-summary">
              <h4>Candidate Summary</h4>
              <div class="acs-summary-row">
                <span>Current Role</span>
                <strong>{_pending(profile.get("current_role"))}</strong>
              </div>
              <div class="acs-summary-row">
                <span>Target Role</span>
                <strong>{_pending(profile.get("target_role"))}</strong>
              </div>
              <div class="acs-summary-row acs-score">
                <span>Readiness Score</span>
                <strong class="acs-score-value">{readiness}%</strong>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
