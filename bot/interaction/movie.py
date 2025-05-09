# bot/interaction/movie.py

from ..bot import language_service
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from ..states import MovieStates


async def wait_movie_code(message: Message, state: FSMContext, language: str) -> None:
    translated_text: str = language_service.translate(language_code=language, text="wait_movie_code_message")

    await state.set_state(state=MovieStates.wait_movie_code)
    await message.answer(text=translated_text)
