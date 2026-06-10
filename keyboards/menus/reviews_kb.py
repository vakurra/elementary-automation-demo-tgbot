from keyboards.inline import get_inline_keyboard
from keyboards.reply import get_reply_keyboard


def get_reviews_timely_menu():
    buttons = {
        "✅ Да": "review_timely_yes",
        "❌ Нет": "review_timely_no",
    }

    return get_inline_keyboard(buttons=buttons, sizes=(3,))


def get_reviews_quality_menu():
    buttons = {
        "1️⃣": "review_quality_1",
        "2️⃣": "review_quality_2",
        "3️⃣": "review_quality_3",
        "4️⃣": "review_quality_4",
        "5️⃣": "review_quality_5",
        "🔙 Назад": "review_back_timely",
    }

    return get_inline_keyboard(buttons=buttons, sizes=(5, 1))


def get_back_quality():
    return get_inline_keyboard(buttons={"🔙 Назад": "review_back_quality"}, sizes=(1,))
