from __future__ import annotations

from pathlib import Path

import numpy as np

from strange_attractors.model.parameters import AttractorRun


def save_png(image: np.ndarray, path: Path) -> None:
    raise NotImplementedError


def save_params(run: AttractorRun, path: Path) -> None:
    raise NotImplementedError


def save_gif(frames: list[np.ndarray], path: Path, fps: int = 12) -> None:
    raise NotImplementedError


def make_contact_sheet(
    images: list[np.ndarray],
    n_cols: int = 3,
    thumb_size: int = 400,
) -> np.ndarray:
    raise NotImplementedError
