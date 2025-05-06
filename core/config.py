# db/config.py

import os

from dotenv import load_dotenv

load_dotenv()

APPLICATION_HOST: str | None = os.getenv(key="WEBHOOK_HOST")

APPLICATION_PORT: str | None = os.getenv(key="WEBHOOK_PORT")

