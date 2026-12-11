from __future__ import annotations

from collections.abc import Callable
from typing import Any

import numpy as np

from strange_attractors.model.parameters import LorenzParams, RosslerParams


def lorenz_deriv(state: np.ndarray, params: LorenzParams) -> np.ndarray:
    raise NotImplementedError


def rossler_deriv(state: np.ndarray, params: RosslerParams) -> np.ndarray:
    raise NotImplementedError


def rk4_step(
    deriv_fn: Callable[[np.ndarray, Any], np.ndarray],
    state: np.ndarray,
    params: Any,
    dt: float,
) -> np.ndarray:
    raise NotImplementedError


def integrate_3d(
    system: str,
    params: LorenzParams | RosslerParams,
    n_steps: int,
    dt: float,
    seed: int,
    warmup: int = 2000,
) -> np.ndarray:
    raise NotImplementedError
