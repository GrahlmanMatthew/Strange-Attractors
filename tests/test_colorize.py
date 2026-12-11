"""Tests for strange_attractors.render.colorize (TDD cycle 5)."""

import numpy as np

from strange_attractors.palettes import EMBER
from strange_attractors.render.colorize import apply_palette, log_scale


def test_log_scale_all_zero_returns_zero():
    grid = np.zeros((4, 4), dtype=np.float32)
    result = log_scale(grid)
    assert result.dtype == np.float32
    assert result.shape == (4, 4)
    np.testing.assert_array_equal(result, 0.0)


def test_log_scale_uniform_nonzero_returns_ones():
    grid = np.full((4, 4), 5.0, dtype=np.float32)
    result = log_scale(grid)
    np.testing.assert_allclose(result, 1.0, atol=1e-6)


def test_log_scale_output_in_unit_range():
    rng = np.random.default_rng(0)
    grid = rng.uniform(0, 1000, (8, 8)).astype(np.float32)
    result = log_scale(grid)
    assert np.all(result >= 0.0)
    assert np.all(result <= 1.0)


def test_apply_palette_shape_and_dtype():
    brightness = np.zeros((6, 8), dtype=np.float32)
    result = apply_palette(brightness, EMBER)
    assert result.shape == (6, 8, 4)
    assert result.dtype == np.uint8


def test_apply_palette_zero_maps_to_first_stop():
    brightness = np.zeros((2, 2), dtype=np.float32)
    result = apply_palette(brightness, EMBER)
    # First stop of EMBER is #000000 → (0, 0, 0)
    assert tuple(result[0, 0, :3]) == (0, 0, 0)
    assert result[0, 0, 3] == 255


def test_apply_palette_one_maps_to_last_stop():
    brightness = np.ones((2, 2), dtype=np.float32)
    result = apply_palette(brightness, EMBER)
    # Last stop of EMBER is #ffffff → (255, 255, 255)
    assert tuple(result[0, 0, :3]) == (255, 255, 255)
    assert result[0, 0, 3] == 255
