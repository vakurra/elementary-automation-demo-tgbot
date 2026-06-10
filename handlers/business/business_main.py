from aiogram import types, Router, F
from aiogram.filters import Command

from keyboards.menus.business_main_menu_kb import get_business_main_menu


business_router = Router()


# Бизнес меню
@business_router.message(Command("business"))
@business_router.message(F.text == "💼 Для бизнеса")
async def business_command(message: types.Message):
    reply_markup = get_business_main_menu()
    await message.answer(
        f"Вот как я могу помочь малому бизнесу:", reply_markup=reply_markup
    )
