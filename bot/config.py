# bot/config.py

import os

from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_API_TOKEN: str | None = os.getenv(key="TELEGRAM_BOT_API_TOKEN")

WEB_APPLICATION_ROOT_URL: str | None = os.getenv(key="WEB_APPLICATION_ROOT_URL")

WEBHOOK_URL: str = f"{WEB_APPLICATION_ROOT_URL}/webhook"
