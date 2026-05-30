import json
from pathlib import Path

import requests

# San José, Costa Rica
LAT = 9.9281
LON = -84.0907

URL = "https://api.open-meteo.com/v1/forecast"
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def fetch():
    params = {
        "latitude": LAT,
        "longitude": LON,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "forecast_days": 7,
        "timezone": "America/Costa_Rica",
    }
    r = requests.get(URL, params=params, timeout=60)
    r.raise_for_status()
    return r.json()


def main():
    print("fetching forecast")
    data = fetch()

    DATA_DIR.mkdir(exist_ok=True)
    out = DATA_DIR / "forecast_raw.json"
    out.write_text(json.dumps(data))

    hours = len(data["hourly"]["time"])
    print(f"saved {hours} hours to {out}")


if __name__ == "__main__":
    main()
