from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from keyboards.reply.business_main_menu_kb import business_main_menu_reply_kb
from services.text_service import TextService

business_router = Router()


# Бизнес меню
@business_router.message(Command("business"))
@business_router.message(F.text == "Для бизнеса")
async def business_command(message: Message, text: TextService):

    await message.answer(text("business-desc"), reply_markup=business_main_menu_reply_kb)
