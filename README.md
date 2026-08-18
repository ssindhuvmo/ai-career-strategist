# AI Career Strategist

Streamlit MVP for a premium AI career-transition workspace. The app walks a candidate from intake to dashboard, skill-gap analysis, and a 6-month roadmap using mock data and session state only — no backend model is required.

## Screens

- **Home** — product landing, value cards, and CTAs
- **Assessment** — sequential conversational onboarding with a live profile panel
- **Dashboard** — readiness KPIs, radar chart, progress trend, next milestone
- **Skill Analysis** — current vs missing skills, grouped bar chart, focus areas
- **Roadmap** — expandable 6-month plan with task checkboxes and progress tracking

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the URL Streamlit prints (typically http://localhost:8501).

## Mock data

JSON fixtures live in `data/`:

- `candidate_profile.json`
- `skill_analysis.json`
- `roadmap.json`

Use **View Sample Roadmap** on Home to load the sample candidate into session state.
