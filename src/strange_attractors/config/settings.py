import os

IMAGE_SIZE = int(os.environ.get("IMAGE_SIZE", 2000))
GIF_SIZE = int(os.environ.get("GIF_SIZE", 600))
N_STEPS = int(os.environ.get("N_STEPS", 300_000))
N_STEPS_ANIM = int(os.environ.get("N_STEPS_ANIM", 500_000))
N_FRAMES = int(os.environ.get("N_FRAMES", 48))
TRAIL_GAMMA = float(os.environ.get("TRAIL_GAMMA", 2.0))
TRAIL_LENGTH = int(os.environ.get("TRAIL_LENGTH", 10_000))
