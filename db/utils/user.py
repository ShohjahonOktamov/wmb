# db/utils/user.py

from ..models import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Result, select


async def get_user(session: AsyncSession, user_telegram_id: int) -> User | None:
    result: Result = await session.execute(statement=select(User).where(User.telegram_id == user_telegram_id))
    user: User | None = result.scalar_one_or_none()

    return user


async def create_user(session: AsyncSession, user_telegram_id: int) -> User:
    user = User(telegram_id=user_telegram_id)
    session.add(user)
    await session.commit()

    return user


async def set_user_language(session: AsyncSession, language: str, user_telegram_id: int) -> None:
    user: User = await get_user(session=session, user_telegram_id=user_telegram_id)
    user.language = language
    await session.commit()
