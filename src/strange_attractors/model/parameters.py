from __future__ import annotations

from dataclasses import dataclass


@dataclass
class LorenzParams:
    sigma: float = 10.0
    rho: float = 28.0
    beta: float = 8 / 3


@dataclass
class RosslerParams:
    a: float = 0.1
    b: float = 0.1
    c: float = 14.0


@dataclass
class AttractorRun:
    system: str
    params: LorenzParams | RosslerParams
    seed: int
    n_steps: int
    dt: float
    rotation: tuple[float, float, float]
    palette: str


def run_to_dict(run: AttractorRun) -> dict:
    raise NotImplementedError


def run_from_dict(data: dict) -> AttractorRun:
    raise NotImplementedError
