from keyboards.builders import get_inline_keyboard
from constants import emoji


check_sub_inline_kb = get_inline_keyboard(
    buttons={
        "Подписаться на канал": (
            "https://t.me/+Do_lGPNNIf0wYTNi",
            "success",
            emoji.SUBSCRIBE,
        ),
    },
)
