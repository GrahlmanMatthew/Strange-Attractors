from __future__ import annotations

import numpy as np

from strange_attractors.palettes import Palette


def log_scale(grid: np.ndarray, gamma: float = 2.2) -> np.ndarray:
    raise NotImplementedError


def apply_palette(brightness: np.ndarray, palette: Palette) -> np.ndarray:
    raise NotImplementedError
