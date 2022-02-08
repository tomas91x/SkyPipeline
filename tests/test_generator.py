"""Minimal regression-style assertions for ArcaneTrail."""
from src.arcane_trail import ArcaneTrailGenerator


def test_build_one_returns_valid_trail() -> None:
    generator = ArcaneTrailGenerator.from_json()
    idea = generator.build_one()
    assert idea.domain in generator.pillars
    assert idea.tone in generator.tone_options
    assert isinstance(idea.describe(), str)


def test_journal_tracks_recent_entries() -> None:
    generator = ArcaneTrailGenerator.from_json()
    _ = generator.build_one()
    _ = generator.build_one()
    summary = generator.summary()
    assert "No trails" not in summary
