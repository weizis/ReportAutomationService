from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

API_URL = "https://api.open-meteo.com/v1/forecast"

LATITUDE = 59.9343
LONGITUDE = 30.3351

CITY = "Saint Petersburg"
TIMEZONE = "Europe/Moscow"

REPORT_HOUR = 8
REPORT_MINUTE = 0

REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"
TEMPLATES_DIR = BASE_DIR / "templates"