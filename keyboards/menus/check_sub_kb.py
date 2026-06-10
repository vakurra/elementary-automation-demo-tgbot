from keyboards.inline import get_inline_keyboard
from keyboards.reply import get_reply_keyboard


def get_subscribe_menu():
    buttons = {
        "➕ Подписаться на канал": "https://t.me/+Do_lGPNNIf0wYTNi",
        "✅ Повторить попытку": "check_again",
    }

    return get_inline_keyboard(buttons=buttons, sizes=(1, 1))
