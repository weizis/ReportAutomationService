import argparse
import logging

from apscheduler.schedulers.blocking import BlockingScheduler

from config import (
    LOGS_DIR,
    TIMEZONE,
    REPORT_HOUR,
    REPORT_MINUTE
)

from src.api_client import fetch_weather
from src.analyzer import analyze_weather
from src.report_generator import generate_report


LOGS_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(
            LOGS_DIR / "service.log",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def run_report() -> bool:
    logger.info("Report generation started")

    try:
        data = fetch_weather()

        logger.info("Received %s records", len(data))

        summary = analyze_weather(data)
        report_path = generate_report(data, summary)

        logger.info("Report generated: %s", report_path)

        return True

    except Exception:
        logger.exception("Report generation failed")
        return False


def start_scheduler():
    scheduler = BlockingScheduler(timezone=TIMEZONE)

    scheduler.add_job(
        run_report,
        trigger="cron",
        hour=REPORT_HOUR,
        minute=REPORT_MINUTE,
        id="daily_weather_report",
        max_instances=1,
        coalesce=True,
        misfire_grace_time=3600
    )

    logger.info(
        "Scheduler started. Daily execution at %02d:%02d",
        REPORT_HOUR,
        REPORT_MINUTE
    )

    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Scheduler stopped")


def main():
    parser = argparse.ArgumentParser(
        description="Automated weather reporting service"
    )

    parser.add_argument(
        "--schedule",
        action="store_true",
        help="Run the service in scheduled mode"
    )

    args = parser.parse_args()

    if args.schedule:
        start_scheduler()
    else:
        if not run_report():
            raise SystemExit(1)


if __name__ == "__main__":
    main()