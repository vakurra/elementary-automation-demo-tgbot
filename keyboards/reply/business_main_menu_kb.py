from keyboards.builders import get_reply_keyboard
from constants import emoji

business_main_menu_reply_kb = get_reply_keyboard(
    buttons={
        "Оставить заявку": ("success", emoji.APPOINTMENT),
        "Каталог услуг": (None, emoji.CATALOG),
        "О нас": (None, emoji.INFO),
        "Назад в главное меню": ("danger", emoji.BACK),
    },
    placeholder="Выберите кнопку",
    sizes=(1, 2, 1),
    )

