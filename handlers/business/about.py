from aiogram import F, Router
from aiogram.types import InputRichMessage, Message

from services.text_service import TextService


about_router = Router()


@about_router.message(F.text == "О нас")
async def about_handler(message: Message, text: TextService) -> None:

    loading_message = await message.answer(text("about-loading"))

    rich_message = InputRichMessage(
        blocks=[
            text.heading("about-title", size=1),
            text.paragraph("about-desc"),
            text.heading("about-services-title", size=4),
            text.paragraph("about-services-desc"),
            text.rich_list("about-services-list"),
            text.heading("about-advantages-title", size=4),
            text.rich_list("about-advantages-list"),
        ],
    )

    await message.answer_rich(rich_message)
    await loading_message.delete()