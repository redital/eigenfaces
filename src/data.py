"""M1: caricamento, preprocessing e split di Extended Yale B (cropped)."""
import re
from pathlib import Path

import kagglehub
import numpy as np
from PIL import Image

DATASET = "jensdhondt/extendedyaleb-cropped-full"
# Esempio di nome atteso: yaleB11_P00A+035E-20 (solo posa frontale P00, niente Ambient)
NAME = re.compile(r"(yaleB\d+)_P00A([+-]\d+)E([+-]\d+)$")
EXTENSIONS = {".pgm", ".png", ".jpg", ".jpeg"}
SIZE = (84, 96)  # (larghezza, altezza)


def download():
    """Scarica il dataset da Kaggle (poi usa la cache) e restituisce la cartella."""
    path = kagglehub.dataset_download(DATASET)
    print("Path to dataset files:", path)
    return path


def load(root=None, size=SIZE):
    """Restituisce X (pixel x immagini), soggetti e angoli della luce."""
    root = Path(root or download())
    files = sorted(p for p in root.rglob("*") if p.suffix.lower() in EXTENSIONS)
    images, subjects, angles = [], [], []
    for path in files:
        m = NAME.match(path.stem)
        if not m:
            continue
        with Image.open(path) as im:
            small = im.convert("L").resize(size, Image.Resampling.BILINEAR)
        images.append(np.asarray(small, dtype=np.float64).ravel() / 255.0)
        subjects.append(m[1])
        angles.append((int(m[2]), int(m[3])))
    if not images:
        examples = [p.name for p in files[:5]]
        raise FileNotFoundError(f"Nessuna immagine frontale in {root}. Esempi: {examples}")
    return np.column_stack(images), np.array(subjects), np.array(angles)


def split(subjects, fractions=(0.5, 0.2, 0.3), seed=0):
    """Indici train/validation/test, stratificati per soggetto."""
    rng = np.random.default_rng(seed)
    parts = ([], [], [])
    for s in np.unique(subjects):
        idx = rng.permutation(np.flatnonzero(subjects == s))
        a = round(fractions[0] * len(idx))
        b = a + round(fractions[1] * len(idx))
        for part, chunk in zip(parts, (idx[:a], idx[a:b], idx[b:])):
            part.extend(chunk)
    return tuple(np.sort(p) for p in parts)


if __name__ == "__main__":
    X, subjects, _ = load()
    train, val, test = split(subjects)
    print(f"X: {X.shape}, soggetti: {len(np.unique(subjects))}")
    print(f"train {len(train)}, validation {len(val)}, test {len(test)}")
