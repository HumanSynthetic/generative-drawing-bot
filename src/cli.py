"""CLI entrypoint for running public drawing sessions."""

from __future__ import annotations

import argparse
from pathlib import Path

from src.behaviors import SessionConfig
from src.export import export_ppm, export_svg
from src.generator import generate_session


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run a generative drawing session.")
    parser.add_argument("--seed", type=int, default=None, help="Optional deterministic seed.")
    parser.add_argument("--steps", type=int, default=2200, help="Number of drawing steps.")
    parser.add_argument("--width", type=int, default=1200, help="Canvas width.")
    parser.add_argument("--height", type=int, default=660, help="Canvas height.")
    parser.add_argument("--format", choices=("svg", "ppm"), default="svg", help="Export format.")
    parser.add_argument("--output", type=Path, required=True, help="Output file path.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    session = generate_session(
        SessionConfig(
            width=args.width,
            height=args.height,
            steps=args.steps,
            seed=args.seed,
        )
    )
    if args.format == "svg":
        path = export_svg(session, args.output)
    else:
        path = export_ppm(session, args.output)
    print("Generative Drawing Bot session complete.")
    print(
        {
            "seed": session.seed,
            "steps": session.steps,
            "segment_count": len(session.segments),
            "output": str(path),
        }
    )


if __name__ == "__main__":
    main()
