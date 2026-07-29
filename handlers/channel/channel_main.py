from aiogram import types, Router, F
from aiogram.filters import Command

from keyboards.reply.channel_main_menu_kb import channel_main_menu_reply_kb
from services.text_service import TextService


channel_router = Router()


# Меню для владельцев каналов
@channel_router.message(Command("channel"))
@channel_router.message(F.text == "Для владельцев каналов")
async def channel_command(message: types.Message, text: TextService):
    
    await message.answer(text("channel-welcome"), reply_markup=channel_main_menu_reply_kb)
