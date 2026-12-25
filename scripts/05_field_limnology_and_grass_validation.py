"""Within-season field limnology and 2022 wetland grass validation (Table S8 & Table S1).

Provides the partial Spearman correlation routine and summarizes the derived
quarterly CERN water-environment statistics (2014-2018) and 2022 six-zone
wetland grass cross-validation from data/derived/. Raw third-party field
datasets are available from NESDC (http://www.nesdc.org.cn) and the
Lake-Watershed Science SubCenter (http://lake.geodata.cn); see data/README.md.
"""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr


def partial_spearman(x: np.ndarray, y: np.ndarray, controls: np.ndarray) -> tuple:
    """Compute partial Spearman correlation between x and y controlling for matrix Z."""
    mask = np.isfinite(x) & np.isfinite(y) & np.all(np.isfinite(controls), axis=1)
    xr = rankdata(x[mask])
    yr = rankdata(y[mask])
    zr = np.column_stack([rankdata(controls[mask, j]) for j in range(controls.shape[1])])
    design = np.column_stack([np.ones(len(xr)), zr])
    rx = xr - design @ np.linalg.lstsq(design, xr, rcond=None)[0]
    ry = yr - design @ np.linalg.lstsq(design, yr, rcond=None)[0]
    return spearmanr(rx, ry)


def summarize_derived_field_tables(derived_dir: Path) -> None:
    cern = pd.read_csv(derived_dir / "cern_seasonal_limnology_summary.csv")
    print("=== CERN 2014-2018 Within-Season Summary (selected rows) ===")
    sub = cern[cern["Subset"].isin(["Summer_Jul", "Autumn_Oct", "Warm_LowTurb_SS_lt20", "Warm_HighTurb_SS_ge20"])]
    sub = sub[sub["Predictor"].isin(["TP_mg_L", "TN_mg_L", "SDD_m", "SS_mg_L", "Depth_m"])]
    print(sub.to_string(index=False))

    grass = pd.read_csv(derived_dir / "poyang_2022_grass_6zone_summary.csv")
    z6 = grass[grass["Zone"].astype(str).str.startswith("S")].copy()
    rho_raw, p_raw = spearmanr(z6["Autumn_2022_1112_VegArea_km2"], z6["S2_2022_Emerg_km2"])
    z6["gain_pct"] = 100.0 * (z6["Autumn_2022_1112_VegArea_km2"] - z6["Spring_2022_0411_VegArea_km2"]) / z6["Basin_Area_km2"]
    z6["emerg_pct"] = 100.0 * z6["S2_2022_Emerg_km2"] / z6["Basin_Area_km2"]
    rho_norm, p_norm = spearmanr(z6["gain_pct"], z6["emerg_pct"])
    print(f"\n2022 six-zone grass vs. emergent marsh: raw rho={rho_raw:+.3f} (p={p_raw:.4f}), norm rho={rho_norm:+.3f} (p={p_norm:.4f})")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    summarize_derived_field_tables(root / "data" / "derived")
