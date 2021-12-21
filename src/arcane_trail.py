"""Utility module for building ArcaneTrail ideas."""
from __future__ import annotations

import json
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional

DATA_ROOT = Path(__file__).resolve().parent.parent / "data"


@dataclass
class TrailIdea:
    domain: str
    angle: str
    tone: str
    note: str

    def describe(self) -> str:
        return f"[{self.domain}] {self.angle} (tone: {self.tone}) - {self.note}"


class ArcaneTrailGenerator:
    def __init__(self, pillars: Dict[str, List[str]], tone_options: List[str]) -> None:
        self.pillars = pillars
        self.tone_options = tone_options
        self.journal: List[str] = []

    @classmethod
    def from_json(cls, file_name: str = "pillars.json") -> "ArcaneTrailGenerator":
        path = DATA_ROOT / file_name
        raw = json.loads(path.read_text())
        return cls(raw["pillars"], raw["tones"])

    def _choose_random(self, options: List[str]) -> str:
        if not options:
            return ""
        return random.choice(options)

    def build_one(self) -> TrailIdea:
        domain = self._choose_random(list(self.pillars.keys()))
        angle = self._choose_random(self.pillars[domain])
        tone = self._choose_random(self.tone_options)
        note = f"Sketch idea generated at {random.randint(1000, 9999)} milestone."
        idea = TrailIdea(domain, angle, tone, note)
        self.journal.append(idea.describe())
        return idea

    def summary(self) -> str:
        return " | ".join(self.journal[-3:]) if self.journal else "No trails yet."
