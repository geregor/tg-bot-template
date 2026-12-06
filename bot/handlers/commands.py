"""Команды и базовые хендлеры."""
from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram import F
from aiogram.types import Message

from bot.keyboards import main_menu

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Это шаблон Telegram-бота на aiogram 3.\n\n"
        "Что внутри:\n"
        "• команды /start и /help\n"
        "• пример многошаговой регистрации (FSM)\n"
        "• inline- и reply-кнопки\n"
        "• Docker для деплоя\n\n"
        "Жми «📝 Регистрация», чтобы попробовать диалог.",
        reply_markup=main_menu(),
    )


@router.message(Command("help"))
@router.message(F.text == "ℹ️ Помощь")
async def cmd_help(message: Message):
    await message.answer(
        "Команды:\n/start — перезапуск бота\n/help — эта справка\n"
        "Регистрация — пример диалога с состояниями.",
        reply_markup=main_menu(),
    )