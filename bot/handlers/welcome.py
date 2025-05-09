# bot/handlers/welcome.py

from aiogram import Router
from aiogram.types import CallbackQuery

from ..interaction import send_language_selected, wait_movie_code
from aiogram.fsm.context import FSMContext
from db.cache import LanguageCache
from ..states import WelcomeStates
from db.utils import set_user_language
from db.session import AsyncSessionLocal
from ..bot import language_service
from aiogram import F

router = Router()


@router.callback_query(WelcomeStates.welcome, F.data.in_(language_service.get_languages()))
async def handle_welcome_language_callback(callback_query: CallbackQuery, state: FSMContext) -> None:
    selected_language: str = callback_query.data
    user_telegram_id = callback_query.from_user.id

    async with AsyncSessionLocal() as session:
        await set_user_language(session=session, user_telegram_id=user_telegram_id, language=selected_language)

    LanguageCache.set(telegram_id=user_telegram_id, language=selected_language)

    await send_language_selected(callback_query=callback_query, language=selected_language)
    await wait_movie_code(message=callback_query.message, state=state, language=selected_language)
