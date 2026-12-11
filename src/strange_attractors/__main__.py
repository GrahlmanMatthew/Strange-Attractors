import argparse
import logging
import math
import sys
from pathlib import Path

import numpy as np

from strange_attractors import __version__
from strange_attractors.config.constants import (
    DEFAULT_GAMMA,
    DEFAULT_TRAIL_GAMMA,
    DT_LORENZ,
    DT_ROSSLER,
)
from strange_attractors.config.settings import GIF_SIZE, IMAGE_SIZE, N_FRAMES, N_STEPS, N_STEPS_ANIM
from strange_attractors.model.attractor_3d import integrate_3d
from strange_attractors.model.parameters import AttractorRun, LorenzParams, RosslerParams
from strange_attractors.palettes import PALETTES
from strange_attractors.render.colorize import apply_palette, log_scale
from strange_attractors.render.density import (
    build_weighted_density_grid,
    compute_bounding_box,
    compute_trail_weights,
)
from strange_attractors.render.export import save_gif, save_params, save_png
from strange_attractors.render.project import project_3d_to_2d

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger(__name__)

_ROTATIONS = [
    (0.3, 0.0, 0.0),
    (0.3, 1.0, 0.0),
    (0.3, 2.1, 0.0),
    (0.3, 3.5, 0.0),
]


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Strange attractor renderer")
    p.add_argument("--system", choices=["lorenz", "rossler"], default="lorenz")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--palette", choices=list(PALETTES), default="ember")
    p.add_argument("--output", type=Path, default=Path("output"))
    p.add_argument("--n-steps", type=int, default=None, dest="n_steps")
    p.add_argument("--size", type=int, default=None)
    p.add_argument("--animate", action="store_true", help="render a rotating GIF instead of stills")
    p.add_argument("--n-frames", type=int, default=N_FRAMES, dest="n_frames")
    p.add_argument("--fps", type=int, default=12)
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def render_still(
    trajectory: np.ndarray,
    rotation: tuple[float, float, float],
    palette_name: str,
    size: int,
) -> np.ndarray:
    from PIL import Image

    rx, ry, rz = rotation
    pts2d = project_3d_to_2d(trajectory, rx=rx, ry=ry, rz=rz)
    bbox = compute_bounding_box(pts2d)
    weights = compute_trail_weights(len(pts2d), trail_gamma=DEFAULT_TRAIL_GAMMA)
    render_size = size * 2
    grid = build_weighted_density_grid(pts2d, weights, render_size, render_size, bbox)
    brightness = log_scale(grid, gamma=DEFAULT_GAMMA)
    image_large = apply_palette(brightness, PALETTES[palette_name])
    pil = Image.fromarray(image_large, mode="RGBA").resize((size, size), Image.LANCZOS)
    return np.array(pil)


def main() -> None:
    args = build_parser().parse_args()
    logger.info("Starting strange-attractors v%s", __version__)
    args.output.mkdir(parents=True, exist_ok=True)

    params = LorenzParams() if args.system == "lorenz" else RosslerParams()
    dt = DT_LORENZ if args.system == "lorenz" else DT_ROSSLER

    if args.animate:
        n_steps = args.n_steps if args.n_steps is not None else N_STEPS_ANIM
        size = args.size if args.size is not None else GIF_SIZE
        logger.info("Integrating %s attractor (%d steps) for animation", args.system, n_steps)
        trajectory = integrate_3d(args.system, params, n_steps=n_steps, dt=dt, seed=args.seed)
        frames = []
        for i in range(args.n_frames):
            angle = 2 * math.pi * i / args.n_frames
            rotation = (0.3, angle, 0.0)
            logger.info("Rendering frame %d/%d (ry=%.3f)", i + 1, args.n_frames, angle)
            frame = render_still(trajectory, rotation, args.palette, size)
            frames.append(frame)
        stem = f"{args.system}_{args.seed:04d}_anim"
        out_path = args.output / f"{stem}.gif"
        save_gif(frames, out_path, fps=args.fps)
        logger.info("Saved %s", out_path)
    else:
        n_steps = args.n_steps if args.n_steps is not None else N_STEPS
        size = args.size if args.size is not None else IMAGE_SIZE
        logger.info("Integrating %s attractor (%d steps)", args.system, n_steps)
        trajectory = integrate_3d(args.system, params, n_steps=n_steps, dt=dt, seed=args.seed)
        for i, rotation in enumerate(_ROTATIONS):
            stem = f"{args.system}_{args.seed:04d}_{i:02d}"
            logger.info("Rendering still %d/4 rotation=(%.2f, %.2f, %.2f)", i + 1, *rotation)
            image = render_still(trajectory, rotation, args.palette, size)
            run = AttractorRun(
                system=args.system,
                params=params,
                seed=args.seed,
                n_steps=n_steps,
                dt=dt,
                rotation=rotation,
                palette=args.palette,
            )
            save_png(image, args.output / f"{stem}.png")
            save_params(run, args.output / f"{stem}.json")
            logger.info("Saved %s.png + %s.json", stem, stem)

    logger.info("Done. Output in %s", args.output)


if __name__ == "__main__":
    sys.exit(main())
