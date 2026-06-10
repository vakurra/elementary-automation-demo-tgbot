from aiogram import types, Router, F
from keyboards.menus.check_sub_kb import get_subscribe_menu
from keyboards.menus.channel_main_menu_kb import get_channel_main_menu
from config import CHANNEL_ID

channel_check_sub_router = Router()


# Общая функция проверки
async def _check_subscription(user_id: int, bot):
    try:
        member = await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        return member.status in ["member", "administrator", "creator"]
    except Exception:
        return False


# Обработка обычного сообщения
@channel_check_sub_router.message(F.text == "✅ Проверить подписку")
async def check_subscription_message(message: types.Message):
    is_subscribed = await _check_subscription(message.from_user.id, message.bot)

    if is_subscribed:
        await message.answer(
            "✅ Вы подписаны! Тогда получите это сообщение, которое недоступно обычным пользователям.",
            reply_markup=get_channel_main_menu(),
        )
    else:
        await message.answer(
            "⚠️ Чтобы пользоваться ботом, подпишитесь на канал и повторите попытку.",
            reply_markup=get_subscribe_menu(),
        )


# Обработка нажатия на «Повторить попытку»
@channel_check_sub_router.callback_query(F.data == "check_again")
async def check_subscription_callback(callback: types.CallbackQuery):
    is_subscribed = await _check_subscription(
        callback.from_user.id, callback.message.bot
    )

    if is_subscribed:
        await callback.message.edit_text("✅ Вы подписаны! Спасибо ❤️")
    else:
        await callback.message.answer(
            "⚠️ Всё ещё не вижу подписки. Убедитесь, что вы подписались и попробуйте снова.",
            reply_markup=get_subscribe_menu(),
        )
