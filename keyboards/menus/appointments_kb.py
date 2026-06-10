from keyboards.inline import get_inline_keyboard
from keyboards.reply import get_reply_keyboard


def get_appointments_date_menu():
    buttons = {
        "📆 Сегодня": "app_date_today",
        "📅 Завтра": "app_date_tomorrow",
        "🗓️ Через 3 дня": "app_date_3days",
    }

    return get_inline_keyboard(buttons=buttons, sizes=(3,))


def get_appointments_time_menu():
    buttons = {
        "⏰ 10:00": "app_time_10",
        "⏰ 14:00": "app_time_14",
        "⏰ 18:00": "app_time_18",
        "🔙 Назад": "app_back_date",
    }

    return get_inline_keyboard(buttons=buttons, sizes=(3, 1))


def get_back_button():
    return get_inline_keyboard(buttons={"🔙 Назад": "app_back_time"})
