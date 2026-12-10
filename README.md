# (:3) manatee-watch (:3)

Exploring Florida manatee mortality data with a lakehouse pipeline and machine learning.

## Why
The Florida manatee (*Trichechus manatus latirostris*) faces threats such as watercraft strikes, cold stress, red tide and seagrass loss. In 2021 alone, more than 1,000 manatees died in Florida. This project investigates public mortality data to better understand the patterns behind these deaths.

## Architecture
Medallion lakehouse with PySpark:
- **Bronze**: raw data as ingested
- **Silver**: cleaned and standardized data
- **Gold**: aggregated, analysis-ready data

## Project structure
```
data/        # local data lake (not versioned)
dags/        # Airflow DAGs
notebooks/   # exploration
src/         # ETL code
tests/       # automated tests
```

## Data sources

| Source | Content | Access | License |
|---|---|---|---|
| **FWC – Manatee Carcass Recovery Locations in Florida** | Carcass records with cause of death (`MORTALITY`/`DCODE`), sex, length, location. ~16k records, 1974–present | ArcGIS REST API (MapServer/32), paginated | Public data, Florida Fish and Wildlife Conservation Commission |
| **GBIF – Florida Manatee Mortality 1974–2020** | Darwin Core occurrences published by FWC via OBIS-SEAMAP. 13,351 records, **no cause of death** | GBIF Occurrence Download API (DwC-A) | CC BY-NC 4.0 |

**Citation:** GBIF.org (9 December 2026) GBIF Occurrence Download https://doi.org/10.15468/dl.d2kvxy

### Known data caveats
- GBIF: `individualCount` is always 1 and event time is always `00:00:00`. Both are default fills, not real values.
- FWC: there is no specific code for red tide, which falls under *Natural: Other* (DCODE 6).
- FWC: *Cold Stress* exists only since 1986. Earlier cold deaths fall in other categories (protocol change bias).
- FWC: `REPDATE` is the **report** date, in epoch milliseconds (UTC).

## How to run

Requirements: Docker Desktop.

1. Copy `.env.example` to `.env` and fill in your [GBIF](https://www.gbif.org) credentials.
2. Start the environment:
   ```bash
   docker compose up -d
   docker compose logs spark
   ```
   Open the Jupyter link shown in the logs (`http://127.0.0.1:8888/lab?token=...`).
3. In the JupyterLab terminal (`~/work`), run the bronze ingestion:
   ```bash
   python src/ingestion/fwc_carcass.py
   python src/ingestion/gbif_download.py
   ```

Raw data lands in `data/bronze/` (git-ignored):
```
data/bronze/
├── fwc/manatee_carcass/ingestion_date=YYYY-MM-DD/page_000.json ...
└── gbif/fwc_manatee_mortality/<downloadKey>/occurrence.txt ...
```

## Roadmap
- [x] Project setup with Docker + PySpark
- [x] Bronze ingestion (FWC ArcGIS API + GBIF Download API)
- [ ] Silver and gold layers
- [ ] CI with GitHub Actions
- [ ] Orchestration with Airflow
- [ ] Machine learning model

## Author
Leomara Lima, Data Engineer and Biologist. [LinkedIn](https://www.linkedin.com/in/leomara-carvalho-lima/)