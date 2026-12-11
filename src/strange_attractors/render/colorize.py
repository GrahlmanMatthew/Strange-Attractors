from __future__ import annotations

import numpy as np

from strange_attractors.palettes import Palette, interpolate_palette


def log_scale(grid: np.ndarray, gamma: float = 2.2) -> np.ndarray:
    max_val = grid.max()
    if max_val == 0:
        return np.zeros_like(grid, dtype=np.float32)
    brightness = np.log1p(grid) / np.log1p(max_val)
    return (brightness ** (1.0 / gamma)).astype(np.float32)


def apply_palette(brightness: np.ndarray, palette: Palette) -> np.ndarray:
    h, w = brightness.shape
    flat = brightness.ravel()
    rgba = np.empty((flat.size, 4), dtype=np.uint8)
    for i, t in enumerate(flat):
        r, g, b = interpolate_palette(palette, float(t))
        rgba[i] = (r, g, b, 255)
    return rgba.reshape(h, w, 4)
