# bot/config.py

import os

from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_API_TOKEN: str | None = os.getenv(key="TELEGRAM_BOT_API_TOKEN")

APPLICATION_ROOT_URL: str | None = os.getenv(key="APPLICATION_ROOT_URL")

WEBHOOK_URL: str = f"{APPLICATION_ROOT_URL}/webhook"
