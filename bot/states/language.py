from aiogram.fsm.state import StatesGroup, State


class LanguageStates(StatesGroup):
    select_language = State()
