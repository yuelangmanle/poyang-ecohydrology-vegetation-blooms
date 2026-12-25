"""Cross-lake regime contrast (East Dongting & Lake Taihu) and Sentinel-3 OLCI SS620.

Applies identical physical thresholds (MNDWI > 0.05, FAI > 0.02, VV = -13.5 dB,
sigma_FAI = 0.025) and 60 m inward shoreline buffering across four East Dongting
regimes (20 m grid) and three Lake Taihu Microcystis outbreaks (30 m grid),
paired with same-day Sentinel-3 OLCI 620 nm phycocyanin spectral shape (SS620).
"""

from pathlib import Path
import numpy as np
import pandas as pd


def compute_olci_ss620(rw_560: np.ndarray, rw_620: np.ndarray, rw_665: np.ndarray) -> np.ndarray:
    """Compute Sentinel-3 OLCI 620 nm phycocyanin spectral shape (Wynne et al., 2008).

    Negative values (SS620 < 0) indicate the 620 nm phycocyanin absorption trough
    characteristic of cyanobacteria.
    """
    return rw_620 - rw_560 - (rw_665 - rw_560) * ((620.0 - 560.0) / (665.0 - 560.0))


def summarize_cross_lake(derived_dir: Path) -> None:
    dt = pd.read_csv(derived_dir / "dongting_4yr_regime_summary.csv")
    th = pd.read_csv(derived_dir / "taihu_3yr_erosion_olci_summary.csv")
    py = pd.read_csv(derived_dir / "poyang_olci_ndti_audit.csv")

    print("=== East Dongting Lake 4-Year Hydrological Contrast ===")
    print(dt[["Year", "Regime", "S2_Date", "Water_0m_km2", "Class2_0m_km2",
              "Class3_0m_km2", "Class3_60m_km2", "Class3_Drop60_pct"]].to_string(index=False))

    print("\n=== Lake Taihu 3-Year Buffering & Same-Day OLCI SS620 ===")
    print(th[["Year", "S2_Date", "MainWater_0m_km2", "Class3_0m_km2",
              "Class3_60m_km2", "Class3_Ret60_pct", "Class3_Med_NDTI",
              "OLCI_C3_n", "OLCI_C3_SS620_neg_pct"]].to_string(index=False))

    pooled_ret = 100.0 * th["Class3_60m_km2"].sum() / th["Class3_0m_km2"].sum()
    print(f"Lake Taihu 3-year pooled 60 m retention: {pooled_ret:.1f}%")

    print("\n=== Poyang Lake Multi-Year Offshore Optical & OLCI Diagnostics ===")
    print(py[["Year", "S2_Date", "Off80m_km2", "Off80m_Med_NDTI",
              "Off80m_Pct_NDTI_lt_m020", "Off80m_Calm_Med_VV_dB",
              "OLCI_Off80_n", "OLCI_Off80_SS620_neg_pct"]].to_string(index=False))


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    summarize_cross_lake(root / "data" / "derived")
