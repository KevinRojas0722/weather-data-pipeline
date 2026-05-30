from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
SQL_DIR = ROOT / "sql"


def connect():
    con = duckdb.connect()
    # expose the parquet files as views so the .sql files can just say FROM history
    con.execute(f"CREATE VIEW history AS SELECT * FROM read_parquet('{DATA_DIR / 'history.parquet'}')")
    con.execute(f"CREATE VIEW forecast AS SELECT * FROM read_parquet('{DATA_DIR / 'forecast.parquet'}')")
    return con


def run_query(con, name):
    sql = (SQL_DIR / f"{name}.sql").read_text()
    return con.execute(sql).df()
