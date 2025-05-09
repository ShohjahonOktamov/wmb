# bot/interaction/welcome.py

from ..bot import language_service
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from ..states import WelcomeStates


async def send_welcome(message: Message, state: FSMContext) -> None:
    languages: dict[str, str] = language_service.get_languages()
    keyboard: list[list[InlineKeyboardButton]] = []
    answer: str = ''

    for code, label in languages.items():
        keyboard.append([InlineKeyboardButton(text=label, callback_data=code)])
        answer += language_service.translate(language_code=code, text="welcome_message") + "\n\n"

    keyboard_markup = InlineKeyboardMarkup(inline_keyboard=keyboard)

    await state.set_state(state=WelcomeStates.welcome)
    await message.answer(text=answer, reply_markup=keyboard_markup)
