from keyboards.inline import get_inline_keyboard
from keyboards.reply import get_reply_keyboard


def get_orders_type_menu():
    buttons = {
        "🎨 Дизайн": "order_service_design",
        "💻 Разработка": "order_service_dev",
        "✍️ Копирайтинг": "order_service_copy",
    }

    return get_inline_keyboard(buttons=buttons, sizes=(3,))


def get_orders_time_menu():
    buttons = {
        "1 день": "order_deadline_1",
        "3 дня": "order_deadline_3",
        "5 дней": "order_deadline_5",
        "🔙 Назад": "order_back_service",
    }

    return get_inline_keyboard(buttons=buttons, sizes=(3, 1))


def get_back_button():
    return get_inline_keyboard(buttons={"🔙 Назад": "order_back_deadline"})
