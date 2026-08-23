from keyboards.builders import get_reply_keyboard
from constants import emoji


channel_main_menu_reply_kb = get_reply_keyboard(
    buttons={
        "Проверить подписку": ("success", emoji.CHECK_SUB),
        "Оплатить пост": ("success", emoji.PAY),
        "Назад в главное меню": ("danger", emoji.BACK),
    },
    placeholder="Выберите кнопку",
    sizes=(2, 2, 1, 1),
)
