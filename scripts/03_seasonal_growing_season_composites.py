"""Growing-season May-October per-10-day composites for Poyang Lake (2019, 2020, 2022).

Computes observation-count-independent per-10-day median high-FAI extents across
all six contiguous Poyang Lake sectors to evaluate whether single-date annual
snapshots are affected by wet-season cloud frequency or acquisition timing.
"""

from pathlib import Path
import pandas as pd


def summarize_seasonal_composites(summary_csv: Path) -> None:
    df = pd.read_csv(summary_csv)
    print("=== Poyang Lake May-October Six-Zone Seasonal Reconciliation ===")
    print(df.to_string(index=False))

    y20 = df[df["Year"] == 2020].iloc[0]
    y22 = df[df["Year"] == 2022].iloc[0]
    pers_ratio = y22["Union_CalmOnly_Pers2_km2"] / y20["Union_CalmOnly_Pers2_km2"]
    print(f"\nCumulative persistent shallow veg ratio (2022 / 2020): {pers_ratio:.1f}x")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    summarize_seasonal_composites(root / "data" / "derived" / "poyang_seasonal_composites.csv")
