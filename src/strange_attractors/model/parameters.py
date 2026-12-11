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
    params = run.params
    if isinstance(params, LorenzParams):
        params_dict = {"sigma": params.sigma, "rho": params.rho, "beta": params.beta}
    elif isinstance(params, RosslerParams):
        params_dict = {"a": params.a, "b": params.b, "c": params.c}
    else:
        raise ValueError(f"Unknown params type: {type(params)}")
    return {
        "system": run.system,
        "params": params_dict,
        "seed": run.seed,
        "n_steps": run.n_steps,
        "dt": run.dt,
        "rotation": list(run.rotation),
        "palette": run.palette,
    }


def run_from_dict(data: dict) -> AttractorRun:
    system = data["system"]
    if system == "lorenz":
        p = data["params"]
        params: LorenzParams | RosslerParams = LorenzParams(
            sigma=p["sigma"], rho=p["rho"], beta=p["beta"]
        )
    elif system == "rossler":
        p = data["params"]
        params = RosslerParams(a=p["a"], b=p["b"], c=p["c"])
    else:
        raise ValueError(f"Unknown system: {system!r}")
    return AttractorRun(
        system=system,
        params=params,
        seed=data["seed"],
        n_steps=data["n_steps"],
        dt=data["dt"],
        rotation=tuple(data["rotation"]),  # type: ignore[arg-type]
        palette=data["palette"],
    )
