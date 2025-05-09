# bot/handlers/language.py

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from ..interaction import send_language_selected, wait_movie_code
from db.session import AsyncSessionLocal
from aiogram.fsm.context import FSMContext
from db.utils import set_user_language

from db.cache import LanguageCache
from ..interaction import send_language_selection
from ..states import LanguageStates
from aiogram import F
from ..bot import language_service
from aiogram.types import CallbackQuery

router = Router()


@router.message(Command("language"))
async def language(message: Message, state: FSMContext) -> None:
    await send_language_selection(message=message, state=state)


@router.callback_query(LanguageStates.select_language, F.data.in_(language_service.get_languages()))
async def handle_language_selection_callback(callback_query: CallbackQuery, state: FSMContext) -> None:
    selected_language: str = callback_query.data
    user_telegram_id = callback_query.from_user.id

    async with AsyncSessionLocal() as session:
        await set_user_language(session=session, user_telegram_id=user_telegram_id, language=selected_language)

    LanguageCache.set(telegram_id=user_telegram_id, language=selected_language)

    await send_language_selected(callback_query=callback_query, language=selected_language)
    await wait_movie_code(message=callback_query.message, state=state, language=selected_language)
