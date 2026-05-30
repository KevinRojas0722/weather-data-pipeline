import json
from datetime import date, timedelta
from pathlib import Path

import requests

# San José, Costa Rica
LAT = 9.9281
LON = -84.0907

URL = "https://archive-api.open-meteo.com/v1/archive"
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def fetch(start, end):
    params = {
        "latitude": LAT,
        "longitude": LON,
        "start_date": start,
        "end_date": end,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "timezone": "America/Costa_Rica",
    }
    r = requests.get(URL, params=params, timeout=60)
    r.raise_for_status()
    return r.json()


def main():
    # archive lags a few days behind real time, so leave a 5 day buffer
    end = date.today() - timedelta(days=5)
    start = end - timedelta(days=365 * 2)

    print(f"fetching {start} -> {end}")
    data = fetch(start.isoformat(), end.isoformat())

    DATA_DIR.mkdir(exist_ok=True)
    out = DATA_DIR / "history_raw.json"
    out.write_text(json.dumps(data))

    hours = len(data["hourly"]["time"])
    print(f"saved {hours} hours to {out}")


if __name__ == "__main__":
    main()
