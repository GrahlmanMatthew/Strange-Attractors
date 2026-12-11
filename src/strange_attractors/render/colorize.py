from __future__ import annotations

import numpy as np

from strange_attractors.palettes import Palette, interpolate_palette

_LUT_SIZE = 1024


def _build_lut(palette: Palette) -> np.ndarray:
    lut = np.zeros((_LUT_SIZE, 3), dtype=np.uint8)
    for i in range(_LUT_SIZE):
        r, g, b = interpolate_palette(palette, i / (_LUT_SIZE - 1))
        lut[i] = (r, g, b)
    return lut


def log_scale(grid: np.ndarray, gamma: float = 2.2) -> np.ndarray:
    max_val = grid.max()
    if max_val == 0:
        return np.zeros_like(grid, dtype=np.float32)
    brightness = np.log1p(grid) / np.log1p(max_val)
    return (brightness ** (1.0 / gamma)).astype(np.float32)


def apply_palette(brightness: np.ndarray, palette: Palette) -> np.ndarray:
    lut = _build_lut(palette)
    indices = np.clip((brightness * (_LUT_SIZE - 1)).astype(np.int32), 0, _LUT_SIZE - 1)
    rgb = lut[indices]
    alpha = np.full((*brightness.shape, 1), 255, dtype=np.uint8)
    return np.concatenate([rgb, alpha], axis=-1)
