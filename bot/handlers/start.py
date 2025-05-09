# bot/handlers/start.py

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from bot.interaction import send_welcome, wait_movie_code
from db.session import AsyncSessionLocal
from aiogram.fsm.context import FSMContext
from db.utils import get_user, create_user
from db.models import User
from db.cache import LanguageCache

router = Router()


@router.message(CommandStart())
async def start(message: Message, state: FSMContext) -> None:
    user_telegram_id: int = message.from_user.id

    async with AsyncSessionLocal() as session:
        user: User | None = await get_user(session=session, user_telegram_id=user_telegram_id)

        if user is None:
            user: User = await create_user(session=session, user_telegram_id=user_telegram_id)

        if user.language is None:
            await send_welcome(message=message, state=state)
        else:
            LanguageCache.set(telegram_id=user_telegram_id, language=user.language)
            await wait_movie_code(message=message, state=state, language=user.language)
