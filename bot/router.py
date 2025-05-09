# bot/router.py

from aiogram import Router


def setup_routers() -> Router:
    from .handlers import start, welcome, language

    router = Router()

    router.include_routers(start.router, welcome.router, language.router)

    return router
