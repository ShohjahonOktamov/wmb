# bot/handlers/start.py

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from db.models import User
from db.session import AsyncSessionLocal
from sqlalchemy import Result, select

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

    await message.answer(text="Start")
