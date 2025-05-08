# bot/handlers/start.py

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from db.models import User
from db.session import AsyncSessionLocal
from sqlalchemy import Result, select
from ..bot import language_service
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

router = Router()


@router.message(CommandStart())
async def start(message: Message) -> None:
    user_telegram_id: int = message.from_user.id

    async with AsyncSessionLocal() as session:
        result: Result = await session.execute(statement=select(User).where(User.telegram_id == user_telegram_id))
        user: User | None = result.scalar_one_or_none()

        if user is None:
            user = User(telegram_id=user_telegram_id)
            session.add(user)
            await session.commit()
        elif user.language is None:
            languages: dict[str, str] = language_service.get_languages()
            keyboard: list[list[InlineKeyboardButton]] = []
            answer: str = ''

            for code, label in languages.items():
                keyboard.append([InlineKeyboardButton(text=label, callback_data=code)])
                answer += language_service.translate(language_code=code, text="start_message") + "\n\n"

            keyboard_markup = InlineKeyboardMarkup(inline_keyboard=keyboard, resize_keyboard=True,
                                                   one_time_keyboard=True)

            await message.answer(text=answer, reply_markup=keyboard_markup)
