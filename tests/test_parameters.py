"""Tests for strange_attractors.model.parameters (TDD cycle 2)."""

import pytest

from strange_attractors.model.parameters import (
    AttractorRun,
    LorenzParams,
    RosslerParams,
    run_from_dict,
    run_to_dict,
)


def test_round_trip_preserves_all_fields():
    run = AttractorRun(
        system="lorenz",
        params=LorenzParams(sigma=10.0, rho=28.0, beta=8 / 3),
        seed=42,
        n_steps=1000,
        dt=0.005,
        rotation=(0.1, 0.2, 0.3),
        palette="ember",
    )
    assert run_from_dict(run_to_dict(run)) == run


def test_run_from_dict_raises_for_unknown_system():
    data = {
        "system": "unknown",
        "params": {"sigma": 10.0, "rho": 28.0, "beta": 8 / 3},
        "seed": 0,
        "n_steps": 1000,
        "dt": 0.005,
        "rotation": [0.0, 0.0, 0.0],
        "palette": "ember",
    }
    with pytest.raises(ValueError):
        run_from_dict(data)


def test_default_params_have_correct_values():
    p = LorenzParams()
    assert p.sigma == 10.0
    assert p.rho == 28.0
    assert abs(p.beta - 8 / 3) < 1e-12

    r = RosslerParams()
    assert r.a == 0.1
    assert r.b == 0.1
    assert r.c == 14.0
