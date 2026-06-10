from aiogram import types, Router, F
from aiogram.filters import Command

from keyboards.menus.channel_main_menu_kb import get_channel_main_menu

channel_router = Router()


# Меню для владельцев каналов
@channel_router.message(Command("channel"))
@channel_router.message(F.text == "📢 Для владельцев каналов")
async def channel_command(message: types.Message):
    await message.answer(
        "Возможности для владельцев каналов:", reply_markup=get_channel_main_menu()
    )
