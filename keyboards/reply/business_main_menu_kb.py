from keyboards.builders import get_reply_keyboard
from constants import emoji

business_main_menu_reply_kb = get_reply_keyboard(
    buttons={
        "Каталог услуг": ("success", emoji.CATALOG),
        "Оставить заявку": ("success", emoji.APPOINTMENT),
        "Назад в главное меню": (None, emoji.BACK),
    },
    placeholder="Выберите кнопку",
    sizes=(2, 1),
    )

