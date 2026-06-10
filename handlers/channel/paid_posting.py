from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types.reply_keyboard_remove import ReplyKeyboardRemove
from config import CHANNEL_ID, PAYMENT_TOKEN

paid_post_router = Router()


class PostStates(StatesGroup):
    waiting_payment = State()
    waiting_post = State()


PRICE = 10000  # сумма в копейках (100.00 ₽)


# Начало публикации
@paid_post_router.message(F.text == "📝 Оплатить пост")
async def start_post(message: types.Message, state: FSMContext):
    await state.set_state(PostStates.waiting_payment)
    await state.update_data(user_id=message.from_user.id)
    await message.answer(
        "🧾 Тестовая оплата:\n"
        "💳 Карта: 4242 4242 4242 4242\n"
        "📅 MM/YY: 12/34\n"
        "🔒 CVC: 123\n\n"
        "💰 Стоимость публикации: 100 ₽"
    )
    await message.answer_invoice(
        title="Публикация поста",
        description="Опубликовать пост в канале. Стоимость: 100 ₽",
        payload="post_payment",  # payload нужен для проверки успешной оплаты
        provider_token=PAYMENT_TOKEN,
        currency="RUB",
        prices=[types.LabeledPrice(label="Публикация поста", amount=PRICE)],
    )


# Обработка успешной оплаты
@paid_post_router.pre_checkout_query()
async def process_pre_checkout(query: types.PreCheckoutQuery):
    # Подтверждаем, что готовы принять платёж
    await query.answer(ok=True)


@paid_post_router.message(F.content_type == types.ContentType.SUCCESSFUL_PAYMENT)
async def process_payment(message: types.Message, state: FSMContext):
    await state.set_state(PostStates.waiting_post)
    await message.answer(
        "💳 Оплата прошла успешно! Пришлите текст или фото для публикации в канал:\n",
        reply_markup=ReplyKeyboardRemove(),
    )


# Получение поста
@paid_post_router.message(PostStates.waiting_post)
async def receive_post(message: types.Message, state: FSMContext):
    await state.clear()

    # Публикация в канал
    if message.text:
        await message.bot.send_message(CHANNEL_ID, message.text)
    elif message.photo:
        await message.bot.send_photo(
            CHANNEL_ID, message.photo[-1].file_id, caption=message.caption or ""
        )
    elif message.video:
        await message.bot.send_video(
            CHANNEL_ID, message.video.file_id, caption=message.caption or ""
        )
    else:
        await message.answer("❌ Тип сообщения не поддерживается для публикации.")
        return

    await message.answer(
        "✅ Ваш пост успешно опубликован в канале!",
        message_effect_id="5046509860389126442",
    )
