# ArcaneTrail

ArcaneTrail is a solo automation sketchbook that randomly mixes Web2 and Web3 motifs to help me imagine unusual personal projects. Each story trail highlights a domain (e.g., tooling, trading, AI, or bot) and ties it to a plausible weekend build I could actually pursue.

## Why this project exists
- I want something that feels like a real side project, where I noodle on a single idea, commit, and push once a part feels solid.
- Oddball combinations keep the work interesting and teach me to switch between tooling, trading, AI, bot, and science mindsets.
- Having a structured narrative makes the weekend work feel like building a small product instead of just hacking on random snippets.

## What ArcaneTrail does (in this phase)
1. Lists thematic notes for Web2/Web3 randomness.
2. Keeps a running notebook of techniques and workflows.
3. Serves as a starting point to flesh out a sketch whenever I unblock a quiet evening.

## Usage snapshot
- `python -m scripts.arcane_cli -n 2` prints two random trails.
- Add `--summary` to see the most recent notes from the generator's journal.
- The CLI will eventually live alongside the JSON-backed template store, so I can swap between Web2 tooling ideas and Web3 trading experiments in one go.

## Layout notes
- `src/arcane_trail.py` holds the generator that mixes pillars and tones.
- `src/template_store.py` keeps the mini catalog of story templates mentioned in `docs/template_notes.md`.
- `data/` stores the raw pillars and templates that both `ArcaneTrailGenerator` and the CLI rely on.
- `tests/` keeps a light regression check so I can prove the generator keeps returning valid ideas.

## Future steps
- Build a CLI that can generate ideas on demand. *(current work is the CLI in `scripts/`)*.
- Add JSON-backed templates for story arcs and technical checkpoints. *(template store already has a catalog to expand)*.
- Start a log of real modifications to the generator so it feels like a living solo project.
