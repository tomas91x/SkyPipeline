"""Simple CLI that exposes ArcaneTrailGenerator."""
from __future__ import annotations

import argparse
from typing import List

from src.arcane_trail import ArcaneTrailGenerator


def parse_args(args: List[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser("ArcaneTrail CLI")
    parser.add_argument("-n", "--count", type=int, default=1, help="how many trails to generate")
    parser.add_argument("-s", "--summary", action="store_true", help="print the recent summary")
    return parser.parse_args(args=args)


def main() -> None:
    opts = parse_args()
    generator = ArcaneTrailGenerator.from_json()
    ideas = [generator.build_one() for _ in range(max(1, opts.count))]
    for idea in ideas:
        print(idea.describe())
    if opts.summary:
        print("Recent journal:", generator.summary())


if __name__ == "__main__":
    main()
