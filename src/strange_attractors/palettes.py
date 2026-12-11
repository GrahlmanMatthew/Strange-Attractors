from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class Palette:
    name: str
    stops: list[tuple[float, str]]  # (t in [0,1], "#rrggbb")


EMBER = Palette(
    name="ember",
    stops=[
        (0.00, "#000000"),
        (0.08, "#1a0030"),
        (0.22, "#6b0082"),
        (0.40, "#c43caa"),
        (0.58, "#ff6600"),
        (0.78, "#ffcc00"),
        (1.00, "#ffffff"),
    ],
)

VIOLET_FIRE = Palette(
    name="violet_fire",
    stops=[
        (0.00, "#000000"),
        (0.12, "#0d0020"),
        (0.32, "#4b0082"),
        (0.55, "#9400d3"),
        (0.75, "#ff1493"),
        (0.90, "#ff6eb4"),
        (1.00, "#ffffff"),
    ],
)

OCEAN_DEPTH = Palette(
    name="ocean_depth",
    stops=[
        (0.00, "#000000"),
        (0.15, "#001a40"),
        (0.38, "#0066cc"),
        (0.62, "#00ccaa"),
        (0.82, "#80ffcc"),
        (1.00, "#ffffff"),
    ],
)

PALETTES: dict[str, Palette] = {
    "ember": EMBER,
    "violet_fire": VIOLET_FIRE,
    "ocean_depth": OCEAN_DEPTH,
}


def _hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def interpolate_palette(palette: Palette, t: float) -> tuple[int, int, int]:
    t = float(np.clip(t, 0.0, 1.0))
    stops = palette.stops
    if t <= stops[0][0]:
        return _hex_to_rgb(stops[0][1])
    if t >= stops[-1][0]:
        return _hex_to_rgb(stops[-1][1])
    for i in range(len(stops) - 1):
        t0, c0 = stops[i]
        t1, c1 = stops[i + 1]
        if t0 <= t <= t1:
            alpha = (t - t0) / (t1 - t0)
            r0, g0, b0 = _hex_to_rgb(c0)
            r1, g1, b1 = _hex_to_rgb(c1)
            return (
                int(round(r0 + alpha * (r1 - r0))),
                int(round(g0 + alpha * (g1 - g0))),
                int(round(b0 + alpha * (b1 - b0))),
            )
    return _hex_to_rgb(stops[-1][1])


def random_palette(rng: np.random.Generator) -> Palette:
    raise NotImplementedError
