"""Tests for strange_attractors.model.attractor_3d (TDD cycle 3)."""

import numpy as np
import pytest

from strange_attractors.model.attractor_3d import (
    integrate_3d,
    lorenz_deriv,
    rk4_step,
    rossler_deriv,
)
from strange_attractors.model.parameters import LorenzParams, RosslerParams


def test_lorenz_deriv_known_state():
    # At state (1, 1, 1) with default params:
    # dx/dt = sigma*(y-x) = 10*(1-1) = 0
    # dy/dt = x*(rho-z) - y = 1*(28-1) - 1 = 26
    # dz/dt = x*y - beta*z = 1 - 8/3
    state = np.array([1.0, 1.0, 1.0])
    deriv = lorenz_deriv(state, LorenzParams())
    assert deriv.shape == (3,)
    assert deriv[0] == pytest.approx(0.0)
    assert deriv[1] == pytest.approx(26.0)
    assert deriv[2] == pytest.approx(1.0 - 8 / 3)


def test_rossler_deriv_known_state():
    # At state (1, 1, 1) with default params (a=0.1, b=0.1, c=14):
    # dx/dt = -y - z = -2
    # dy/dt = x + a*y = 1.1
    # dz/dt = b + z*(x - c) = 0.1 - 13 = -12.9
    state = np.array([1.0, 1.0, 1.0])
    deriv = rossler_deriv(state, RosslerParams())
    assert deriv.shape == (3,)
    assert deriv[0] == pytest.approx(-2.0)
    assert deriv[1] == pytest.approx(1.1)
    assert deriv[2] == pytest.approx(-12.9)


def test_rk4_step_lorenz_close_to_euler():
    # For small dt, RK4 and Euler agree to within O(dt^2 * max_deriv).
    # Lorenz derivatives at (1,1,1) can reach ~26, so tolerance is ~1e-3.
    state = np.array([1.0, 1.0, 1.0])
    params = LorenzParams()
    dt = 0.001
    rk4 = rk4_step(lorenz_deriv, state, params, dt)
    euler = state + dt * lorenz_deriv(state, params)
    assert np.allclose(rk4, euler, atol=1e-3)


def test_integrate_3d_lorenz_shape():
    result = integrate_3d("lorenz", LorenzParams(), n_steps=500, dt=0.005, seed=0)
    assert result.shape == (500, 3)
    assert result.dtype == np.float64


def test_integrate_3d_is_deterministic():
    r1 = integrate_3d("lorenz", LorenzParams(), n_steps=200, dt=0.005, seed=7)
    r2 = integrate_3d("lorenz", LorenzParams(), n_steps=200, dt=0.005, seed=7)
    assert np.array_equal(r1, r2)


def test_integrate_3d_no_nan_or_inf():
    result = integrate_3d("lorenz", LorenzParams(), n_steps=500, dt=0.005, seed=0)
    assert not np.any(np.isnan(result))
    assert not np.any(np.isinf(result))
