from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import InputRichMessage, Message

from keyboards.reply.main_menu_kb import main_menu_reply_kb
from services.text_service import TextService


faq_router = Router()


@faq_router.message(Command("faq"))
@faq_router.message(F.text == "FAQ")
async def faq_handler(message: Message, text: TextService) -> None:
    """Показывает инструкцию по использованию бота."""

    rich_message = InputRichMessage(
        blocks=[
            text.heading("faq-title", size=1),
            text.heading("faq-business-title", size=4),
            text.paragraph("faq-business-desc"),
            text.rich_list("faq-business-desc-list"),
            text.heading("faq-channel-title", size=4),
            text.paragraph("faq-channel-desc"),
            text.rich_list("faq-channel-desc-list"),
            text.heading("faq-kwork-title", size=4),
            text.paragraph("faq-kwork-desc"),
        ],
    )

    await message.answer_rich(rich_message, reply_markup=main_menu_reply_kb)