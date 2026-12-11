"""Smoke test for the CLI entry point (TDD cycle 8)."""

import subprocess
import sys
from pathlib import Path


def test_single_render_creates_png_and_json(tmp_path: Path):
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "strange_attractors",
            "--system",
            "lorenz",
            "--seed",
            "0",
            "--n-steps",
            "2000",
            "--size",
            "32",
            "--output",
            str(tmp_path),
        ],
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, f"stderr: {result.stderr}"
    pngs = list(tmp_path.glob("*.png"))
    jsons = list(tmp_path.glob("*.json"))
    assert len(pngs) >= 1, "expected at least one PNG"
    assert len(jsons) >= 1, "expected at least one JSON sidecar"
