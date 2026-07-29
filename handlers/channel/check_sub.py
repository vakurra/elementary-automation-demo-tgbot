from aiogram import F, Router
from aiogram.types import CallbackQuery, Message

from config import CHANNEL_ID
from keyboards.inline.check_sub_kb import check_sub_inline_kb
from keyboards.reply.channel_main_menu_kb import channel_main_menu_reply_kb
from services.text_service import TextService


channel_check_sub_router = Router()


async def check_subscription(user_id: int, bot) -> bool:
    """Проверяет, подписан ли пользователь на канал."""

    try:
        member = await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        return member.status in {"member", "administrator", "creator"}
    except Exception:
        return False


@channel_check_sub_router.message(F.text == "Проверить подписку")
async def check_subscription_message(message: Message, text: TextService) -> None:
    """Проверяет подписку по кнопке меню."""

    if await check_subscription(message.from_user.id, message.bot):
        await message.answer(text("subscription-success"), reply_markup=channel_main_menu_reply_kb)
    else:
        await message.answer(text("subscription-failed"), reply_markup=check_sub_inline_kb)
