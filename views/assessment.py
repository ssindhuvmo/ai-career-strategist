"""Conversational onboarding assessment."""

from __future__ import annotations

import streamlit as st

from utils.session import format_list, reset_assessment, set_page, update_profile

DOMAIN_OPTIONS = [
    "Banking",
    "Insurance",
    "Healthcare",
    "Manufacturing",
    "Retail",
    "Technology",
]
TARGET_ROLES = [
    "AI Engineer",
    "GenAI Engineer",
    "AI Architect",
    "AI Consultant",
    "AI Product Manager",
    "AI Research Engineer",
]
LEARNING_OPTIONS = ["Videos", "Courses", "Books", "Projects", "Research Papers"]
CONSTRAINT_OPTIONS = [
    "Full Time Job",
    "Family Commitments",
    "Budget Constraints",
    "Limited Coding Experience",
    "Time Constraints",
]

QUESTIONS = [
    {
        "key": "current_role",
        "title": "Current Role",
        "prompt": "Let's start with the basics. What is your current role?",
        "type": "text",
        "placeholder": "Senior Solution Architect",
    },
    {
        "key": "experience",
        "title": "Years of Experience",
        "prompt": "How many years of professional experience do you have?",
        "type": "slider",
        "min": 0,
        "max": 40,
    },
    {
        "key": "domain_expertise",
        "title": "Domain Expertise",
        "prompt": "Which domains have you worked in? Select all that apply.",
        "type": "multiselect",
        "options": DOMAIN_OPTIONS,
    },
    {
        "key": "target_role",
        "title": "Target AI Role",
        "prompt": "Which AI role are you targeting?",
        "type": "select",
        "options": TARGET_ROLES,
    },
    {
        "key": "weekly_hours",
        "title": "Weekly Learning Hours",
        "prompt": "How many hours can you realistically invest in learning each week?",
        "type": "slider",
        "min": 1,
        "max": 20,
    },
    {
        "key": "learning_preferences",
        "title": "Learning Preference",
        "prompt": "How do you prefer to learn? Select all that apply.",
        "type": "multiselect",
        "options": LEARNING_OPTIONS,
    },
    {
        "key": "constraints",
        "title": "Career Constraints",
        "prompt": "Any constraints we should design around?",
        "type": "multiselect",
        "options": CONSTRAINT_OPTIONS,
    },
    {
        "key": "resume_filename",
        "title": "Resume Upload",
        "prompt": "Upload your resume so we can ground the strategy in your actual experience. PDF or DOCX only.",
        "type": "file",
    },
]


def _format_answer(key: str, value) -> str:
    if key in {"domain_expertise", "learning_preferences", "constraints"}:
        return format_list(value) or "None selected"
    if key == "experience":
        years = int(value or 0)
        return f"{years} year" if years == 1 else f"{years} years"
    if key == "weekly_hours":
        hours = int(value or 0)
        return f"{hours} hour / week" if hours == 1 else f"{hours} hours / week"
    if key == "resume_filename":
        return value or "No file uploaded"
    return str(value) if value not in (None, "") else "—"


def _profile_value(label: str, value: str, empty: bool = False) -> str:
    css = "value empty" if empty else "value"
    display = value if not empty else "Pending"
    return f"""
      <div class="acs-field">
        <div class="label">{label}</div>
        <div class="{css}">{display}</div>
      </div>
    """


def _render_profile(profile: dict) -> None:
    fields = [
        ("Current Role", profile.get("current_role")),
        (
            "Experience",
            f"{profile.get('experience')} years" if profile.get("experience") else "",
        ),
        ("Domain", format_list(profile.get("domain_expertise"))),
        ("Target Role", profile.get("target_role")),
        (
            "Weekly Hours",
            f"{profile.get('weekly_hours')} hrs" if profile.get("weekly_hours") else "",
        ),
        ("Learning", format_list(profile.get("learning_preferences"))),
        ("Constraints", format_list(profile.get("constraints"))),
        ("Resume", profile.get("resume_filename")),
    ]
    body = "".join(
        _profile_value(label, value, empty=not value) for label, value in fields
    )
    st.markdown(
        f"""
        <div class="acs-profile-card">
          <h3>Candidate Profile</h3>
          <div class="acs-muted">Updates live as you answer</div>
          {body}
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_history(step: int, profile: dict) -> None:
    for index in range(min(step, len(QUESTIONS))):
        question = QUESTIONS[index]
        with st.chat_message("assistant"):
            st.markdown(question["prompt"])
        with st.chat_message("user"):
            st.markdown(_format_answer(question["key"], profile.get(question["key"])))


def _widget_key(field: str) -> str:
    return f"input_{field}"


def _collect_answer(question: dict, profile: dict):
    qtype = question["type"]
    key = question["key"]
    widget_key = _widget_key(key)
    if qtype == "text":
        if widget_key not in st.session_state:
            st.session_state[widget_key] = profile.get(key) or ""
        return st.text_input(
            question["title"],
            placeholder=question.get("placeholder", ""),
            key=widget_key,
        )
    if qtype == "slider":
        if widget_key not in st.session_state:
            try:
                stored_int = int(profile.get(key))
            except (TypeError, ValueError):
                stored_int = question["min"]
            st.session_state[widget_key] = min(
                max(stored_int, question["min"]), question["max"]
            )
        return st.slider(
            question["title"],
            min_value=question["min"],
            max_value=question["max"],
            key=widget_key,
        )
    if qtype == "multiselect":
        if widget_key not in st.session_state:
            st.session_state[widget_key] = list(profile.get(key) or [])
        return st.multiselect(
            question["title"],
            options=question["options"],
            key=widget_key,
        )
    if qtype == "select":
        options = ["Select a role"] + question["options"]
        if widget_key not in st.session_state:
            current = profile.get(key) or "Select a role"
            st.session_state[widget_key] = current if current in options else "Select a role"
        choice = st.selectbox(
            question["title"],
            options=options,
            key=widget_key,
        )
        return "" if choice == "Select a role" else choice
    if qtype == "file":
        uploaded = st.file_uploader(
            question["title"],
            type=["pdf", "docx"],
            key=widget_key,
        )
        if uploaded is not None:
            return uploaded.name
        return profile.get(key) or ""
    return None


def _is_valid(question: dict, value) -> tuple[bool, str]:
    qtype = question["type"]
    if qtype == "text" and not str(value or "").strip():
        return False, "Please enter your current role to continue."
    if qtype == "select" and not value:
        return False, "Please choose a target AI role."
    if question["key"] in {"domain_expertise", "learning_preferences"} and not value:
        return False, "Select at least one option to continue."
    return True, ""


def render_assessment() -> None:
    profile = st.session_state.candidate_profile
    step = int(st.session_state.assessment_step)
    total = len(QUESTIONS)
    completed = min(step, total)
    percent = int(round((completed / total) * 100)) if total else 0

    st.markdown("### Career Assessment")
    st.caption("A short conversational intake. Each answer updates your live profile.")
    st.markdown(
        f"""
        <div class="acs-progress-label">
          <span>Profile completion</span>
          <span>{percent}%</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(percent / 100)

    left, right = st.columns([0.7, 0.3], gap="large")

    with left:
        _render_history(step, profile)

        if step < total:
            question = QUESTIONS[step]
            st.caption(f"Question {step + 1} of {total}")
            with st.chat_message("assistant"):
                st.markdown(question["prompt"])
            value = _collect_answer(question, profile)
            continue_label = "Continue" if step < total - 1 else "Finish"
            if st.button(continue_label, type="primary", key=f"continue_{step}"):
                valid, message = _is_valid(question, value)
                if not valid:
                    st.warning(message)
                else:
                    if question["key"] == "current_role":
                        update_profile(current_role=str(value).strip())
                    elif question["key"] == "experience":
                        update_profile(experience=int(value))
                    elif question["key"] == "weekly_hours":
                        update_profile(weekly_hours=int(value))
                    else:
                        update_profile(**{question["key"]: value})
                    st.session_state.assessment_step = step + 1
                    if st.session_state.assessment_step >= total:
                        st.session_state.assessment_complete = True
                    st.rerun()
        else:
            with st.chat_message("assistant"):
                st.markdown(
                    "Your profile is complete. I can now generate a mock 6-month "
                    "career strategy from your answers and our sample intelligence layer."
                )
            generate, retake = st.columns(2)
            with generate:
                if st.button(
                    "Generate Career Strategy",
                    type="primary",
                    use_container_width=True,
                ):
                    st.session_state.assessment_complete = True
                    set_page("dashboard")
                    st.rerun()
            with retake:
                if st.button("Retake Assessment", use_container_width=True):
                    reset_assessment()
                    st.rerun()

    with right:
        _render_profile(st.session_state.candidate_profile)
