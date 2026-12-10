# (:3) manatee-watch (:3)

Exploring Florida manatee mortality data with a lakehouse pipeline and machine learning.

## Why
The Florida manatee (*Trichechus manatus latirostris*) faces threats such as watercraft strikes, cold stress, red tide and seagrass loss. In 2021 alone, more than 1,000 manatees died in Florida. This project investigates public mortality data to better understand the patterns behind these deaths.

## Architecture
Medallion lakehouse with PySpark:
- **Bronze**: raw data as ingested
- **Silver**: cleaned and standardized data
- **Gold**: aggregated, analysis-ready data

## Getting started
Requirements: Docker Desktop.

```bash
docker compose up
```
Open the Jupyter link shown in the terminal (`http://127.0.0.1:8888/lab?token=...`).

## Project structure
```
data/        # local data lake (not versioned)
dags/        # Airflow DAGs
notebooks/   # exploration
src/         # ETL code
tests/       # automated tests
```

## Data sources

- **GBIF – Florida Manatee Mortality 1974–2020** (FWC, via OBIS-SEAMAP)
  GBIF.org (9 December 2026) GBIF Occurrence Download https://doi.org/10.15468/dl.d2kvxy
  License: CC BY-NC 4.0
- **FWC – Manatee Carcass Recovery Locations in Florida** (ArcGIS REST, MapServer/32)
  Florida Fish and Wildlife Conservation Commission. Ingested by `src/ingestion/fwc_carcass.py`.

## Roadmap
- [x] Project setup with Docker + PySpark
- [ ] Bronze ingestion of FWC mortality data
- [ ] Silver and gold layers
- [ ] CI with GitHub Actions
- [ ] Orchestration with Airflow
- [ ] Machine learning model

## Author
Leomara Lima, Data Engineer and Biologist. [LinkedIn](https://www.linkedin.com/in/leomara-carvalho-lima/)