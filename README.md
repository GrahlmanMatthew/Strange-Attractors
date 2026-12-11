# Strange Attractors

[![CI](https://github.com/GrahlmanMatthew/Strange-Attractors/actions/workflows/ci.yml/badge.svg)](https://github.com/GrahlmanMatthew/Strange-Attractors/actions/workflows/ci.yml)
![GitHub release](https://img.shields.io/github/v/release/GrahlmanMatthew/Strange-Attractors)

<!-- demo GIF goes here -->

## How it works

A strange attractor is the shape a chaotic system traces out over time.
Lorenz and Rössler are described by simple differential equations — a velocity
field in 3D space. We integrate forward in time using 4th-order Runge-Kutta,
accumulate millions of trajectory points into a density grid, and map count
through a log scale and colour palette so faint wisps glow purple and dense
cores burn white. Each frame of the animation advances a sliding window along
the trajectory while rotating the view, making the structure visible from
every angle.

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

## Usage

Render stills and an animation for the Lorenz attractor:

```bash
python -m strange_attractors --system lorenz --seed 42 --output output/
```

Render the Rössler attractor with a different palette:

```bash
python -m strange_attractors --system rossler --palette violet_fire --seed 7 --output output/
```

## Configuration

| Environment variable | Default | Description |
|---|---|---|
| `IMAGE_SIZE` | `2000` | Still output width and height in pixels |
| `GIF_SIZE` | `600` | Animation width and height in pixels |
| `N_STEPS` | `300000` | Integration steps for stills |
| `N_STEPS_ANIM` | `500000` | Integration steps for animation |
| `TRAIL_GAMMA` | `2.0` | Trail decay sharpness (higher = sharper head) |

## Running the tests

```bash
source .venv/bin/activate
ruff check . && ruff format --check .
pytest
```

---

© 2026 Matthew E. Grahlman. All rights reserved.
