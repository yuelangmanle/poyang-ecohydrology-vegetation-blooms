"""Blind dual-rater visual audit evaluation (Table S4 & Figure S2).

Computes two-class (water vs. non-water), three-class (water, macrophytes,
pelagic bloom), and four-class inter-rater agreement, Cohen's kappa with
bootstrap 95% confidence intervals, and stratum-level consensus breakdowns
directly from data/derived/blind_audit_144site_consensus.csv.
"""

from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import cohen_kappa_score


def map_3class(arr: np.ndarray) -> np.ndarray:
    """Merge C1 (emergent marsh) and C2 (shallow/floating vegetation) into macrophyte class."""
    out = arr.copy()
    out[out == 2] = 1
    out[out == 3] = 2
    return out


def map_2class(arr: np.ndarray) -> np.ndarray:
    """Map C0 (water) vs. non-water (C1, C2, C3)."""
    return (arr > 0).astype(int)


def bootstrap_kappa(a: np.ndarray, b: np.ndarray, n_boot: int = 2000, seed: int = 42) -> tuple:
    rng = np.random.default_rng(seed)
    n = len(a)
    k0 = float(cohen_kappa_score(a, b))
    ks = []
    for _ in range(n_boot):
        idx = rng.integers(0, n, size=n)
        if len(np.unique(a[idx])) > 1 and len(np.unique(b[idx])) > 1:
            ks.append(cohen_kappa_score(a[idx], b[idx]))
    lo, hi = np.percentile(ks, [2.5, 97.5])
    return k0, float(lo), float(hi)


def run_blind_audit_stats(csv_path: Path) -> None:
    df = pd.read_csv(csv_path)
    ra = df["rater_a_cls"].to_numpy(dtype=int)
    rb = df["rater_b_cls"].to_numpy(dtype=int)

    print(f"=== Blind Dual-Rater Audit Summary (N = {len(df)} sites) ===")
    for name, fn in [("2-class (Water vs Non-water)", map_2class),
                     ("3-class (Water / Macrophyte / Bloom)", map_3class),
                     ("4-class (C0 / C1 / C2 / C3)", lambda x: x)]:
        a, b = fn(ra), fn(rb)
        oa = 100.0 * np.mean(a == b)
        k, lo, hi = bootstrap_kappa(a, b)
        print(f"{name:38s}: OA = {oa:5.1f}%, kappa = {k:.3f} (95% CI [{lo:.3f}, {hi:.3f}])")

    print("\n=== Stratum Breakdown (3-class consensus: Water / Macrophyte / Bloom) ===")
    df["ra3"] = map_3class(ra)
    df["rb3"] = map_3class(rb)
    for strat, sub in df.groupby("stratum", sort=True):
        agree3 = sub[sub["ra3"] == sub["rb3"]]
        c_wat = int((agree3["ra3"] == 0).sum())
        c_mac = int((agree3["ra3"] == 1).sum())
        c_blm = int((agree3["ra3"] == 2).sum())
        agree4 = sub[sub["rater_a_cls"] == sub["rater_b_cls"]]
        print(
            f"{strat:26s} (n={len(sub):2d}) | 4-cls OA={100*len(agree4)/len(sub):5.1f}% | "
            f"3-cls OA={100*len(agree3)/len(sub):5.1f}% (n={len(agree3):2d}: "
            f"Wat={c_wat}, Mac={c_mac}, Blm={c_blm})"
        )


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    run_blind_audit_stats(root / "data" / "derived" / "blind_audit_144site_consensus.csv")
