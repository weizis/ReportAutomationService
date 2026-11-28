import pandas as pd


def analyze_weather(data: pd.DataFrame) -> dict:
    return {
        "average_temperature": round(
            data["temperature"].mean(), 1
        ),
        "min_temperature": round(
            data["temperature"].min(), 1
        ),
        "max_temperature": round(
            data["temperature"].max(), 1
        ),
        "average_humidity": round(
            data["humidity"].mean(), 1
        ),
        "total_precipitation": round(
            data["precipitation"].sum(), 1
        ),
        "max_wind_speed": round(
            data["wind_speed"].max(), 1
        ),
        "records_count": len(data)
    }