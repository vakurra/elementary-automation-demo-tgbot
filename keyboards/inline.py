from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import Dict, Tuple


def get_inline_keyboard(*, buttons: Dict[str, str], sizes: Tuple[int] = (2,)):

    builder = InlineKeyboardBuilder()

    for text, data in buttons.items():
        if data.startswith("http://") or data.startswith("https://"):
            builder.add(InlineKeyboardButton(text=text, url=data))
        else:
            builder.add(InlineKeyboardButton(text=text, callback_data=data))

    return builder.adjust(*sizes).as_markup()
