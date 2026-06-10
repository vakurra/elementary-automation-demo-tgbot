from keyboards.inline import get_inline_keyboard
from keyboards.reply import get_reply_keyboard


def get_business_main_menu():
    buttons = [
        "📝 Написать отзыв",
        "🛒 Оформить заказ",
        "📅 Записаться на приём",
        "🔙 Назад в главное меню",
    ]

    return get_reply_keyboard(
        *buttons, placeholder="Выберите кнопку", sizes=(2, 1, 1), one_time_keyboard=True
    )
