from __future__ import annotations

import json
import math
from pathlib import Path

import imageio
import numpy as np
from PIL import Image

from strange_attractors.model.parameters import AttractorRun, run_to_dict


def save_png(image: np.ndarray, path: Path) -> None:
    Image.fromarray(image, mode="RGBA").save(path)


def save_params(run: AttractorRun, path: Path) -> None:
    path.write_text(json.dumps(run_to_dict(run), indent=2))


def save_gif(frames: list[np.ndarray], path: Path, fps: int = 12) -> None:
    # imageio mimsave expects RGB frames; GIF does not support alpha natively
    rgb_frames = [f[:, :, :3] for f in frames]
    imageio.mimsave(str(path), rgb_frames, fps=fps, loop=0)


def make_contact_sheet(
    images: list[np.ndarray],
    n_cols: int = 3,
    thumb_size: int = 400,
) -> np.ndarray:
    n_rows = math.ceil(len(images) / n_cols)
    sheet = np.zeros((n_rows * thumb_size, n_cols * thumb_size, 4), dtype=np.uint8)
    for idx, img in enumerate(images):
        row = idx // n_cols
        col = idx % n_cols
        thumb = np.array(
            Image.fromarray(img, mode="RGBA").resize((thumb_size, thumb_size), Image.LANCZOS)
        )
        r0, r1 = row * thumb_size, (row + 1) * thumb_size
        c0, c1 = col * thumb_size, (col + 1) * thumb_size
        sheet[r0:r1, c0:c1] = thumb
    return sheet
