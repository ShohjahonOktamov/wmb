# bot/router.py

from aiogram import Router


def setup_routers() -> Router:
    from .handlers import start

    router = Router()

    router.include_routers(start.router)

    return router
