from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
SQL_DIR = ROOT / "sql"

# order to run them in, with a title for the printout
QUERIES = [
    ("Monthly average temperature", "monthly_avg_temp.sql"),
    ("Top 10 rainiest days", "rainiest_days.sql"),
    ("Hourly temperature pattern", "hourly_pattern.sql"),
    ("Hottest vs coldest day", "hottest_coldest.sql"),
    ("Weekend vs weekday", "weekend_vs_weekday.sql"),
]


def connect():
    con = duckdb.connect()
    # expose the parquet files as views so the .sql files can just say FROM history
    con.execute(f"CREATE VIEW history AS SELECT * FROM read_parquet('{DATA_DIR / 'history.parquet'}')")
    con.execute(f"CREATE VIEW forecast AS SELECT * FROM read_parquet('{DATA_DIR / 'forecast.parquet'}')")
    return con


def main():
    con = connect()
    for title, file in QUERIES:
        sql = (SQL_DIR / file).read_text()
        df = con.execute(sql).df()
        print(f"\n=== {title} ===")
        print(df.to_string(index=False))


if __name__ == "__main__":
    main()
