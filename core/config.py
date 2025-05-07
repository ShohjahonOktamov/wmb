# db/config.py

import os

from dotenv import load_dotenv

load_dotenv()

APPLICATION_HOST: str | None = os.getenv(key="HOST") or "0.0.0.0"

APPLICATION_PORT: int = int(os.getenv(key="PORT") or 8080)

APPLICATION_ROOT_URL: str | None = os.getenv(key="APPLICATION_ROOT_URL")

WEBHOOK_URL: str = f"{APPLICATION_ROOT_URL}/webhook"
