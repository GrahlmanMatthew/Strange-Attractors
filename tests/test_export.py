"""Tests for strange_attractors.render.export (TDD cycle 7)."""

import json
from pathlib import Path

import numpy as np
from PIL import Image

from strange_attractors.model.parameters import AttractorRun, LorenzParams, run_from_dict
from strange_attractors.render.export import make_contact_sheet, save_gif, save_params, save_png


def _make_image(h: int = 4, w: int = 4, fill: int = 0) -> np.ndarray:
    img = np.zeros((h, w, 4), dtype=np.uint8)
    img[:, :, 0] = fill  # vary red channel so frames are distinct
    img[:, :, 3] = 255
    return img


def test_save_png_writes_correct_dimensions(tmp_path: Path):
    img = _make_image(8, 6)
    out = tmp_path / "test.png"
    save_png(img, out)
    assert out.exists()
    pil = Image.open(out)
    assert pil.size == (6, 8)  # PIL: (width, height)


def test_save_params_roundtrip(tmp_path: Path):
    run = AttractorRun(
        system="lorenz",
        params=LorenzParams(),
        seed=99,
        n_steps=1000,
        dt=0.005,
        rotation=(0.0, 0.0, 0.0),
        palette="ember",
    )
    out = tmp_path / "params.json"
    save_params(run, out)
    assert out.exists()
    data = json.loads(out.read_text())
    loaded = run_from_dict(data)
    assert loaded == run


def test_save_gif_writes_correct_frame_count(tmp_path: Path):
    # Frames must have distinct content so the GIF encoder keeps all frames
    frames = [_make_image(6, 6, fill=i * 50) for i in range(5)]
    out = tmp_path / "anim.gif"
    save_gif(frames, out, fps=10)
    assert out.exists()
    pil = Image.open(out)
    assert pil.n_frames == 5


def test_make_contact_sheet_shape():
    images = [_make_image(4, 4) for _ in range(6)]
    sheet = make_contact_sheet(images, n_cols=3, thumb_size=4)
    assert sheet.shape == (8, 12, 4)
    assert sheet.dtype == np.uint8
