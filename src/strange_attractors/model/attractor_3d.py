from __future__ import annotations

from collections.abc import Callable
from typing import Any

import numpy as np

from strange_attractors.config.constants import WARMUP_STEPS
from strange_attractors.model.parameters import LorenzParams, RosslerParams


def lorenz_deriv(state: np.ndarray, params: LorenzParams) -> np.ndarray:
    x, y, z = state
    return np.array(
        [
            params.sigma * (y - x),
            x * (params.rho - z) - y,
            x * y - params.beta * z,
        ]
    )


def rossler_deriv(state: np.ndarray, params: RosslerParams) -> np.ndarray:
    x, y, z = state
    return np.array(
        [
            -y - z,
            x + params.a * y,
            params.b + z * (x - params.c),
        ]
    )


def rk4_step(
    deriv_fn: Callable[[np.ndarray, Any], np.ndarray],
    state: np.ndarray,
    params: Any,
    dt: float,
) -> np.ndarray:
    k1 = deriv_fn(state, params)
    k2 = deriv_fn(state + 0.5 * dt * k1, params)
    k3 = deriv_fn(state + 0.5 * dt * k2, params)
    k4 = deriv_fn(state + dt * k3, params)
    return state + (dt / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)


_DERIV_FNS = {
    "lorenz": lorenz_deriv,
    "rossler": rossler_deriv,
}

_START_POINTS = {
    "lorenz": np.array([0.1, 0.0, 0.0]),
    "rossler": np.array([0.1, 0.0, 0.0]),
}


def integrate_3d(
    system: str,
    params: LorenzParams | RosslerParams,
    n_steps: int,
    dt: float,
    seed: int,
    warmup: int = WARMUP_STEPS,
) -> np.ndarray:
    deriv_fn = _DERIV_FNS[system]
    rng = np.random.default_rng(seed)
    state = _START_POINTS[system] + rng.uniform(-0.01, 0.01, 3)

    for _ in range(warmup):
        state = rk4_step(deriv_fn, state, params, dt)

    trajectory = np.empty((n_steps, 3), dtype=np.float64)
    for i in range(n_steps):
        state = rk4_step(deriv_fn, state, params, dt)
        trajectory[i] = state

    return trajectory
