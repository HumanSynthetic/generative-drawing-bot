"""Session-based generative drawing engine inspired by the historical turtle scripts."""

from __future__ import annotations

from dataclasses import dataclass
import math
import random

from src.behaviors import BehaviorSet, SessionConfig, choose_behaviors


@dataclass(frozen=True)
class LineSegment:
    x1: float
    y1: float
    x2: float
    y2: float
    color: tuple[int, int, int]
    width: int


@dataclass(frozen=True)
class DrawingSession:
    seed: int | None
    steps: int
    width: int
    height: int
    behaviors: BehaviorSet
    segments: list[LineSegment]
    trace_text: list[str]


def _step_toward(value: int, target: int) -> int:
    if value < target:
        return value + 1
    if value > target:
        return value - 1
    return value


def _clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def generate_session(config: SessionConfig) -> DrawingSession:
    rng = random.Random(config.seed)
    behaviors = choose_behaviors(rng)
    x = 0.0
    y = 0.0
    angle = 0.0
    forward = rng.randrange(-5, 25)
    forward_target = rng.randrange(-23, 24)
    turn = rng.randrange(15, 25)
    turn_target = rng.randrange(-25, 26)
    pen_width = rng.randrange(15, 25)
    pen_width_target = rng.randrange(15, 371)
    red = rng.randrange(256)
    green = rng.randrange(256)
    blue = rng.randrange(256)
    red_target = rng.randrange(256)
    green_target = rng.randrange(256)
    blue_target = rng.randrange(256)
    trace_target = rng.randrange(15, 25)
    trace_chars: list[str] = []
    segments: list[LineSegment] = []

    half_width = config.width / 2
    half_height = config.height / 2

    for _ in range(config.steps):
        if forward == forward_target:
            forward_target = rng.randrange(-23, 24)
        if turn == turn_target:
            turn_target = rng.randrange(-25, 26)
        if pen_width == pen_width_target:
            pen_width_target = rng.randrange(1, 371)
        if red == red_target:
            red_target = rng.randrange(256)
        if green == green_target:
            green_target = rng.randrange(256)
        if blue == blue_target:
            blue_target = rng.randrange(256)
        if len(trace_chars) == trace_target:
            trace_target = rng.randrange(config.trace_limit_max + 1)

        step_forward = 0
        if behaviors.main_forward:
            step_forward += forward
        for active in (
            behaviors.aux_forward,
            behaviors.aux_forward_0,
            behaviors.aux_forward_1,
            behaviors.aux_forward_2,
        ):
            if active and rng.choice([True, False]):
                step_forward += forward

        angle += turn
        radians = math.radians(angle)
        new_x = x + math.cos(radians) * step_forward
        new_y = y + math.sin(radians) * step_forward

        bounced = False
        if new_x > half_width or new_x < -half_width:
            angle += 180
            bounced = True
        if new_y > half_height or new_y < -half_height:
            angle += 180
            bounced = True
        if bounced:
            radians = math.radians(angle)
            new_x = x + math.cos(radians) * step_forward
            new_y = y + math.sin(radians) * step_forward

        new_x = _clamp(new_x, -half_width, half_width)
        new_y = _clamp(new_y, -half_height, half_height)

        color = (red, green, blue)
        width = max(pen_width, 1) if behaviors.pen_size else 3
        segments.append(LineSegment(x, y, new_x, new_y, color, width))

        if behaviors.trace_lines:
            if len(trace_chars) > trace_target:
                trace_chars.pop(0)
            elif len(trace_chars) < trace_target:
                trace_chars.append("_")

        x, y = new_x, new_y
        forward = _step_toward(forward, forward_target)
        turn = _step_toward(turn, turn_target)
        pen_width = _step_toward(pen_width, pen_width_target)
        if behaviors.pen_color:
            red = _step_toward(red, red_target)
            green = _step_toward(green, green_target)
            blue = _step_toward(blue, blue_target)

    return DrawingSession(
        seed=config.seed,
        steps=config.steps,
        width=config.width,
        height=config.height,
        behaviors=behaviors,
        segments=segments,
        trace_text=trace_chars,
    )
