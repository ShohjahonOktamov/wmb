# bot/interaction/send_language_selected.py

from ..bot import language_service
from aiogram.types import CallbackQuery


async def send_language_selected(callback_query: CallbackQuery, language: str) -> None:
    translated_text: str = language_service.translate(language_code=language, text="Selected")

    answer: str = f"✅ {translated_text}: {language_service.get_languages()[language]}"

    await callback_query.message.edit_text(text=answer)
