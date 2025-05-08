# bot/bot.py

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from .utils.i18n import LanguageService
from .config import TELEGRAM_BOT_API_TOKEN

default_properties = DefaultBotProperties(parse_mode=ParseMode.HTML)
bot = Bot(token=TELEGRAM_BOT_API_TOKEN, default=default_properties)
dp = Dispatcher()

language_service = LanguageService()
