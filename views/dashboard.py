"""High-level career dashboard."""

from __future__ import annotations

import plotly.graph_objects as go
import streamlit as st

from utils.session import display_name, format_list


def _kpi_card(label: str, value: str, accent: str = "accent") -> str:
    return f"""
    <div class="acs-kpi">
      <div class="acs-kpi-label">{label}</div>
      <div class="acs-kpi-value {accent}">{value}</div>
    </div>
    """


def _dark_layout(fig: go.Figure, height: int = 360) -> go.Figure:
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#94A3B8", family="Inter, sans-serif"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
        margin=dict(l=20, r=20, t=40, b=20),
        height=height,
    )
    return fig


def render_dashboard() -> None:
    profile = st.session_state.candidate_profile
    metrics = st.session_state.career_metrics
    skills = st.session_state.skill_analysis
    roadmap = st.session_state.roadmap

    name = display_name()
    heading = f"Welcome Back, {name}" if name else "Welcome Back"
    target = profile.get("target_role") or "your target AI role"

    st.markdown(
        f"""
        <div class="acs-welcome">
          <h1>{heading}</h1>
          <p>Target Role: <strong style="color:#00B5FF">{target}</strong></p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            _kpi_card("Readiness Score", f"{metrics['readiness_score']}%", "accent"),
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            _kpi_card("Skill Coverage", f"{metrics['skill_coverage']}%", "success"),
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            _kpi_card("Roadmap Progress", f"{metrics['roadmap_progress']}%", "accent"),
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            _kpi_card(
                "Estimated Transition",
                f"{metrics['transition_months']} Months",
                "warn",
            ),
            unsafe_allow_html=True,
        )

    st.write("")
    snapshot_left, milestone = st.columns([1.15, 0.85], gap="large")

    current_role = profile.get("current_role") or "Not set"
    experience = profile.get("experience")
    experience_label = f"{experience} years" if experience else "Not set"
    weekly = profile.get("weekly_hours")
    weekly_label = f"{weekly} hours / week" if weekly else "Not set"
    strength = skills.get("top_strength", "Enterprise Architecture")
    gap = skills.get("top_skill_gap", "RAG Systems")

    with snapshot_left:
        st.markdown(
            f"""
            <div class="acs-panel">
              <h3>Career Snapshot</h3>
              <div class="acs-meta-grid">
                <div>
                  <div class="acs-meta-label">Current Role</div>
                  <div class="acs-meta-value">{current_role}</div>
                </div>
                <div>
                  <div class="acs-meta-label">Target Role</div>
                  <div class="acs-meta-value">{target}</div>
                </div>
                <div>
                  <div class="acs-meta-label">Experience</div>
                  <div class="acs-meta-value">{experience_label}</div>
                </div>
                <div>
                  <div class="acs-meta-label">Weekly Hours</div>
                  <div class="acs-meta-value">{weekly_label}</div>
                </div>
                <div>
                  <div class="acs-meta-label">Top Strength</div>
                  <div class="acs-meta-value">{strength}</div>
                </div>
                <div>
                  <div class="acs-meta-label">Top Skill Gap</div>
                  <div class="acs-meta-value">{gap}</div>
                </div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    next_item = roadmap.get("next_milestone", {})
    with milestone:
        st.markdown(
            f"""
            <div class="acs-panel">
              <h3>Next Milestone</h3>
              <div class="acs-meta-label">Focus</div>
              <div class="acs-meta-value" style="font-size:1.15rem;margin-bottom:0.9rem">
                {next_item.get("title", "Build Production RAG System")}
              </div>
              <div class="acs-meta-grid">
                <div>
                  <div class="acs-meta-label">Estimated Effort</div>
                  <div class="acs-meta-value">{next_item.get("estimated_effort_hours", 12)} Hours</div>
                </div>
                <div>
                  <div class="acs-meta-label">Priority</div>
                  <div class="acs-meta-value">
                    <span class="acs-badge high">{next_item.get("priority", "High")}</span>
                  </div>
                </div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    radar_col, trend_col = st.columns(2, gap="large")
    radar = skills.get("radar", {})
    categories = radar.get("categories", [])
    current_scores = radar.get("current", [])
    target_scores = radar.get("target", [])

    with radar_col:
        st.markdown('<div class="acs-section-title">Capability Radar</div>', unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(
            go.Scatterpolar(
                r=current_scores + current_scores[:1],
                theta=categories + categories[:1],
                fill="toself",
                name="Current",
                line=dict(color="#00B5FF"),
                fillcolor="rgba(0, 181, 255, 0.25)",
            )
        )
        fig.add_trace(
            go.Scatterpolar(
                r=target_scores + target_scores[:1],
                theta=categories + categories[:1],
                fill="toself",
                name="Target",
                line=dict(color="#F59E0B"),
                fillcolor="rgba(245, 158, 11, 0.12)",
            )
        )
        fig.update_polars(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                gridcolor="rgba(148,163,184,0.2)",
                showline=False,
            ),
            angularaxis=dict(gridcolor="rgba(148,163,184,0.2)"),
        )
        st.plotly_chart(
            _dark_layout(fig),
            use_container_width=True,
            config={"displayModeBar": False},
        )

    trend = skills.get("progress_trend", {})
    with trend_col:
        st.markdown('<div class="acs-section-title">Progress Trend</div>', unsafe_allow_html=True)
        line = go.Figure()
        line.add_trace(
            go.Scatter(
                x=trend.get("months", []),
                y=trend.get("values", []),
                mode="lines+markers",
                name="Projected readiness",
                line=dict(color="#00B5FF", width=3),
                marker=dict(size=8, color="#00B5FF"),
                fill="tozeroy",
                fillcolor="rgba(0, 181, 255, 0.12)",
            )
        )
        line.update_xaxes(gridcolor="rgba(148,163,184,0.12)", zeroline=False)
        line.update_yaxes(
            gridcolor="rgba(148,163,184,0.12)",
            zeroline=False,
            range=[0, 100],
            title="Readiness %",
        )
        st.plotly_chart(
            _dark_layout(line),
            use_container_width=True,
            config={"displayModeBar": False},
        )

    if format_list(profile.get("domain_expertise")):
        st.caption(
            f"Strategy calibrated for {format_list(profile.get('domain_expertise'))} "
            f"with {format_list(profile.get('learning_preferences')) or 'mixed'} learning modes."
        )
