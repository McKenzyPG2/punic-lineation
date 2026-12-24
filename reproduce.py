"""Audit the exploratory opening-pair statistics from saved out-of-fold predictions."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean
from zipfile import ZipFile

def read_predictions(path):
    if path.suffix.lower() == ".zip":
        with ZipFile(path) as archive:
            # Only read the prediction export. Never unpack the private archive.
            return json.loads(archive.read("pair_predictions.json"))
    return json.loads(path.read_text(encoding="utf-8"))

def summarise(d):
    cats = d["cats"]
    n = len(cats)
    if not n or len(set(cats)) != n:
        raise ValueError("Expected distinct monument identifiers")
    models = ("M2", "M3")
    arrays = [d[k] for k in ("cand1", "cand2", "y")] + [d["logp"][m] for m in models]
    if any(len(x) != n for x in arrays):
        raise ValueError("Inconsistent row counts")
    expected = dict.fromkeys(models, 0.0)
    gains = []
    observed = 0
    for i, cat in enumerate(cats):
        first, second = d["cand1"][i], d["cand2"][i]
        scores = {}
        for m in models:
            grid = d["logp"][m][i]
            width = len(grid)
            if not width or any(len(row) != width for row in grid):
                raise ValueError("Expected a square padded candidate grid")
            if not 0 <= d["y"][i] < width**2:
                raise ValueError("Invalid observed pair")
            a, b = divmod(d["y"][i], width)
            scores[m] = grid[a][b]
            if scores[m] is None or not math.isfinite(scores[m]):
                raise ValueError(f"Unscored observation for {cat}")
            if m == "M2":
                observed += first[a] == second[a][b]
            elif width != len(d["logp"]["M2"][i]):
                raise ValueError("Model grids disagree")
            mass = 0.0
            for j, row in enumerate(grid):
                for k, lp in enumerate(row):
                    if lp is None:
                        continue
                    if not math.isfinite(lp) or lp > 0:
                        raise ValueError("Invalid log probability")
                    prob = math.exp(lp)
                    mass += prob
                    if first[j] == second[j][k]:
                        expected[m] += prob
            # Stored natural log probabilities are rounded to four decimals.
            if abs(mass - 1) > 0.00006:
                raise ValueError(f"Unnormalised probabilities for {cat}")
        gains.append(scores["M3"] - scores["M2"])
    return dict(pairs=n, observed_equal=observed, expected_equal={k:round(v,2) for k,v in expected.items()},
                mean_gain_nats=round(mean(gains),3))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path, help="Local pair_predictions.json or source ZIP")
    args = parser.parse_args()
    print(json.dumps(summarise(read_predictions(args.predictions)), indent=2))
