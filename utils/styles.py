"""Premium dark-theme CSS for the AI Career Strategist UI."""

import streamlit as st

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
  font-family: 'Inter', sans-serif;
}

.stApp {
  background:
    radial-gradient(1200px 500px at 50% -10%, rgba(0, 181, 255, 0.12), transparent 55%),
    radial-gradient(800px 400px at 100% 0%, rgba(16, 185, 129, 0.06), transparent 45%),
    #0B1120;
  color: #FFFFFF;
}

section[data-testid="stSidebar"] {
  background: #111827;
  border-right: 1px solid rgba(148, 163, 184, 0.12);
}

section[data-testid="stSidebar"] > div {
  background: #111827;
  padding-top: 1.2rem;
}

[data-testid="stHeader"] {
  background: rgba(11, 17, 32, 0.6);
  backdrop-filter: blur(8px);
}

#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
[data-testid="stDecoration"] { display: none; }
[data-testid="stSidebarNav"] { display: none; }

h1, h2, h3, h4 { color: #FFFFFF; letter-spacing: -0.02em; }

.block-container {
  padding-top: 2rem;
  padding-bottom: 3rem;
  max-width: 1280px;
}

/* Brand */
.acs-brand {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin: 0 0 1.5rem 0;
  padding: 0 0.25rem;
}
.acs-mark {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: linear-gradient(135deg, #00B5FF, #10B981);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  color: #0B1120;
  font-size: 0.95rem;
}
.acs-brand-text {
  display: flex;
  flex-direction: column;
}
.acs-brand-title {
  font-weight: 700;
  font-size: 0.95rem;
  color: #FFFFFF;
  line-height: 1.2;
}
.acs-brand-sub {
  font-size: 0.72rem;
  color: #94A3B8;
}

/* Nav buttons */
section[data-testid="stSidebar"] .stButton > button {
  border-radius: 10px;
  border: 1px solid transparent;
  background: transparent;
  color: #94A3B8;
  font-weight: 600;
  justify-content: flex-start;
  padding: 0.65rem 0.9rem;
  transition: all 0.18s ease;
}
section[data-testid="stSidebar"] .stButton > button:hover {
  background: rgba(0, 181, 255, 0.08);
  color: #FFFFFF;
  border-color: rgba(0, 181, 255, 0.2);
}
section[data-testid="stSidebar"] [data-testid="stButton"] button[kind="primary"] {
  background: rgba(0, 181, 255, 0.14);
  color: #00B5FF;
  border: 1px solid rgba(0, 181, 255, 0.35);
}

.acs-summary {
  background: #1E293B;
  border: 1px solid rgba(148, 163, 184, 0.12);
  border-radius: 14px;
  padding: 1rem 1rem 0.85rem;
  margin-top: 0.4rem;
}
.acs-summary h4 {
  margin: 0 0 0.75rem 0;
  font-size: 0.78rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #94A3B8;
  font-weight: 600;
}
.acs-summary-row {
  display: flex;
  justify-content: space-between;
  gap: 0.75rem;
  font-size: 0.82rem;
  margin-bottom: 0.55rem;
}
.acs-summary-row span { color: #94A3B8; }
.acs-summary-row strong { color: #FFFFFF; font-weight: 600; text-align: right; }
.acs-score {
  margin-top: 0.35rem;
  padding-top: 0.7rem;
  border-top: 1px solid rgba(148, 163, 184, 0.12);
}
.acs-score-value {
  color: #00B5FF;
  font-size: 1.35rem;
  font-weight: 800;
}

/* Hero */
.acs-hero {
  text-align: center;
  padding: 3.2rem 1rem 1.4rem;
}
.acs-kicker {
  display: inline-block;
  padding: 0.28rem 0.75rem;
  border-radius: 999px;
  background: rgba(0, 181, 255, 0.12);
  color: #00B5FF;
  font-size: 0.78rem;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin-bottom: 1.1rem;
}
.acs-hero h1 {
  font-size: 3.15rem;
  font-weight: 800;
  margin: 0 0 0.85rem 0;
  background: linear-gradient(90deg, #FFFFFF 20%, #00B5FF 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  line-height: 1.1;
}
.acs-hero p {
  color: #94A3B8;
  font-size: 1.15rem;
  max-width: 640px;
  margin: 0 auto 1.6rem;
  line-height: 1.6;
}

.acs-card {
  background: #1E293B;
  border: 1px solid rgba(148, 163, 184, 0.12);
  border-radius: 16px;
  padding: 1.25rem 1.2rem 1.15rem;
  height: 100%;
  min-height: 168px;
}
.acs-card:hover {
  border-color: rgba(0, 181, 255, 0.35);
  box-shadow: 0 10px 30px rgba(0, 181, 255, 0.08);
}
.acs-icon {
  width: 42px;
  height: 42px;
  border-radius: 12px;
  background: rgba(0, 181, 255, 0.12);
  color: #00B5FF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  margin-bottom: 0.85rem;
}
.acs-card h3 {
  margin: 0 0 0.4rem 0;
  font-size: 1.02rem;
  font-weight: 700;
}
.acs-card p {
  margin: 0;
  color: #94A3B8;
  font-size: 0.9rem;
  line-height: 1.5;
}

.acs-cta {
  text-align: center;
  margin: 2.2rem 0 0.5rem;
}

/* KPI */
.acs-kpi {
  background: #1E293B;
  border: 1px solid rgba(148, 163, 184, 0.12);
  border-radius: 16px;
  padding: 1.15rem 1.1rem;
}
.acs-kpi-label {
  color: #94A3B8;
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
.acs-kpi-value {
  color: #FFFFFF;
  font-size: 2rem;
  font-weight: 800;
  margin-top: 0.35rem;
  letter-spacing: -0.03em;
}
.acs-kpi-value.accent { color: #00B5FF; }
.acs-kpi-value.success { color: #10B981; }
.acs-kpi-value.warn { color: #F59E0B; }

.acs-panel {
  background: #1E293B;
  border: 1px solid rgba(148, 163, 184, 0.12);
  border-radius: 16px;
  padding: 1.25rem 1.3rem;
  margin-bottom: 1rem;
}
.acs-panel h3 {
  margin: 0 0 1rem 0;
  font-size: 1.05rem;
}
.acs-meta-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0.85rem 1.2rem;
}
.acs-meta-label {
  color: #94A3B8;
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 0.2rem;
}
.acs-meta-value {
  color: #FFFFFF;
  font-weight: 600;
  font-size: 0.95rem;
}

.acs-badge {
  display: inline-block;
  padding: 0.18rem 0.55rem;
  border-radius: 999px;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.acs-badge.high { background: rgba(245, 158, 11, 0.15); color: #F59E0B; }
.acs-badge.medium { background: rgba(0, 181, 255, 0.15); color: #00B5FF; }
.acs-badge.done { background: rgba(16, 185, 129, 0.15); color: #10B981; }
.acs-badge.progress { background: rgba(0, 181, 255, 0.15); color: #00B5FF; }
.acs-badge.pending { background: rgba(148, 163, 184, 0.15); color: #94A3B8; }

.acs-skill-row {
  display: grid;
  grid-template-columns: 150px 1fr 48px;
  gap: 0.75rem;
  align-items: center;
  margin-bottom: 0.7rem;
}
.acs-skill-name { font-size: 0.88rem; color: #FFFFFF; }
.acs-skill-val { font-size: 0.82rem; color: #94A3B8; text-align: right; }
.acs-bar {
  height: 8px;
  background: rgba(148, 163, 184, 0.16);
  border-radius: 999px;
  overflow: hidden;
}
.acs-bar > span {
  display: block;
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, #00B5FF, #38d0ff);
}
.acs-bar.warn > span {
  background: linear-gradient(90deg, #F59E0B, #fbbf24);
}

.acs-profile-card {
  background: #1E293B;
  border: 1px solid rgba(148, 163, 184, 0.12);
  border-radius: 16px;
  padding: 1.15rem 1.1rem;
  position: sticky;
  top: 1rem;
}
.acs-profile-card h3 {
  margin: 0 0 0.15rem 0;
  font-size: 1rem;
}
.acs-muted { color: #94A3B8; font-size: 0.8rem; margin-bottom: 0.9rem; }
.acs-field { margin-bottom: 0.75rem; }
.acs-field .label {
  color: #94A3B8;
  font-size: 0.72rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
}
.acs-field .value {
  color: #FFFFFF;
  font-weight: 600;
  font-size: 0.92rem;
  margin-top: 0.15rem;
}
.acs-field .value.empty { color: #64748B; font-weight: 500; }

.acs-welcome h1 { margin-bottom: 0.25rem; }
.acs-welcome p { color: #94A3B8; margin-top: 0; }

.acs-progress-label {
  display: flex;
  justify-content: space-between;
  color: #94A3B8;
  font-size: 0.82rem;
  margin-bottom: 0.35rem;
}

.acs-month-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.75rem;
}
.acs-month-meta {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0.75rem;
  margin: 0.75rem 0 1rem;
}
.acs-chip {
  background: rgba(15, 23, 42, 0.55);
  border: 1px solid rgba(148, 163, 184, 0.12);
  border-radius: 12px;
  padding: 0.7rem 0.8rem;
}
.acs-chip .label { color: #94A3B8; font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.05em; }
.acs-chip .value { color: #FFFFFF; font-weight: 600; margin-top: 0.2rem; }

.acs-outcome {
  color: #94A3B8;
  font-size: 0.9rem;
  line-height: 1.55;
  margin-bottom: 0.85rem;
}

div[data-testid="stChatMessage"] {
  background: #1E293B;
  border: 1px solid rgba(148, 163, 184, 0.1);
  border-radius: 14px;
}

.stButton > button[kind="primary"] {
  background: #00B5FF;
  color: #0B1120;
  font-weight: 700;
  border: none;
  border-radius: 10px;
}
.stButton > button[kind="primary"]:hover {
  background: #33c4ff;
  color: #0B1120;
}
.stButton > button[kind="secondary"] {
  background: transparent;
  border: 1px solid rgba(0, 181, 255, 0.4);
  color: #00B5FF;
  font-weight: 600;
  border-radius: 10px;
}

.stProgress > div > div > div > div {
  background-color: #00B5FF;
}

.acs-section-title {
  font-size: 1.15rem;
  font-weight: 700;
  margin: 0.4rem 0 0.9rem;
}

.acs-focus p {
  color: #94A3B8;
  font-size: 0.88rem;
  margin: 0.4rem 0 0;
  line-height: 1.5;
}
"""


def inject_css() -> None:
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
