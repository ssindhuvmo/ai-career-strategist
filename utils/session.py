"""Central Streamlit session-state bootstrap and helpers."""

from __future__ import annotations

import copy

import streamlit as st

from utils.data import load_candidate_profile, load_roadmap, load_skill_analysis

EMPTY_PROFILE = {
    "name": "",
    "current_role": "",
    "experience": 0,
    "domain_expertise": [],
    "target_role": "",
    "weekly_hours": 0,
    "learning_preferences": [],
    "constraints": [],
    "resume_filename": "",
}

DEFAULT_METRICS = {
    "readiness_score": 63,
    "skill_coverage": 58,
    "roadmap_progress": 22,
    "transition_months": 5.5,
}

PAGE_KEYS = {
    "Home": "home",
    "Assessment": "assessment",
    "Dashboard": "dashboard",
    "Skill Analysis": "skill_analysis",
    "Roadmap": "roadmap",
}


def _task_status_from_roadmap(roadmap: dict) -> dict[str, bool]:
    status: dict[str, bool] = {}
    for month in roadmap.get("months", []):
        for task in month.get("tasks", []):
            status[task["id"]] = bool(task.get("done", False))
    return status


def _sync_task_widgets(task_status: dict[str, bool]) -> None:
    for task_id, done in task_status.items():
        st.session_state[f"task_{task_id}"] = done


def _clear_keys_with_prefix(prefix: str) -> None:
    for key in list(st.session_state.keys()):
        if str(key).startswith(prefix):
            del st.session_state[key]


def init_session_state() -> None:
    """Create the central session object on first load."""
    if st.session_state.get("_initialized"):
        return

    roadmap = load_roadmap()
    st.session_state.candidate_profile = copy.deepcopy(EMPTY_PROFILE)
    st.session_state.career_metrics = copy.deepcopy(DEFAULT_METRICS)
    st.session_state.skill_analysis = load_skill_analysis()
    st.session_state.roadmap = roadmap
    st.session_state.task_status = _task_status_from_roadmap(roadmap)
    _sync_task_widgets(st.session_state.task_status)
    st.session_state.page = "home"
    st.session_state.assessment_step = 0
    st.session_state.assessment_complete = False
    st.session_state.sample_loaded = False
    st.session_state._initialized = True
    refresh_roadmap_progress()


def load_sample_into_session() -> None:
    """Populate session state with realistic mock data for the sample journey."""
    profile = load_candidate_profile()
    roadmap = load_roadmap()
    st.session_state.candidate_profile = profile
    st.session_state.career_metrics = copy.deepcopy(DEFAULT_METRICS)
    st.session_state.skill_analysis = load_skill_analysis()
    st.session_state.roadmap = roadmap
    st.session_state.task_status = _task_status_from_roadmap(roadmap)
    _sync_task_widgets(st.session_state.task_status)
    st.session_state.assessment_step = 8
    st.session_state.assessment_complete = True
    st.session_state.sample_loaded = True
    refresh_roadmap_progress()


def reset_assessment() -> None:
    """Clear assessment answers and restart the conversational flow."""
    st.session_state.candidate_profile = copy.deepcopy(EMPTY_PROFILE)
    st.session_state.assessment_step = 0
    st.session_state.assessment_complete = False
    st.session_state.sample_loaded = False
    _clear_keys_with_prefix("input_")


def set_page(page_key: str) -> None:
    st.session_state.page = page_key


def update_profile(**fields) -> None:
    profile = dict(st.session_state.candidate_profile)
    profile.update(fields)
    st.session_state.candidate_profile = profile


def refresh_roadmap_progress() -> None:
    status = st.session_state.get("task_status", {})
    total = len(status)
    done = sum(1 for value in status.values() if value)
    percent = int(round((done / total) * 100)) if total else 0
    metrics = dict(st.session_state.career_metrics)
    metrics["roadmap_progress"] = percent
    st.session_state.career_metrics = metrics


def month_status(month: dict) -> str:
    """Derive month status from live checkbox state."""
    task_status = st.session_state.get("task_status", {})
    flags = [task_status.get(task["id"], False) for task in month.get("tasks", [])]
    if flags and all(flags):
        return "Completed"
    if any(flags):
        return "In Progress"
    return "Pending"


def display_name() -> str:
    return (st.session_state.candidate_profile.get("name") or "").strip()


def format_list(values: list | None) -> str:
    if not values:
        return ""
    return " · ".join(str(item) for item in values)
