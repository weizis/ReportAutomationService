import pandas as pd
import requests

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from config import API_URL, LATITUDE, LONGITUDE, TIMEZONE


def fetch_weather() -> pd.DataFrame:
    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "hourly": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "precipitation,"
            "wind_speed_10m"
        ),
        "timezone": TIMEZONE,
        "forecast_days": 1
    }

    retry = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"]
    )

    with requests.Session() as session:
        session.mount(
            "https://",
            HTTPAdapter(max_retries=retry)
        )

        response = session.get(
            API_URL,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        result = response.json()

    hourly = result.get("hourly")

    if not hourly:
        raise ValueError("API returned no hourly data")

    data = pd.DataFrame(hourly)

    data = data.rename(columns={
        "time": "datetime",
        "temperature_2m": "temperature",
        "relative_humidity_2m": "humidity",
        "wind_speed_10m": "wind_speed"
    })

    data["datetime"] = pd.to_datetime(
        data["datetime"],
        errors="coerce"
    )

    numeric_columns = [
        "temperature",
        "humidity",
        "precipitation",
        "wind_speed"
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

    data = data.dropna(
        subset=["datetime", *numeric_columns]
    )

    if data.empty:
        raise ValueError("No valid weather records")

    return data