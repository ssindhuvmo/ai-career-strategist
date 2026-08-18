"""Skill gap analysis screen."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


def _skill_bars(items: list[dict], warn: bool = False) -> str:
    bar_class = "acs-bar warn" if warn else "acs-bar"
    rows = []
    for item in items:
        name = item["name"]
        level = int(item["level"])
        rows.append(
            f"""
            <div class="acs-skill-row">
              <div class="acs-skill-name">{name}</div>
              <div class="{bar_class}"><span style="width:{level}%"></span></div>
              <div class="acs-skill-val">{level}%</div>
            </div>
            """
        )
    return "".join(rows)


def render_skill_analysis() -> None:
    data = st.session_state.skill_analysis
    st.markdown("### Skill Gap Analysis")
    st.caption("Current enterprise strengths versus the capabilities required for your target AI role.")

    current_col, missing_col = st.columns(2, gap="large")
    with current_col:
        st.markdown(
            f"""
            <div class="acs-panel">
              <h3>Current Skills</h3>
              {_skill_bars(data.get("current_skills", []))}
            </div>
            """,
            unsafe_allow_html=True,
        )
    with missing_col:
        st.markdown(
            f"""
            <div class="acs-panel">
              <h3>Missing Skills</h3>
              {_skill_bars(data.get("missing_skills", []), warn=True)}
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="acs-section-title">Current vs Required Level</div>', unsafe_allow_html=True)
    comparison = pd.DataFrame(data.get("comparison", []))
    if not comparison.empty:
        comparison = comparison.sort_values("current", ascending=True)
        fig = go.Figure()
        fig.add_trace(
            go.Bar(
                y=comparison["skill"],
                x=comparison["current"],
                name="Current Skill Level",
                orientation="h",
                marker_color="#00B5FF",
            )
        )
        fig.add_trace(
            go.Bar(
                y=comparison["skill"],
                x=comparison["required"],
                name="Required Skill Level",
                orientation="h",
                marker_color="#F59E0B",
            )
        )
        fig.update_layout(
            barmode="group",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#94A3B8", family="Inter, sans-serif"),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
            margin=dict(l=20, r=20, t=30, b=20),
            height=520,
            xaxis=dict(
                range=[0, 100],
                gridcolor="rgba(148,163,184,0.12)",
                zeroline=False,
                title="Skill level",
            ),
            yaxis=dict(gridcolor="rgba(0,0,0,0)"),
            bargap=0.25,
        )
        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False},
        )

    st.markdown(
        f"""
        <div class="acs-panel">
          <h3>Gap Summary</h3>
          <p class="acs-outcome">{data.get("gap_summary", "")}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="acs-section-title">Recommended Focus Areas</div>', unsafe_allow_html=True)
    focus_cols = st.columns(3)
    for column, area in zip(focus_cols, data.get("focus_areas", [])):
        badge = "high" if area.get("priority") == "High" else "medium"
        with column:
            st.markdown(
                f"""
                <div class="acs-card acs-focus">
                  <span class="acs-badge {badge}">{area.get("priority", "Focus")}</span>
                  <h3 style="margin-top:0.7rem">{area.get("title")}</h3>
                  <p>{area.get("description")}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
