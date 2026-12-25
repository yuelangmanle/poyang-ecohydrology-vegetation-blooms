"""Nine-year dual-sensor partitioning and hydrological isolation for Poyang Lake.

Implements the core radiometric harmonization, cloud masking, optical index
calculation, optical-radar surface partitioning, inward shoreline buffering,
and North-Channel-anchored hydrological isolation routines used on the unified
40 m UTM 50N Poyang Lake grid (2017-2025), and prints the derived full-lake
annual summary from data/derived/.

Thresholds follow Section 2.2 of the manuscript:
  - Inundated water mask: MNDWI > 0.05
  - Elevated near-infrared canopy signal: FAI > 0.02
  - Class 1 (Emergent marsh): VV >= -13.5 dB
  - Class 2 (Persistent shallow vegetation): VV < -13.5 dB and sigma_FAI <= 0.025
  - Class 3 (Ephemeral bloom candidates): VV < -13.5 dB and sigma_FAI > 0.025
  - Hydrological isolation: four-connected open-water component anchored to
    Sector S1 (Yangtze-connected North Channel).
"""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy.ndimage import binary_dilation, binary_erosion, label

# Unified 40 m Poyang Lake bounding box (UTM Zone 50N, EPSG:32650)
POYANG_BBOX_WGS84 = (115.75, 28.33, 116.95, 29.82)
GRID_RES_M = 40.0
SCL_MASK_CLASSES = (0, 1, 2, 3, 8, 9, 10, 11)

# Six contiguous hydro-geomorphic sectors (lat/lon bounds inside 2020 peak flood)
SECTORS = [
    ("S1", "North Channel"),
    ("S2", "Central Main Lake"),
    ("S3", "Wucheng West"),
    ("S4", "Nanjishan Tail"),
    ("S5", "Southeast Bay"),
    ("S6", "Junshan South"),
]

# Synchronized annual primary Sentinel-2 dates (2017-2025)
PRIMARY_DATES = {
    2017: "2017-08-28",
    2018: "2018-10-07",
    2019: "2019-09-29",
    2020: "2020-09-03",
    2021: "2021-09-16",
    2022: "2022-09-16",
    2023: "2023-09-18",
    2024: "2024-09-05",  # 8-day radar lag drawdown test (excluded from driver models)
    2025: "2025-09-07",
}


def harmonize_s2_reflectance(dn: np.ndarray, acquisition_year: int) -> np.ndarray:
    """Apply ESA Processing Baseline 04.00 radiometric offset harmonization."""
    arr = dn.astype(np.float32)
    if acquisition_year >= 2022:
        arr = np.maximum(arr - 1000.0, 0.0)
    return arr / 10000.0


def build_cloud_mask(scl: np.ndarray) -> np.ndarray:
    """Return boolean valid-pixel mask excluding clouds, shadows, and saturated pixels."""
    invalid = np.isin(scl, SCL_MASK_CLASSES)
    invalid = binary_dilation(invalid, iterations=1)
    return ~invalid


def compute_optical_indices(b03: np.ndarray, b04: np.ndarray, b05: np.ndarray,
                            b08: np.ndarray, b11: np.ndarray) -> dict:
    """Compute MNDWI, FAI, NDTI, and NDCI from harmonized Sentinel-2 reflectance."""
    eps = 1e-6
    mndwi = (b03 - b11) / (b03 + b11 + eps)
    fai_base = b04 + (b11 - b04) * ((842.0 - 665.0) / (1610.0 - 665.0))
    fai = b08 - fai_base
    ndti = (b04 - b03) / (b04 + b03 + eps)
    ndci = (b05 - b04) / (b05 + b04 + eps)
    return {"MNDWI": mndwi, "FAI": fai, "NDTI": ndti, "NDCI": ndci}


def partition_wetted_surface(mndwi: np.ndarray, fai: np.ndarray,
                             fai_std_24d: np.ndarray, vv_db: np.ndarray,
                             erode_steps: int = 2) -> dict:
    """Classify wetted pixels and apply four-neighbor inward shoreline buffering."""
    water = np.isfinite(mndwi) & (mndwi > 0.05)
    high_fai = water & np.isfinite(fai) & (fai > 0.02)
    valid_sar = np.isfinite(vv_db)

    class1 = high_fai & valid_sar & (vv_db >= -13.5)
    calm = high_fai & valid_sar & (vv_db < -13.5)
    class2 = calm & (fai_std_24d <= 0.025)
    class3 = calm & (fai_std_24d > 0.025)

    struct4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], dtype=bool)
    interior_water = binary_erosion(water, structure=struct4, iterations=erode_steps)

    return {
        "water": water,
        "interior_water": interior_water,
        "class1_emergent": class1,
        "class2_persistent": class2,
        "class3_ephemeral": class3,
        "class2_buffered": class2 & interior_water,
        "class3_buffered": class3 & interior_water,
    }


def compute_hukou_anchored_isolation(water_mask: np.ndarray,
                                     north_channel_mask: np.ndarray,
                                     connectivity: int = 4) -> tuple:
    """Compute main-channel connected water anchored to Sector S1 (North Channel)."""
    if connectivity == 8:
        struct = np.ones((3, 3), dtype=int)
    else:
        struct = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], dtype=int)

    labeled, n_comp = label(water_mask, structure=struct)
    if n_comp == 0:
        return np.zeros_like(water_mask, dtype=bool), np.nan

    s1_labels = labeled[north_channel_mask & (labeled > 0)]
    if s1_labels.size == 0:
        return np.zeros_like(water_mask, dtype=bool), 100.0

    vals, counts = np.unique(s1_labels, return_counts=True)
    main_id = vals[np.argmax(counts)]
    main_conn = labeled == main_id

    total_px = float(np.sum(water_mask))
    conn_px = float(np.sum(main_conn))
    isolation_pct = 100.0 * (1.0 - conn_px / total_px) if total_px > 0 else np.nan
    return main_conn, isolation_pct


if __name__ == "__main__":
    summary_path = Path(__file__).resolve().parents[1] / "data" / "derived" / "poyang_9yr_fulllake_annual.csv"
    df = pd.read_csv(summary_path)
    print("Poyang Lake 9-year full-lake summary (2017-2025):")
    cols = ["Year", "Primary_Date", "FullLake_Water_km2", "FullLake_Isolation_pct",
            "FullLake_Class1_km2", "FullLake_Class2_km2", "FullLake_Class3_km2"]
    print(df[cols].to_string(index=False))
