from aiogram import F, Router
from aiogram.methods import SendRichMessage
from aiogram.types import InputRichMessage, Message
from aiogram.filters import Command


catalog_router = Router()

services = [
    {
        "name": "Услуга 1",
        "price": 1500,
        "duration": "1 день",
        "description": "Описание 1",
    },
    {
        "name": "Услуга 2",
        "price": 3000,
        "duration": "2 дня",
        "description": "Описание 2",
    },
    {
        "name": "Услуга N",
        "price": 19990,
        "duration": "7 дней",
        "description": "Описание N",
    },
]

@catalog_router.message(Command("services"))
@catalog_router.message(F.text == "Каталог услуг")
async def catalog_handler(message: Message) -> None:
    """Отправляет каталог услуг"""

    rich_markdown = [
        "## Каталог услуг",
        "",
        "| Услуга | Цена | Срок | Описание |",
        "|:------:|:----:|:----:|:--------:|",
    ]

    for service in services:
        rich_markdown.append(
            f"| {service["name"]} | {service["price"]} ₽ | {service["duration"]} | {service["description"]} |"
        )

    await message.bot(
        SendRichMessage(
            chat_id=message.chat.id,
            rich_message=InputRichMessage(
                markdown="\n".join(rich_markdown),
            ),
        )
    )