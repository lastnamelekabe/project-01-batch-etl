# Batch ETL: Open-Meteo Weather API to PostgreSQL

Built a Python ETL pipeline that extracts daily weather data from a REST API, cleans it with pandas and upserts it into PostgreSQL in Docker, idempotent on reruns.

![Verification Output](screenshots/check_it_works.png)

## Architecture
`Open-Meteo API (JSON)` -> `Python (requests + pandas)` -> `PostgreSQL 16 (Docker)`

- **Cities tracked:** Johannesburg, Pretoria, Cape Town, Durban (South Africa)
- **Idempotency:** Uses `PRIMARY KEY (city, day)` with `INSERT ... ON CONFLICT DO UPDATE` so reruns update existing forecasts without creating duplicate rows.

## Project Structure
- `src/etl.py` - Extract, transform, and upsert pipeline
- `sql/schema.sql` - PostgreSQL table definition
- `screenshots/check_it_works.png` - Proof of idempotent runs and loaded rows
- `LESSONS.md` - Real issues encountered and resolved during setup

## How to Run
1. Start PostgreSQL 16 in Docker:
   ```cmd
   docker run -d --name pg -e POSTGRES_PASSWORD=pass -p 5432:5432 postgres:16
   ```
2. Create the target table:
   ```cmd
   docker exec -i pg psql -U postgres < sql/schema.sql
   ```
3. Create a virtual environment and install packages:
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate
   pip install requests pandas sqlalchemy "psycopg[binary]"
   ```
4. Run the pipeline twice to verify idempotency:
   ```cmd
   python src/etl.py
   python src/etl.py
   ```
