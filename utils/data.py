"""Load mock JSON datasets used across the UI."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


@lru_cache(maxsize=8)
def load_json(filename: str) -> Any:
    path = DATA_DIR / filename
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def load_candidate_profile() -> dict:
    return dict(load_json("candidate_profile.json"))


def load_skill_analysis() -> dict:
    return load_json("skill_analysis.json")


def load_roadmap() -> dict:
    return load_json("roadmap.json")
