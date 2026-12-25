# Data Access and Directory Guide

In compliance with institutional data-sharing policies, raw third-party datasets from Chinese national data centers are **not** redistributed in this repository. Only non-restricted summary tables derived from open Copernicus satellite archives, ERA5 reanalysis, and our own blind visual audit are included under `data/derived/`.

## 1. Open Satellite and Climate Archives (Automated via STAC / CDS)

- **Sentinel-1 GRD & Sentinel-2 L2A**: Accessed via the Microsoft Planetary Computer STAC API (`https://planetarycomputer.microsoft.com/api/stac/v1`) or Copernicus Data Space Ecosystem (`https://dataspace.copernicus.eu`).
- **Sentinel-3 OLCI Level-2 (`olci-wfr`)**: Accessed via Copernicus Data Space Ecosystem / EUMETSAT Data Store.
- **ERA5 Single-Level Reanalysis**: Accessed via Copernicus Climate Data Store (`https://cds.climate.copernicus.eu`).

## 2. Third-Party Poyang Lake Datasets (Official Portals)

### National Ecosystem Science Data Center (NESDC)
Portal: `http://www.nesdc.org.cn`  
Required acknowledgement: *"Dataset is provided by National Ecosystem Science Data Center, National Science & Technology Infrastructure of China (http://www.nesdc.org.cn)."*

1. **CERN Poyang Lake Water Environment Monitoring (2013–2018; 2014–2018 analyzed)**  
   Authors: Liu, H., Zhang, Q., Niu, Y., & Xu, L.  
   Data DOI: `https://doi.org/10.11922/sciencedb.876` | Data Paper DOI: `https://doi.org/10.11922/csdata.2019.0062.zh`
2. **Spatial Distribution of Water Eutrophication Indicators in Poyang Lake During High-Flow Periods (2021–2022)**  
   Authors: Jiang, M., Yang, H., Liu, H., & Xu, L.  
   Data DOI: `https://doi.org/10.57760/sciencedb.07991` | Data Paper DOI: `https://doi.org/10.11922/11-6035.csd.2023.0075.zh`
3. **Remote Sensing Inversion Data of Total Suspended Matter (TSM) Concentration in Poyang Lake (2021–2022)**  
   Producer: Xu, J., Key Laboratory of Poyang Lake Wetland and Watershed Research, Ministry of Education (via NESDC).
4. **2022 Poyang Lake Wetland Grass Island Biomass Data (Spring and Autumn)**  
   Producer: Zhang, L., Key Laboratory of Poyang Lake Wetland and Watershed Research, Ministry of Education (via NESDC).

### Lake-Watershed Science SubCenter (National Earth System Science Data Sharing Infrastructure)
Portal: `http://lake.geodata.cn`  
Required acknowledgement: *Acknowledgement for the data support from "Lake-Watershed Science SubCenter, National Earth System Science Data Sharing Infrastructure, National Science & Technology Infrastructure of China (http://lake.geodata.cn)".*

5. **Poyang Lake Water Quality Survey Dataset (2022)**
6. **Poyang Lake All-Weather Daily Water Area Dataset (2014–2023)**
