from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    LabeledPrice,
    Message,
    PreCheckoutQuery,
    ReplyKeyboardRemove,
)

from config import CHANNEL_ID, PAYMENT_TOKEN
from services.text_service import TextService


paid_post_router = Router()

PRICE = 10_000  # 100 ₽


class PostStates(StatesGroup):
    waiting_payment = State()
    waiting_post = State()


@paid_post_router.message(F.text == "Оплатить пост")
async def start_post(message: Message, state: FSMContext, text: TextService) -> None:
    """Начинает оплату публикации."""

    await state.set_state(PostStates.waiting_payment)
    await message.answer(text("paid-post-payment-info"))

    await message.answer_invoice(
        title=text("paid-post-title"),
        description=text("paid-post-description"),
        payload="post_payment",
        provider_token=PAYMENT_TOKEN,
        currency="RUB",
        prices=[
            LabeledPrice(
                label=text("paid-post-label"),
                amount=PRICE,
            )
        ],
    )


@paid_post_router.pre_checkout_query()
async def process_pre_checkout(query: PreCheckoutQuery) -> None:
    """Подтверждает возможность принять платеж."""

    await query.answer(ok=True)


@paid_post_router.message(F.successful_payment)
async def process_payment(message: Message, state: FSMContext, text: TextService) -> None:
    """Обрабатывает успешную оплату."""

    await state.set_state(PostStates.waiting_post)
    await message.answer(text("paid-post-send"), reply_markup=ReplyKeyboardRemove())


@paid_post_router.message(PostStates.waiting_post)
async def receive_post(message: Message, state: FSMContext, text: TextService) -> None:
    """Публикует оплаченный пост."""

    if message.text:
        await message.bot.send_message(chat_id=CHANNEL_ID, text=message.text)

    elif message.photo:
        await message.bot.send_photo(
            chat_id=CHANNEL_ID,
            photo=message.photo[-1].file_id,
            caption=message.caption,
        )

    elif message.video:
        await message.bot.send_video(
            chat_id=CHANNEL_ID,
            video=message.video.file_id,
            caption=message.caption,
        )

    else:
        await message.answer(text("unsupported-post"))
        return

    await state.clear()
    await message.answer(text("paid-post-success"))