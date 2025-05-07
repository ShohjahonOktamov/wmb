# core/app.py

import logging

from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp.web import Application, Response
from aiohttp.web import Request

from bot import bot, dp
from bot.router import setup_routers
from .config import WEBHOOK_URL


async def on_startup(app: Application) -> None:
    logging.info(msg="==> Startup signal received")
    await bot.set_webhook(url=WEBHOOK_URL)
    logging.info(msg=f"==> Webhook set: {WEBHOOK_URL}")


async def on_shutdown(app: Application) -> None:
    logging.info(msg="==> Shutdown signal received")
    # await bot.delete_webhook()
    # await bot.session.close()
    logging.info(msg="==> Webhook removed and bot session closed")


async def handle_root(request: Request) -> Response:
    return Response(text="Bot is running.")


def create_app() -> Application:
    dp.include_router(setup_routers())

    app = Application()
    app.router.add_get(path="/", handler=handle_root)
    webhook_handler = SimpleRequestHandler(dispatcher=dp, bot=bot)
    app.router.add_post(path="/webhook", handler=webhook_handler.handle)

    app.on_startup.append(on_startup)
    app.on_shutdown.append(on_shutdown)

    setup_application(app, dp, bot=bot)

    return app
