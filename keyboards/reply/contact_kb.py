from keyboards.builders import get_reply_keyboard
from constants import emoji


contact_reply_kb = get_reply_keyboard(
    buttons={
        "Поделиться контактом": ("primary", emoji.CONTACT)
    },
    request_contact=0,
    sizes=(1,),
)