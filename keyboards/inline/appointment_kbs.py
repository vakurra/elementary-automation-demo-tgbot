from keyboards.builders import get_inline_keyboard
from constants import emoji


name_inline_kb = get_inline_keyboard(
    buttons={
        "Отмена": (
            "appointment:cancel",
            "danger",
            emoji.CANCEL,
        ),
    },
)


phone_inline_kb = get_inline_keyboard(
    buttons={
        "Назад": (
            "appointment:back:name",
            None,
            emoji.BACK,
        ),
        "Отмена": (
            "appointment:cancel",
            "danger",
            emoji.CANCEL,
        ),
    },
    sizes=(1, 1),
)


description_inline_kb = get_inline_keyboard(
    buttons={
        "Назад": (
            "appointment:back:phone",
            None,
            emoji.BACK,
        ),
        "Отмена": (
            "appointment:cancel",
            "danger",
            emoji.CANCEL,
        ),
    },
    sizes=(1, 1),
)


confirm_inline_kb = get_inline_keyboard(
    buttons={
        "Назад": (
            "appointment:back:description",
            None,
            emoji.BACK,
        ),
        "Отправить": (
            "appointment:send",
            "success",
            emoji.SEND,
        ),
    },
    sizes=(1, 1),
)
