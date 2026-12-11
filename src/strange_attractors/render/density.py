from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class BoundingBox:
    x_min: float
    x_max: float
    y_min: float
    y_max: float


def compute_bounding_box(points: np.ndarray, padding: float = 0.05) -> BoundingBox:
    raise NotImplementedError


def compute_trail_weights(n_points: int, trail_gamma: float = 2.0) -> np.ndarray:
    raise NotImplementedError


def build_weighted_density_grid(
    points: np.ndarray,
    weights: np.ndarray,
    width: int,
    height: int,
    bbox: BoundingBox,
) -> np.ndarray:
    raise NotImplementedError
