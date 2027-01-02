"""Read official archives in place and group sequences before validation."""

from zipfile import ZipFile
from urllib.request import urlretrieve
from io import BytesIO
import csv, random
from src.data_loader import DATA, LABELS, FILE, encode
from pathlib import Path
import numpy as np
from src.preprocessing import read, resize

URL = "https://sid.erda.dk/public/archives/daaeac0d7ce1152aea9b61d9f1e19370/"


def archive(part):
    path = DATA / "raw" / f"GTSRB_Final_{part}.zip"
    path.parent.mkdir(exist_ok=True)
    if not path.exists():
        tmp = path.with_suffix(".part")
        urlretrieve(URL + path.name, tmp)
        with ZipFile(tmp) as z:
            if z.testzip():
                raise ValueError("Corrupt archive")
        tmp.replace(path)
    return ZipFile(path)


def prepare():
    rng = random.Random(42)
    frames = []

    def add(z, path, label, split):
        frames.append((resize(read(BytesIO(z.read(path)))), encode(label), split))

    with archive("Training_Images") as z:
        for label in LABELS:
            paths = sorted(
                p
                for p in z.namelist()
                if p.endswith(".ppm") and Path(p).parent.name == label.zfill(5)
            )
            groups = sorted({Path(p).stem.split("_")[0] for p in paths})
            rng.shuffle(groups)
            valid = set(groups[: max(1, round(len(groups) * 0.2))])
            for p in paths:
                add(z, p, label, int(Path(p).stem.split("_")[0] in valid))
    with archive("Test_GT") as z:
        name = next(p for p in z.namelist() if p.endswith(".csv"))
        rows = csv.DictReader(
            z.read(name).decode("utf-8-sig").splitlines(), delimiter=";"
        )
        labels = {row["Filename"]: row["ClassId"] for row in rows}
    with archive("Test_Images") as z:
        for p in sorted(z.namelist()):
            if p.endswith(".ppm"):
                label = labels[Path(p).name]
                if label in LABELS:
                    add(z, p, label, 2)
    x, y, s = map(np.asarray, zip(*frames))
    for i in range(3):
        counts = np.bincount(y[s == i], minlength=len(LABELS))
        if not counts.all():
            raise ValueError("Missing classes in archive")
        print(i, counts)
    np.savez_compressed(FILE, x=x, y=y, split=s)


if __name__ == "__main__":
    prepare()
