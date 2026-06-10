from keyboards.inline import get_inline_keyboard
from keyboards.reply import get_reply_keyboard


def get_posting_time_menu():
    buttons = {
        "08:00": "posting_time_08",
        "12:00": "posting_time_12",
        "18:00": "posting_time_18",
        "🔙 Назад": "posting_back_post",
    }

    return get_inline_keyboard(buttons=buttons, sizes=(3, 1))


def get_posting_freq_menu():
    buttons = {
        "Каждый день": "posting_freq_daily",
        "Через день": "posting_freq_2days",
        "Раз в неделю": "posting_freq_weekly",
        "🔙 Назад": "posting_back_time",
    }

    return get_inline_keyboard(buttons=buttons, sizes=(3, 1))
