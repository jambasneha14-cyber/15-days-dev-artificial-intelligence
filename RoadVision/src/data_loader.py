"""Map benchmark IDs to consecutive softmax positions."""

from pathlib import Path
import json
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
LABELS = json.loads((DATA / "class_names.json").read_text())
NAMES = list(LABELS.values())
FILE = DATA / "frames.npz"
MODEL = ROOT / "models/sign.keras"


def encode(label):
    return list(LABELS).index(str(int(label)))


def load():
    with np.load(FILE, allow_pickle=False) as archive:
        x, y, split = [archive[key] for key in ("x", "y", "split")]
    if (
        x.shape != (len(y), 32, 32, 3)
        or len(split) != len(y)
        or any(set(y[split == i]) != set(range(len(NAMES))) for i in range(3))
    ):
        raise ValueError("Invalid image cache. Re-run python prepare_data.py")
    return x, y, split
