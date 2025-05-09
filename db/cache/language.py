# db/cache/language.py

from db.models import User
from db.utils import get_user
from ..session import AsyncSessionLocal
from typing import Optional


class LanguageCache:
    # telegram_id -> language_code
    _cache: dict[int, str] = {}

    @classmethod
    async def get(cls, telegram_id: int) -> Optional[str]:
        if telegram_id in cls._cache:
            return cls._cache[telegram_id]

        async with AsyncSessionLocal() as session:
            user: User | None = await get_user(user_telegram_id=telegram_id, session=session)
            if user is not None and user.language is not None:
                cls.set(telegram_id=telegram_id, language=user.language)
                return user.language

        return None

    @classmethod
    def set(cls, telegram_id: int, language: str) -> None:
        cls._cache[telegram_id] = language

    @classmethod
    def clear(cls) -> None:
        cls._cache.clear()
