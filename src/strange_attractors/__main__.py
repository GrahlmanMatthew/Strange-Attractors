import argparse
import logging
import sys
from pathlib import Path

from strange_attractors import __version__
from strange_attractors.palettes import PALETTES

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Strange attractor renderer")
    p.add_argument("--system", choices=["lorenz", "rossler"], default="lorenz")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--palette", choices=list(PALETTES), default="ember")
    p.add_argument("--output", type=Path, default=Path("output"))
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main() -> None:
    args = build_parser().parse_args()
    logger.info("Starting strange-attractors v%s", __version__)
    args.output.mkdir(parents=True, exist_ok=True)
    raise NotImplementedError("Render pipeline not yet implemented")


if __name__ == "__main__":
    sys.exit(main())
