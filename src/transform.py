import json
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# api names are long, keep them short for the parquet/sql side
COLS = {
    "time": "time",
    "temperature_2m": "temp",
    "relative_humidity_2m": "humidity",
    "precipitation": "precip",
    "wind_speed_10m": "wind",
}


def to_df(raw):
    df = pd.DataFrame(raw["hourly"])
    df = df.rename(columns=COLS)
    df["time"] = pd.to_datetime(df["time"])
    # split out date/hour so it's easy to group by in duckdb later
    df["date"] = df["time"].dt.date
    df["hour"] = df["time"].dt.hour
    return df


def run(name):
    raw = json.loads((DATA_DIR / f"{name}_raw.json").read_text())
    df = to_df(raw)

    out = DATA_DIR / f"{name}.parquet"
    df.to_parquet(out, index=False)
    print(f"{name}: {len(df)} rows -> {out.name}")
    return df


def main():
    run("history")
    run("forecast")


if __name__ == "__main__":
    main()
