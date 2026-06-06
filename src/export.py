"""Export helpers for generated drawing sessions."""

from __future__ import annotations

from pathlib import Path

from src.generator import DrawingSession


def _translate_x(session: DrawingSession, x: float) -> float:
    return x + session.width / 2


def _translate_y(session: DrawingSession, y: float) -> float:
    return session.height / 2 - y


def export_svg(session: DrawingSession, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{session.width}" height="{session.height}" viewBox="0 0 {session.width} {session.height}">',
        '<rect width="100%" height="100%" fill="white" />',
    ]
    for segment in session.segments:
        color = f"rgb({segment.color[0]},{segment.color[1]},{segment.color[2]})"
        lines.append(
            f'<line x1="{_translate_x(session, segment.x1):.2f}" y1="{_translate_y(session, segment.y1):.2f}" '
            f'x2="{_translate_x(session, segment.x2):.2f}" y2="{_translate_y(session, segment.y2):.2f}" '
            f'stroke="{color}" stroke-width="{segment.width}" stroke-linecap="round" />'
        )
    lines.append("</svg>")
    output_path.write_text("\n".join(lines), encoding="utf-8")
    return output_path


def export_ppm(session: DrawingSession, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    width = session.width
    height = session.height
    pixels = [[(255, 255, 255) for _ in range(width)] for _ in range(height)]
    for segment in session.segments:
        x = int(round(_translate_x(session, segment.x2)))
        y = int(round(_translate_y(session, segment.y2)))
        if 0 <= x < width and 0 <= y < height:
            pixels[y][x] = segment.color
    with output_path.open("w", encoding="utf-8") as handle:
        handle.write(f"P3\n{width} {height}\n255\n")
        for row in pixels:
            handle.write(" ".join(f"{r} {g} {b}" for r, g, b in row))
            handle.write("\n")
    return output_path
