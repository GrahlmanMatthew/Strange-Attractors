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
    x_min, y_min = points.min(axis=0)
    x_max, y_max = points.max(axis=0)
    x_pad = (x_max - x_min) * padding
    y_pad = (y_max - y_min) * padding
    return BoundingBox(
        x_min=float(x_min - x_pad),
        x_max=float(x_max + x_pad),
        y_min=float(y_min - y_pad),
        y_max=float(y_max + y_pad),
    )


def compute_trail_weights(n_points: int, trail_gamma: float = 2.0) -> np.ndarray:
    t = np.linspace(0.0, 1.0, n_points, dtype=np.float32)
    return t**trail_gamma


def build_weighted_density_grid(
    points: np.ndarray,
    weights: np.ndarray,
    width: int,
    height: int,
    bbox: BoundingBox,
) -> np.ndarray:
    grid = np.zeros((height, width), dtype=np.float32)

    x_scale = (width - 1) / (bbox.x_max - bbox.x_min)
    y_scale = (height - 1) / (bbox.y_max - bbox.y_min)

    col = np.clip(((points[:, 0] - bbox.x_min) * x_scale).astype(np.int32), 0, width - 1)
    row = np.clip(((points[:, 1] - bbox.y_min) * y_scale).astype(np.int32), 0, height - 1)

    np.add.at(grid, (row, col), weights)
    return grid
