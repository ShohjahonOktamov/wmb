# main.py

import logging
from sys import stdout

from aiohttp.web import Application
from aiohttp.web import run_app

from core.app import create_app
from core.config import APPLICATION_HOST, APPLICATION_PORT

logging.basicConfig(level=logging.DEBUG, stream=stdout)

logging.getLogger("sqlalchemy.engine").setLevel(level=logging.WARNING)

if __name__ == "__main__":
    app: Application = create_app()
    run_app(app=app, host=APPLICATION_HOST, port=APPLICATION_PORT)
