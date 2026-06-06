# Architecture

## Purpose

This repo demonstrates the public-safe core of the historical drawing bot:

- randomized state transitions
- turtle-style movement over a bounded canvas
- evolving pen width and color
- session-based rendering and export

## Data Flow

1. A drawing session is configured with seed, step count, and canvas bounds.
2. Behavior toggles decide which movement and styling systems are active.
3. The generator advances a virtual turtle across the canvas.
4. Boundary collisions flip direction to keep the drawing on-screen.
5. Each step records a line segment with color and stroke width.
6. Export helpers write the session to SVG or PPM.

## Main Parts

### Behaviors

`src/behaviors.py`

- configures which historical drawing behaviors are active
- mirrors the source pattern where movement, color, line trace, and pen width could switch on or off

### Generator

`src/generator.py`

- runs the artwork session
- updates movement, rotation, pen width, and color targets over time
- records the final line segments that define the piece

### Export

`src/export.py`

- writes the generated session to portable formats
- keeps the historical “saved artifact” idea without the machine-local conversion stack

### CLI

`src/cli.py`

- provides a small public interface for reproducible runs
- supports seed, steps, output format, and file path selection

## What Is Intentionally Missing

- Instagram credentials and posting flows
- desktop automation for GIMP or other GUI tools
- hardcoded machine paths
- raw trigger pickle files and local environment assumptions
