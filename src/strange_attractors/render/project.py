from __future__ import annotations

import numpy as np


def rotation_matrix(rx: float, ry: float, rz: float) -> np.ndarray:
    raise NotImplementedError


def project_3d_to_2d(
    points: np.ndarray,
    rx: float = 0.0,
    ry: float = 0.0,
    rz: float = 0.0,
) -> np.ndarray:
    raise NotImplementedError
