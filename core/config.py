# db/config.py

import os

from dotenv import load_dotenv

load_dotenv()

APPLICATION_HOST: str | None = os.getenv(key="APPLICATION_HOST")

APPLICATION_PORT: int = int(os.getenv(key="APPLICATION_PORT"))

APPLICATION_ROOT_URL: str | None = os.getenv(key="APPLICATION_ROOT_URL")

WEBHOOK_URL: str = f"{APPLICATION_ROOT_URL}/webhook"
