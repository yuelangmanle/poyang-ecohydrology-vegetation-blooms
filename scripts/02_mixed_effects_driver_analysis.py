"""REML linear mixed-effects driver analysis for Poyang Lake (Table 2 & Table S3).

Reproduces all primary mixed-effects models, Benjamini-Hochberg FDR adjustments,
leave-2022-out sensitivity, fixed-basin percentage checks, log(1 + Area) models,
between-year vs. within-year decompositions, day-of-year (DOY) controls, and
full-lake annual Spearman correlations directly from data/derived/.
"""

from pathlib import Path
import warnings
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import spearmanr, t as tdist

warnings.filterwarnings("ignore")

STATIC_ZONE_KM2 = {
    "S1": 465.68,
    "S2": 847.54,
    "S3": 757.56,
    "S4": 1344.14,
    "S5": 785.93,
    "S6": 719.50,
}

PREDICTORS = [
    ("Zone_Water_Frac", "Zone", 34),
    ("Isolation_Ratio_pct", "Zone", 34),
    ("Median_NDTI_Iso", "Zone", 34),
    ("JJAS_HotDays35C", "Year", 6),
    ("JJAS_Precip_mm", "Year", 6),
    ("JJAS_Wind_ms", "Year", 6),
]


def bh_fdr(pvals: np.ndarray) -> np.ndarray:
    """Compute Benjamini-Hochberg false discovery rate q-values."""
    p = np.asarray(pvals, dtype=float)
    n = len(p)
    order = np.argsort(p)
    ranked = p[order]
    q = np.empty(n, dtype=float)
    prev = 1.0
    for i in range(n - 1, -1, -1):
        val = min(prev, ranked[i] * n / (i + 1))
        q[order[i]] = val
        prev = val
    return q


def run_driver_models(cube_path: Path, annual_path: Path) -> None:
    df = pd.read_csv(cube_path)
    df = df[df["Year"] != 2024].copy()  # Exclude 8-day lagged 2024 drawdown test
    df["Zone_Code"] = df["Zone"].astype(str).str[:2]
    df["Static_Zone_km2"] = df["Zone_Code"].map(STATIC_ZONE_KM2)
    df["Zone_Water_Frac"] = 100.0 * df["Water_km2"] / df["Static_Zone_km2"]
    df["FixedBasin_pct"] = 100.0 * df["Class2_FloatVeg_km2"] / df["Static_Zone_km2"]
    df["Log_Area"] = np.log1p(df["Class2_FloatVeg_km2"])
    df["DOY"] = pd.to_datetime(df["Primary_Date"]).dt.dayofyear

    # 1. Primary REML models (Table 2)
    rows = []
    for col, level, dof in PREDICTORS:
        d = df.copy()
        d["x"] = (d[col] - d[col].mean()) / d[col].std(ddof=0)
        fit = smf.mixedlm("Class2_FloatVeg_km2 ~ x + C(Zone)", d, groups=d["Year"]).fit(reml=True)
        b, se = float(fit.params["x"]), float(fit.bse["x"])
        p = float(2 * tdist.sf(abs(b / se), dof))
        tc = float(tdist.ppf(0.975, dof))

        # Leave-2022-out sensitivity
        d22 = df[df["Year"] != 2022].copy()
        d22["x"] = (d22[col] - d22[col].mean()) / d22[col].std(ddof=0)
        dof22 = 29 if level == "Zone" else 5
        fit22 = smf.mixedlm("Class2_FloatVeg_km2 ~ x + C(Zone)", d22, groups=d22["Year"]).fit(reml=True)
        b22, se22 = float(fit22.params["x"]), float(fit22.bse["x"])
        p22 = float(2 * tdist.sf(abs(b22 / se22), dof22))

        # Fixed-basin % cover
        fit_fb = smf.mixedlm("FixedBasin_pct ~ x + C(Zone)", d, groups=d["Year"]).fit(reml=True)
        bfb, sefb = float(fit_fb.params["x"]), float(fit_fb.bse["x"])
        pfb = float(2 * tdist.sf(abs(bfb / sefb), dof))

        rows.append({
            "Predictor": col,
            "Level_df": f"{level} ({dof})",
            "Beta": b,
            "CI_lo": b - tc * se,
            "CI_hi": b + tc * se,
            "p_raw": p,
            "Drop2022_Beta": b22,
            "Drop2022_p": p22,
            "FixedBasin_Beta": bfb,
            "FixedBasin_p": pfb,
        })

    tab2 = pd.DataFrame(rows)
    tab2["FDR_q"] = bh_fdr(tab2["p_raw"].values)
    print("=== Table 2: Primary REML Mixed-Effects Models (N = 48 zone-years) ===")
    for r in tab2.itertuples():
        print(
            f"{r.Predictor:22s} | {r.Level_df:10s} | beta={r.Beta:+5.2f} "
            f"[{r.CI_lo:+5.2f}, {r.CI_hi:+5.2f}] | q={r.FDR_q:.4g} | "
            f"drop22={r.Drop2022_Beta:+5.2f} (p={r.Drop2022_p:.4g}) | "
            f"fix%={r.FixedBasin_Beta:+5.2f} (p={r.FixedBasin_p:.4g})"
        )

    # 2. Between-year vs. within-year centering, DOY controls, and log(1+Area) (Table S3)
    print("\n=== Table S3: Robustness Checks ===")
    for col in ["Zone_Water_Frac", "Isolation_Ratio_pct"]:
        d = df.copy()
        d["z"] = (d[col] - d[col].mean()) / d[col].std(ddof=0)
        d["z_between"] = d.groupby("Year")["z"].transform("mean")
        d["z_within"] = d["z"] - d["z_between"]
        m_bw = smf.mixedlm("Class2_FloatVeg_km2 ~ z_between + z_within + C(Zone)", d, groups=d["Year"]).fit(reml=True)
        bb, seb = float(m_bw.params["z_between"]), float(m_bw.bse["z_between"])
        bw, sew = float(m_bw.params["z_within"]), float(m_bw.bse["z_within"])
        pb = float(2 * tdist.sf(abs(bb / seb), 6))
        pw = float(2 * tdist.sf(abs(bw / sew), 33))
        print(f"Centering ({col}): beta_between={bb:+.2f} (p={pb:.4f}), beta_within={bw:+.2f} (p={pw:.4f})")

        d["doy_z"] = (d["DOY"] - d["DOY"].mean()) / d["DOY"].std(ddof=0)
        m_doy = smf.mixedlm("Class2_FloatVeg_km2 ~ z + doy_z + C(Zone)", d, groups=d["Year"]).fit(reml=True)
        bd, sed = float(m_doy.params["z"]), float(m_doy.bse["z"])
        pd_x = float(2 * tdist.sf(abs(bd / sed), 33))
        pd_doy = float(2 * tdist.sf(abs(m_doy.params["doy_z"] / m_doy.bse["doy_z"]), 5))
        print(f"DOY control ({col}): beta={bd:+.2f} (p={pd_x:.4g}), DOY p={pd_doy:.3f}")

        m_log = smf.mixedlm("Log_Area ~ z + C(Zone)", d, groups=d["Year"]).fit(reml=True)
        bl, sel = float(m_log.params["z"]), float(m_log.bse["z"])
        pl = float(2 * tdist.sf(abs(bl / sel), 34))
        re_var = float(m_log.cov_re.iloc[0, 0])
        print(f"Log(1+Area) ({col}): beta={bl:+.2f} (p={pl:.4g}), RE_var={re_var:.4f}")

    # Joint Isolation + Heatwaves
    d = df.copy()
    d["iso_z"] = (d["Isolation_Ratio_pct"] - d["Isolation_Ratio_pct"].mean()) / d["Isolation_Ratio_pct"].std(ddof=0)
    d["hot_z"] = (d["JJAS_HotDays35C"] - d["JJAS_HotDays35C"].mean()) / d["JJAS_HotDays35C"].std(ddof=0)
    m_joint = smf.mixedlm("Class2_FloatVeg_km2 ~ iso_z + hot_z + C(Zone)", d, groups=d["Year"]).fit(reml=True)
    pi = float(2 * tdist.sf(abs(m_joint.params["iso_z"] / m_joint.bse["iso_z"]), 33))
    ph = float(2 * tdist.sf(abs(m_joint.params["hot_z"] / m_joint.bse["hot_z"]), 5))
    print(f"Joint Iso + HotDays (N=48): beta_iso={m_joint.params['iso_z']:+.2f} (p={pi:.4f}), beta_hot={m_joint.params['hot_z']:+.2f} (p={ph:.4f})")

    # 3. Full-lake annual Spearman correlations (N = 8 synchronized years)
    ann = pd.read_csv(annual_path)
    ann = ann[ann["Year"] != 2024].copy()
    print("\n=== Full-Lake Annual Spearman Correlations (N = 8 synchronized years) ===")
    for col in ["FullLake_Water_km2", "FullLake_Isolation_pct", "JJAS_HotDays35C", "JJAS_Precip_mm"]:
        rho, pval = spearmanr(ann[col], ann["FullLake_Class2_km2"])
        print(f"{col:24s} vs Class2_km2: rho={rho:+.3f}, p={pval:.5f}")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    run_driver_models(
        root / "data" / "derived" / "poyang_9yr_6zone_summary.csv",
        root / "data" / "derived" / "poyang_9yr_fulllake_annual.csv",
    )
