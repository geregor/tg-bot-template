"""Состояния диалогов (FSM). Хранилище — в памяти; для продакшена замените на Redis."""
from aiogram.fsm.state import State, StatesGroup


class Registration(StatesGroup):
    """Пример многошагового диалога: имя → возраст → подтверждение."""
    waiting_name = State()
    waiting_age = State()
    confirming = State()