"""Tests for strange_attractors.render.project (TDD cycle 6)."""

import numpy as np
import pytest

from strange_attractors.render.project import project_3d_to_2d, rotation_matrix


def test_rotation_matrix_zero_angles_is_identity():
    R = rotation_matrix(0.0, 0.0, 0.0)
    np.testing.assert_allclose(R, np.eye(3), atol=1e-12)


def test_project_zero_rotation_keeps_xy():
    points = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    result = project_3d_to_2d(points, rx=0.0, ry=0.0, rz=0.0)
    np.testing.assert_allclose(result[:, 0], points[:, 0], atol=1e-12)
    np.testing.assert_allclose(result[:, 1], points[:, 1], atol=1e-12)


def test_project_preserves_shape():
    points = np.random.default_rng(0).standard_normal((100, 3))
    result = project_3d_to_2d(points)
    assert result.shape == (100, 2)


def test_rotation_ry_quarter_turn_maps_x_axis_into_screen():
    # Rotating by ry=pi/2 maps (1, 0, 0) → (0, 0, -1) in Rz·Ry·Rx convention.
    # After projection (drop z), the 2D point should be near (0, 0).
    points = np.array([[1.0, 0.0, 0.0]])
    result = project_3d_to_2d(points, rx=0.0, ry=np.pi / 2, rz=0.0)
    assert result.shape == (1, 2)
    assert abs(result[0, 0]) == pytest.approx(0.0, abs=1e-10)
