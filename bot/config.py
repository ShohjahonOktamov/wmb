# bot/config.py

import os

from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_API_TOKEN: str | None = os.getenv(key="TELEGRAM_BOT_API_TOKEN")
