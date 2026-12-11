"""Tests for strange_attractors.palettes (TDD cycle 1)."""

from strange_attractors.palettes import EMBER, PALETTES, interpolate_palette


def test_interpolate_at_zero_returns_black():
    assert interpolate_palette(EMBER, 0.0) == (0, 0, 0)


def test_interpolate_at_one_returns_white():
    assert interpolate_palette(EMBER, 1.0) == (255, 255, 255)


def test_interpolate_at_midpoint_is_between_stops():
    result = interpolate_palette(EMBER, 0.5)
    assert result != (0, 0, 0)
    assert result != (255, 255, 255)
    assert all(0 <= c <= 255 for c in result)


def test_all_named_palettes_have_valid_stops():
    for name, palette in PALETTES.items():
        ts = [t for t, _ in palette.stops]
        assert ts[0] == 0.0, f"{name}: first stop must be 0.0"
        assert ts[-1] == 1.0, f"{name}: last stop must be 1.0"
        assert ts == sorted(ts), f"{name}: stops must be strictly increasing"
        assert len(ts) == len(set(ts)), f"{name}: stop positions must be unique"
