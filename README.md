# Generative Drawing Bot

A creative-coding bot rebuilt from an early automation archive, generating abstract artwork through randomized drawing behavior, evolving color state, and exportable render sessions.

## Overview

This repo is a sanitized reconstruction of the `generative-drawing-bot` extract from the `ookooko` archive. The historical source mixed a strong generative drawing core with later social-media automation, desktop editing experiments, and machine-local workflow glue. The public version keeps the drawing engine and export pipeline while removing the unsafe surrounding runtime.

## What This Repo Represents

- randomized turtle-style drawing behavior
- seedable artwork sessions
- evolving movement, rotation, color, and pen-width state
- bounded drawing runs that export finished artifacts
- a small creative pipeline rather than a one-off sketch

## Repo Layout

- `docs/lineage.md`
- `docs/architecture.md`
- `docs/reconstruction-boundary.md`
- `src/behaviors.py`
- `src/generator.py`
- `src/export.py`
- `src/cli.py`
- `tests/test_generator.py`

## Running The Demo

```bash
python -m src.cli --seed 42 --steps 1800 --output ./examples/session.svg
```

You can also write a lightweight raster export:

```bash
python -m src.cli --seed 42 --steps 1800 --format ppm --output ./examples/session.ppm
```

## Running Tests

```bash
python -m unittest discover -s tests -p "test_*.py"
```

## Notes

- this repo is reconstructed from historical private work
- the public value is the artwork engine and output pipeline
- the original social-media and desktop automation layers were intentionally removed
