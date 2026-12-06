"""Пример многошагового диалога с FSM-состояниями."""
from aiogram import Router, F
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from bot.keyboards import confirm_kb, main_menu
from bot.states import Registration

router = Router()


@router.message(Command("reg"))
@router.message(F.text == "📝 Регистрация")
async def start_reg(message: Message, state: FSMContext):
    await state.set_state(Registration.waiting_name)
    await message.answer("Введите ваше имя:", reply_markup=main_menu())


@router.message(Registration.waiting_name, F.text)
async def got_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Registration.waiting_age)
    await message.answer("Теперьведите ваш возраст (числом):")


@router.message(Registration.waiting_age)
async def got_age(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Возраст должен быть числом. Попробуйте ещё раз:")
        return
    await state.update_data(age=int(message.text))
    data = await state.get_data()
    await state.set_state(Registration.confirming)
    await message.answer(
        f"Проверьте данные:\nИмя: {data['name']}\nВозраст: {data['age']}",
        reply_markup=confirm_kb(),
    )


@router.callback_query(StateFilter(Registration.confirming), F.data.startswith("confirm:"))
async def confirmed(callback: CallbackQuery, state: FSMContext):
    choice = callback.data.split(":", 1)[1]
    if choice == "yes":
        data = await state.get_data()
        await callback.message.edit_text(
            f"Готово, {data['name']}! Вы сохранены. /start — меню."
        )
    else:
        await callback.message.edit_text("Отменил. /start — меню.")
    await state.clear()
    await callback.answer()