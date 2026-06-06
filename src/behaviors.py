"""Behavior toggles and session configuration for the drawing bot."""

from __future__ import annotations

from dataclasses import dataclass
import random


@dataclass(frozen=True)
class BehaviorSet:
    main_forward: bool
    aux_forward: bool
    aux_forward_0: bool
    aux_forward_1: bool
    aux_forward_2: bool
    pen_size: bool
    pen_color: bool
    trace_lines: bool


@dataclass(frozen=True)
class SessionConfig:
    width: int = 1200
    height: int = 660
    steps: int = 2200
    seed: int | None = None
    trace_limit_max: int = 64


def choose_behaviors(rng: random.Random) -> BehaviorSet:
    return BehaviorSet(
        main_forward=True,
        aux_forward=rng.choice([True, False]),
        aux_forward_0=rng.choice([True, False]),
        aux_forward_1=rng.choice([True, False]),
        aux_forward_2=rng.choice([True, False]),
        pen_size=rng.choice([True, False]),
        pen_color=True,
        trace_lines=rng.choice([True, False]),
    )
