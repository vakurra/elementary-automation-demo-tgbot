from keyboards.builders import get_reply_keyboard
from constants import emoji

main_menu_reply_kb = get_reply_keyboard(
    buttons={
        "Для бизнеса": (None, emoji.BUSINESS),
        "Для владельцев каналов": (None, emoji.CHANNEL),
        "Ссылка на Kwork": ("primary", emoji.LINK),
    },
    placeholder="Выберите кнопку",
    sizes=(2, 1),
)
