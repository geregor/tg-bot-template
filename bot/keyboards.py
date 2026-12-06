"""Inline- и reply-клавиатуры бота."""
from aiogram.types import InlineKeyboardMarkup, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder


def main_menu() -> ReplyKeyboardMarkup:
    """Постоянная кнопка меню внизу чата."""
    kb = ReplyKeyboardBuilder()
    kb.button(text="📝 Регистрация")
    kb.button(text="ℹ️ Помощь")
    kb.adjust(2)
    return kb.as_markup(resize_keyboard=True)


def confirm_kb() -> InlineKeyboardMarkup:
    """Inline-кнопки подтверждения (пример для FSM-диалога)."""
    kb = InlineKeyboardBuilder()
    kb.button(text="✅ Подтвердить", callback_data="confirm:yes")
    kb.button(text="❌ Отменить", callback_data="confirm:no")
    kb.adjust(2)
    return kb.as_markup()