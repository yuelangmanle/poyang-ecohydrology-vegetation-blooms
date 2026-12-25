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
   Author: Xu, J. (2025), Key Laboratory of Poyang Lake Wetland and Watershed Research, Ministry of Education.  
   Data DOI: `https://doi.org/10.12199/nesdc.pyl.00005` | CSTR: `15732.11.nesdc.pyl.00005`
4. **2022 Poyang Lake Wetland Grass Island Biomass Data (Spring and Autumn)**  
   Author: Zhang, L. (2025), Key Laboratory of Poyang Lake Wetland and Watershed Research, Ministry of Education.  
   Data DOI: `https://doi.org/10.12199/nesdc.pyl.00001` | CSTR: `15732.11.nesdc.pyl.00001`

### Lake-Watershed Science Data Center (National Earth System Science Data Center)
Portal: `http://lake.geodata.cn`  
Required acknowledgement: *Acknowledgement for the data support from "Lake-Watershed Science Data Center, National Earth System Science Data Center, National Science & Technology Infrastructure of China (http://lake.geodata.cn)".*

5. **Poyang Lake Water Quality Survey Dataset (2022)**  
   Author: Cai, Y. (2024), Nanjing Institute of Geography and Limnology, Chinese Academy of Sciences.  
   Data DOI: `https://doi.org/10.12041/geodata.98459839847098.ver1.db` | CSTR: `17099.11.G98459839847098.20241021.v1`
6. **Poyang Lake All-Weather Daily Water Area Dataset (2014–2023)**  
   Authors: Li, X., Xie, T., & Ma, R. (2025).  
   Data DOI: `https://doi.org/10.11971/lim.2024.130.db.lwdc` | Data Paper DOI: `https://doi.org/10.18307/2025.0247`
