"""Personalized 6-month execution roadmap."""

from __future__ import annotations

import streamlit as st

from utils.session import month_status, refresh_roadmap_progress

BADGE_CLASS = {
    "Completed": "done",
    "In Progress": "progress",
    "Pending": "pending",
}


def render_roadmap() -> None:
    roadmap = st.session_state.roadmap
    metrics = st.session_state.career_metrics
    progress = metrics.get("roadmap_progress", 0)

    st.markdown("### 6-Month Career Roadmap")
    st.caption("Your execution plan. Check off tasks to track completion.")

    st.markdown(
        f"""
        <div class="acs-progress-label">
          <span>Roadmap completion</span>
          <span>{progress}%</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(progress / 100)

    export_l, export_r, _ = st.columns([1.1, 1.1, 1.8])
    with export_l:
        if st.button("Download PDF Roadmap", use_container_width=True):
            st.info("PDF export will be available in a later release. Your roadmap is saved in session for now.")
    with export_r:
        if st.button("Export Progress Report", use_container_width=True):
            st.info("Progress report export is a placeholder in this MVP. Completion is tracked live in session state.")

    for month in roadmap.get("months", []):
        status = month_status(month)
        badge = BADGE_CLASS.get(status, "pending")
        header = f"Month {month['id']}  ·  {month['title']}"
        with st.expander(header, expanded=(status == "In Progress")):
            st.markdown(
                f"""
                <div class="acs-month-head">
                  <div>
                    <span class="acs-badge {badge}">{status}</span>
                  </div>
                </div>
                <div class="acs-month-meta">
                  <div class="acs-chip">
                    <div class="label">Estimated Hours</div>
                    <div class="value">{month.get("estimated_hours", 0)}</div>
                  </div>
                  <div class="acs-chip">
                    <div class="label">Difficulty</div>
                    <div class="value">{month.get("difficulty", "—")}</div>
                  </div>
                  <div class="acs-chip">
                    <div class="label">Resources</div>
                    <div class="value">{month.get("resources", 0)}</div>
                  </div>
                </div>
                <p class="acs-outcome"><strong style="color:#FFFFFF">Learning Outcome.</strong> {month.get("learning_outcome", "")}</p>
                """,
                unsafe_allow_html=True,
            )

            resources = month.get("resource_list") or []
            if resources:
                st.markdown("**Resources**")
                for resource in resources:
                    st.markdown(f"- {resource}")

            st.markdown("**Tasks**")
            for task in month.get("tasks", []):
                task_id = task["id"]
                widget_key = f"task_{task_id}"
                if widget_key not in st.session_state:
                    st.session_state[widget_key] = bool(
                        st.session_state.task_status.get(task_id, False)
                    )
                checked = st.checkbox(task["title"], key=widget_key)
                if checked != st.session_state.task_status.get(task_id, False):
                    status = dict(st.session_state.task_status)
                    status[task_id] = checked
                    st.session_state.task_status = status
                    refresh_roadmap_progress()
                    st.rerun()
