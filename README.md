# Strange Attractors

[![CI](https://github.com/GrahlmanMatthew/Strange-Attractors/actions/workflows/ci.yml/badge.svg)](https://github.com/GrahlmanMatthew/Strange-Attractors/actions/workflows/ci.yml)
![GitHub release](https://img.shields.io/github/v/release/GrahlmanMatthew/Strange-Attractors)

| Lorenz (EMBER) | Rössler (VIOLET_FIRE) |
|:---:|:---:|
| ![Lorenz attractor rotating animation](output/lorenz_0042_anim.gif) | ![Rössler attractor rotating animation](output/rossler_0007_anim.gif) |

## How it works

A strange attractor is the shape a chaotic system traces out over time.
Lorenz and Rössler are described by simple differential equations — a velocity
field in 3D space. We integrate forward in time using 4th-order Runge-Kutta,
accumulate millions of trajectory points into a density grid, and map count
through a log scale and colour palette so faint wisps glow purple and dense
cores burn white. Each frame of the animation rotates the view through a full
360°, making the structure visible from every angle.

## Prerequisites

- Python 3.12
- [uv](https://docs.astral.sh/uv/)

## Installation and setup

```bash
git clone https://github.com/GrahlmanMatthew/Strange-Attractors.git
cd Strange-Attractors
uv venv
uv pip install -e ".[dev]"
```

Install the pre-commit hooks (run once after cloning):

```bash
pre-commit install
pre-commit install --hook-type commit-msg
```

> **Windows note:** if `uv venv` fails on an encrypted drive, use
> `py -3.12 -m venv .venv` instead, then activate with
> `.venv\Scripts\Activate.ps1` before running `python`.

## Usage

Render four stills (PNG + JSON sidecar each) for the Lorenz attractor:

```bash
python -m strange_attractors --system lorenz --seed 42 --output output/
```

Render a rotating GIF animation:

```bash
python -m strange_attractors --system lorenz --seed 42 --animate --output output/
```

Rössler attractor with the violet palette:

```bash
python -m strange_attractors --system rossler --palette violet_fire --seed 7 --animate --output output/
```

### All options

| Flag | Default | Description |
|---|---|---|
| `--system` | `lorenz` | `lorenz` or `rossler` |
| `--seed` | `0` | RNG seed for reproducibility |
| `--palette` | `ember` | `ember`, `violet_fire`, or `ocean_depth` |
| `--output` | `output/` | Directory for all output files |
| `--animate` | off | Render a rotating GIF instead of stills |
| `--n-frames` | `48` | Number of GIF frames |
| `--fps` | `12` | GIF frame rate |
| `--n-steps` | `300000` / `500000` | Integration steps (stills / animation) |
| `--size` | `2000` / `600` | Output pixel size (stills / animation) |

## Colour palettes

| Name | Description |
|---|---|
| `ember` | Black → deep purple → magenta → orange → yellow → white |
| `violet_fire` | Black → indigo → violet → hot pink → orange → white |
| `ocean_depth` | Black → midnight blue → teal → cyan → seafoam → white |

## Configuration

Override defaults with environment variables:

| Variable | Default | Description |
|---|---|---|
| `IMAGE_SIZE` | `2000` | Still output width and height in pixels |
| `GIF_SIZE` | `600` | Animation width and height in pixels |
| `N_STEPS` | `300000` | Integration steps for stills |
| `N_STEPS_ANIM` | `500000` | Integration steps for animation |
| `TRAIL_GAMMA` | `2.0` | Trail decay sharpness (higher = sharper head) |

## Running the tests

```bash
# Windows
.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate

ruff check . && ruff format --check .
pytest
```

---

© 2026 Matthew E. Grahlman. All rights reserved.
