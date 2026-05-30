# weather-data-pipeline

Weather data pipeline for San José, Costa Rica. Pulls data from the Open-Meteo API,
transforms it, stores it as parquet and explores it with DuckDB. Dashboard built with Streamlit.

Portfolio project for Data Engineering.

## Stack
- Python 3.11 (running on 3.14 for now)
- requests — API ingestion
- pandas + pyarrow — transform and save to parquet
- duckdb — analytical SQL over the parquet files
- streamlit + plotly — dashboard

## Setup
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

More details coming as the project grows.
