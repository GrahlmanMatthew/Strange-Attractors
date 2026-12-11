"""Smoke test for the CLI entry point (TDD cycles 8-9)."""

import subprocess
import sys
from pathlib import Path

from PIL import Image


def test_animate_creates_gif(tmp_path: Path):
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
            "--n-frames",
            "4",
            "--animate",
            "--output",
            str(tmp_path),
        ],
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, f"stderr: {result.stderr}"
    gifs = list(tmp_path.glob("*.gif"))
    assert len(gifs) == 1, "expected exactly one GIF"
    pil = Image.open(gifs[0])
    assert pil.n_frames == 4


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
