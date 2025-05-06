# main.py

import logging
from sys import stdout

from aiohttp.web import Application
from aiohttp.web import run_app

from core.app import create_app

logging.basicConfig(level=logging.INFO, stream=stdout)

if __name__ == "__main__":
    app: Application = create_app()
    run_app(app=app, host="0.0.0.0", port=8080)
