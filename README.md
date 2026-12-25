# Hydrological Isolation and Rapid Drawdown Control Aquatic Vegetation Expansion and Apparent Algal Blooms in Yangtze Floodplain Lakes

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25623096.svg)](https://doi.org/10.5281/zenodo.25623096)

Analysis code and derived summary datasets accompanying the *Ecohydrology* manuscript:

> **Zijie Deng, Yu Xia, Jiyang Yu, and Zhenyu Liao (2026).** *Hydrological Isolation and Rapid Drawdown Control Aquatic Vegetation Expansion and Apparent Algal Blooms in Yangtze Floodplain Lakes.* Archived release: [https://doi.org/10.5281/zenodo.25623096](https://doi.org/10.5281/zenodo.25623096).

## Overview

During severe droughts along China's middle Yangtze River, single-index optical satellite products frequently flag extensive apparent algal blooms across drying shoals of Poyang Lake. This repository provides the reproducible Python workflow used to:

1. Partition wetted floodplain primary producers (emergent marsh, persistent shallow and littoral vegetation, and ephemeral bloom candidates) across six contiguous sectors of Poyang Lake (2017–2025) by pairing Sentinel-2 Level-2A optical imagery with Sentinel-1 C-band VV backscatter.
2. Quantify lateral hydrological disconnection anchored to the Yangtze-connected North Channel (Sector S1) and evaluate basin-scale hydrological and climatic drivers using REML linear mixed-effects models (`statsmodels`).
3. Verify seasonal representativeness via May–October per-10-day composites, 144-site blind dual-rater visual audits, multi-season in-situ limnological records, and 2022 wetland grass mapping.
4. Benchmark the identical physical partitioning rules and inward shoreline buffering across freely connected East Dongting Lake (2020, 2022–2024) and regulated Lake Taihu (2020, 2022–2023) alongside same-day Sentinel-3 OLCI 620 nm phycocyanin spectra.

## Repository Structure

```text
poyang-ecohydrology-vegetation-blooms/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md                                  # Official portals & citations for all third-party datasets
│   └── derived/                                   # Non-restricted derived summary CSV tables
│       ├── poyang_9yr_6zone_summary.csv           # 9-yr x 6-zone hydrological & vegetation panel
│       ├── poyang_9yr_fulllake_annual.csv         # Full-lake annual hydrological & vegetation totals
│       ├── poyang_mixedlm_reml_results.csv        # REML mixed-effects summary (Table 2)
│       ├── poyang_seasonal_composites.csv         # May-Oct 2019/2020/2022 seasonal summary
│       ├── poyang_olci_ndti_audit.csv             # Multi-year Poyang offshore NDTI, VV, and OLCI SS620
│       ├── blind_audit_144site_consensus.csv      # 144-site blind dual-rater consensus records
│       ├── blind_audit_stratum_summary.csv        # Stratum-level blind-audit metrics (Table S4)
│       ├── cern_seasonal_limnology_summary.csv    # Aggregated seasonal CERN summary statistics
│       ├── poyang_2022_grass_6zone_summary.csv    # 6-zone 2022 wetland grass vs. marsh summary
│       ├── dongting_4yr_regime_summary.csv        # East Dongting 4-yr hydrological contrast
│       ├── dongting_drawdown_lag_summary.csv      # East Dongting SAR-optical timing lag sensitivity
│       └── taihu_3yr_erosion_olci_summary.csv     # Lake Taihu 3-yr buffering & OLCI SS620 summary
└── scripts/
    ├── 01_poyang_9yr_dual_sensor_pipeline.py      # 9-yr 6-zone Sentinel-1/2 mosaic & connectivity pipeline
    ├── 02_mixed_effects_driver_analysis.py        # REML mixed-effects, centering, LOYO, DOY, and FDR tests
    ├── 03_seasonal_growing_season_composites.py   # May-Oct per-10-day median composites (2019/2020/2022)
    ├── 04_blind_dual_rater_kappa_analysis.py      # 144-site Cohen's kappa, bootstrap CIs, and stratum audit
    ├── 05_field_limnology_and_grass_validation.py # Within-season CERN, July 2021-2022, and grass validation
    └── 06_cross_lake_dongting_taihu_olci.py       # East Dongting, Lake Taihu, and Sentinel-3 OLCI SS620
```

## Quick Start

Install dependencies in a Python 3.9+ environment:

```bash
pip install -r requirements.txt
```

### Reproducing Core Physical Functions and Statistical Tables

All six scripts under `scripts/` execute directly on the derived summary tables in `data/derived/` without requiring restricted downloads, implementing the core optical–radar partitioning, Hukou-anchored connectivity, partial Spearman, and OLCI `SS620` functions while reproducing the paper's key tables:

```bash
python3 scripts/01_poyang_9yr_dual_sensor_pipeline.py
python3 scripts/02_mixed_effects_driver_analysis.py
python3 scripts/03_seasonal_growing_season_composites.py
python3 scripts/04_blind_dual_rater_kappa_analysis.py
python3 scripts/05_field_limnology_and_grass_validation.py
python3 scripts/06_cross_lake_dongting_taihu_olci.py
```

### Upstream Satellite and Field Data Sources

- Open Copernicus Sentinel-1 GRD and Sentinel-2 L2A imagery were obtained via the Microsoft Planetary Computer STAC API and Copernicus Data Space Ecosystem (CDSE); Sentinel-3 OLCI Level-2 (`olci-wfr`) spectra were obtained via CDSE / EUMETSAT; ERA5 climate variables were obtained from the Copernicus Climate Data Store.
- Third-party Poyang Lake field and thematic datasets are governed by institutional redistribution agreements and must be requested directly from their official portals (see [`data/README.md`](data/README.md)). Raw third-party datasets are not redistributed in this repository.

## Data Attribution and Acknowledgements

- **National Ecosystem Science Data Center (NESDC)**: *"Dataset is provided by National Ecosystem Science Data Center, National Science & Technology Infrastructure of China (http://www.nesdc.org.cn)."*
  - CERN Poyang Lake quarterly water-environment monitoring (2013–2018; 2014–2018 analyzed): Liu, H., Zhang, Q., Niu, Y., & Xu, L. (2020), `https://doi.org/10.11922/sciencedb.876` (data paper: `https://doi.org/10.11922/csdata.2019.0062.zh`)
  - Poyang Lake high-water eutrophication indicators (2021–2022): Jiang, M., Yang, H., Liu, H., & Xu, L. (2024), `https://doi.org/10.57760/sciencedb.07991` (data paper: `https://doi.org/10.11922/11-6035.csd.2023.0075.zh`)
  - Poyang Lake Sentinel-2 total suspended matter inversions (2021–2022): Xu, J. (2025), `https://doi.org/10.12199/nesdc.pyl.00005`
  - Poyang Lake spring and autumn wetland grass biomass (2022): Zhang, L. (2025), `https://doi.org/10.12199/nesdc.pyl.00001`
- **Lake-Watershed Science Data Center**: *Acknowledgement for the data support from "Lake-Watershed Science Data Center, National Earth System Science Data Center, National Science & Technology Infrastructure of China (http://lake.geodata.cn)".*
  - Poyang Lake water quality survey dataset (2022): Cai, Y. (2024), `https://doi.org/10.12041/geodata.98459839847098.ver1.db`
  - Poyang Lake all-weather daily water-area archive (2014–2023): Li, X., Xie, T., & Ma, R. (2025), `https://doi.org/10.11971/lim.2024.130.db.lwdc` (data paper: `https://doi.org/10.18307/2025.0247`)
- **Copernicus & ERA5**: Sentinel-1, Sentinel-2, and Sentinel-3 OLCI archives via ESA / Microsoft Planetary Computer; ERA5 reanalysis via the Copernicus Climate Data Store.

## License

Code in this repository is released under the [MIT License](LICENSE). Third-party scientific datasets remain subject to the terms of their respective repositories.

## Contact

Zijie Deng (`3335196397vip@gmail.com`)  
Jiangxi Provincial Key Laboratory of Water Resources Allocation and Efficient Utilization, Jiangxi University of Water Resources and Electric Power, Nanchang 330099, China
