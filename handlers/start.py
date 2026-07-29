from aiogram import types, Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from keyboards.reply.main_menu_kb import main_menu_reply_kb
from services.text_service import TextService


start_router = Router()


# Главное меню
@start_router.message(Command("start"))
@start_router.message(F.text == "Назад в главное меню")
async def start_command(message: Message, state: FSMContext, text: TextService):

    answer = text("start-welcome", name=message.from_user.first_name)
    await message.answer(answer, reply_markup=main_menu_reply_kb)
