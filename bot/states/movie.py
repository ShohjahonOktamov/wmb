# bot/states/movie.py

from aiogram.fsm.state import StatesGroup, State


class MovieStates(StatesGroup):
    wait_movie_code = State()
