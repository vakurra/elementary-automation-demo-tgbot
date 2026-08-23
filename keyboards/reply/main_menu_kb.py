from keyboards.builders import get_reply_keyboard
from constants import emoji

main_menu_reply_kb = get_reply_keyboard(
    buttons={
        "Для бизнеса": ("success", emoji.BUSINESS),
        "FAQ": (None, emoji.FAQ),
        "Для каналов": ("success", emoji.CHANNEL),
        "Ссылка на Kwork": ("primary", emoji.LINK),
    },
    placeholder="Выберите кнопку",
    sizes=(3, 1),
)
