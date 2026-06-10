from aiogram import types, Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from keyboards.menus.main_menu_kb import get_main_menu


start_router = Router()


# Главное меню
@start_router.message(Command("start"))
@start_router.message(F.text == "🔙 Назад в главное меню")
async def start_command(message: types.Message, state: FSMContext):
    first_name = message.from_user.first_name
    await state.clear()
    reply_markup = get_main_menu()
    await message.answer(
        f"Привет, {first_name}! Это Элементарный бот, вот для чего я нужен:",
        reply_markup=reply_markup,
    )
