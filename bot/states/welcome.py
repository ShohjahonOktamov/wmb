# bot/states/welcome.py

from aiogram.fsm.state import StatesGroup, State


class WelcomeStates(StatesGroup):
    welcome = State()
