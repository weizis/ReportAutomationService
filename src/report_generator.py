from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
from jinja2 import Environment, FileSystemLoader, select_autoescape

from config import CITY, TIMEZONE, REPORTS_DIR, TEMPLATES_DIR


def generate_report(
    data: pd.DataFrame,
    summary: dict
) -> Path:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    now = datetime.now(ZoneInfo(TIMEZONE))
    timestamp = now.strftime("%Y%m%d_%H%M%S")

    csv_path = REPORTS_DIR / f"weather_{timestamp}.csv"
    html_path = REPORTS_DIR / f"weather_{timestamp}.html"

    data.to_csv(csv_path, index=False)

    report_data = data.copy()

    report_data["datetime"] = (
        report_data["datetime"].dt.strftime("%H:%M")
    )

    environment = Environment(
        loader=FileSystemLoader(TEMPLATES_DIR),
        autoescape=select_autoescape(["html", "xml"])
    )

    template = environment.get_template("report.html")

    html = template.render(
        city=CITY,
        generated_at=now.strftime("%d.%m.%Y %H:%M"),
        forecast_date=data["datetime"].iloc[0].strftime("%d.%m.%Y"),
        summary=summary,
        records=report_data.to_dict(orient="records"),
        csv_filename=csv_path.name
    )

    html_path.write_text(html, encoding="utf-8")

    return html_path