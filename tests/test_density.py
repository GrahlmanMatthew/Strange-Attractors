"""Tests for strange_attractors.render.density (TDD cycle 4)."""

import numpy as np
import pytest

from strange_attractors.render.density import (
    BoundingBox,
    build_weighted_density_grid,
    compute_bounding_box,
    compute_trail_weights,
)


def test_trail_weights_linear_known_values():
    weights = compute_trail_weights(4, trail_gamma=1.0)
    expected = np.array([0.0, 1 / 3, 2 / 3, 1.0], dtype=np.float32)
    assert weights.dtype == np.float32
    np.testing.assert_allclose(weights, expected, atol=1e-6)


def test_trail_weights_in_range_and_increasing():
    weights = compute_trail_weights(100, trail_gamma=2.0)
    assert weights.dtype == np.float32
    assert np.all(weights >= 0.0)
    assert np.all(weights <= 1.0)
    assert np.all(np.diff(weights) >= 0)


def test_bounding_box_no_padding_tight():
    points = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
    bbox = compute_bounding_box(points, padding=0.0)
    assert bbox.x_min == pytest.approx(1.0)
    assert bbox.x_max == pytest.approx(5.0)
    assert bbox.y_min == pytest.approx(2.0)
    assert bbox.y_max == pytest.approx(6.0)


def test_bounding_box_padding_expands_correctly():
    points = np.array([[0.0, 0.0], [10.0, 10.0]])
    bbox = compute_bounding_box(points, padding=0.05)
    width = 10.0
    height = 10.0
    assert bbox.x_min == pytest.approx(0.0 - 0.05 * width)
    assert bbox.x_max == pytest.approx(10.0 + 0.05 * width)
    assert bbox.y_min == pytest.approx(0.0 - 0.05 * height)
    assert bbox.y_max == pytest.approx(10.0 + 0.05 * height)


def test_density_grid_centre_point():
    # One point exactly at bbox centre with weight 1 goes into the central bin
    bbox = BoundingBox(x_min=0.0, x_max=4.0, y_min=0.0, y_max=4.0)
    points = np.array([[2.0, 2.0]])
    weights = np.array([1.0], dtype=np.float32)
    grid = build_weighted_density_grid(points, weights, width=4, height=4, bbox=bbox)
    assert grid.dtype == np.float32
    assert grid.shape == (4, 4)
    assert grid.sum() == pytest.approx(1.0)


def test_density_grid_shape_and_dtype():
    bbox = BoundingBox(x_min=-1.0, x_max=1.0, y_min=-1.0, y_max=1.0)
    points = np.zeros((10, 2))
    weights = np.ones(10, dtype=np.float32)
    grid = build_weighted_density_grid(points, weights, width=8, height=6, bbox=bbox)
    assert grid.shape == (6, 8)
    assert grid.dtype == np.float32


def test_density_grid_clamps_out_of_bounds():
    bbox = BoundingBox(x_min=0.0, x_max=1.0, y_min=0.0, y_max=1.0)
    # Point far outside — should clamp to edge, not raise
    points = np.array([[100.0, 100.0]])
    weights = np.array([1.0], dtype=np.float32)
    grid = build_weighted_density_grid(points, weights, width=4, height=4, bbox=bbox)
    assert grid.sum() == pytest.approx(1.0)
