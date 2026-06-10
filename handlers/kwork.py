from aiogram import types, Router, F
from aiogram.filters import Command

from keyboards.menus.main_menu_kb import get_main_menu


kwork_router = Router()


# Ссылка на kwork
@kwork_router.message(Command("kwork"))
@kwork_router.message(F.text == "🔗 Ссылка на Kwork")
async def kwork_command(message: types.Message):
    first_name = message.from_user.first_name
    kwork_link = (
        "https://kwork.ru/script-programming/40430092/telegram-bot-elementarniy"
    )
    await message.answer(
        f"<b>{first_name}, буду ждать твоего заказа по этой ссылке!</b>\n{kwork_link}",
        reply_markup=get_main_menu(),
    )
