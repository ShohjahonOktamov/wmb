# db/config.py

import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL: str | None = os.getenv(key="DATABASE_URL")
