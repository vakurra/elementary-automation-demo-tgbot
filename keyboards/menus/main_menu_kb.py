from keyboards.inline import get_inline_keyboard
from keyboards.reply import get_reply_keyboard


def get_main_menu():
    buttons = ["💼 Для бизнеса", "📢 Для владельцев каналов", "🔗 Ссылка на Kwork"]
    return get_reply_keyboard(*buttons, placeholder="Выберите кнопку", sizes=(2, 1))
