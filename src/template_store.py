"""Small helper that keeps track of templates for ArcaneTrail."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List

DATA_ROOT = Path(__file__).resolve().parent.parent / "data"


@dataclass
class TrailTemplate:
    title: str
    description: str
    focus: str

    def summarize(self) -> str:
        return f"{self.title} ({self.focus}) - {self.description}"


class TemplateStore:
    def __init__(self, templates: List[TrailTemplate]) -> None:
        self.templates = templates

    @classmethod
    def load(cls, file_name: str = "story_templates.json") -> "TemplateStore":
        path = DATA_ROOT / file_name
        raw = json.loads(path.read_text())
        templates = [TrailTemplate(**entry) for entry in raw.get("templates", [])]
        return cls(templates)

    def lookup(self, focus_filter: str) -> List[TrailTemplate]:
        return [template for template in self.templates if focus_filter in template.focus]
