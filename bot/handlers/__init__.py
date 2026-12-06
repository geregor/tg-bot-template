"""Хендлеры бота: собираем роутеры в один."""
from aiogram import Router

from bot.handlers import commands, registration


def get_router() -> Router:
    router = Router()
    router.include_router(commands.router)
    router.include_router(registration.router)
    return router