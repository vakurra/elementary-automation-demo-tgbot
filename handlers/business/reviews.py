from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import CallbackQuery

from keyboards.menus.reviews_kb import (
    get_reviews_timely_menu,
    get_reviews_quality_menu,
    get_back_quality,
)
from keyboards.menus.business_main_menu_kb import get_business_main_menu

review_router = Router()


# Состояния
class ReviewStates(StatesGroup):
    timeliness = State()
    quality = State()
    comment = State()


# Старт опроса
@review_router.message(F.text == "📝 Написать отзыв")
async def start_review(message: types.Message, state: FSMContext):
    await state.set_state(ReviewStates.timeliness)
    await message.answer(
        "🕒 Услуга была оказана вовремя?", reply_markup=get_reviews_timely_menu()
    )


# Ответ на "вовремя"
@review_router.callback_query(F.data.startswith("review_timely_"))
async def process_timeliness(call: CallbackQuery, state: FSMContext):
    timely = call.data.split("_")[-1]
    await state.update_data(timeliness="Да" if timely == "yes" else "Нет")
    await state.set_state(ReviewStates.quality)
    await call.message.edit_text(
        "🔧 Оцените качество услуги (1–5):", reply_markup=get_reviews_quality_menu()
    )


@review_router.callback_query(F.data.startswith("review_back_"))
async def back_to_prev(call: CallbackQuery, state: FSMContext):
    step = call.data.split("_")[-1]

    if step == "timely":
        await state.set_state(ReviewStates.timeliness)
        await call.message.edit_text(
            "🕒 Услуга была оказана вовремя?", reply_markup=get_reviews_timely_menu()
        )

    elif step == "quality":
        await state.set_state(ReviewStates.quality)
        await call.message.edit_text(
            "🔧 Оцените качество услуги (1–5):", reply_markup=get_reviews_quality_menu()
        )


# Ответ на "качество"
@review_router.callback_query(F.data.startswith("review_quality_"))
async def process_quality(call: CallbackQuery, state: FSMContext):
    quality = call.data.split("_")[-1]
    await state.update_data(quality=quality)
    await state.set_state(ReviewStates.comment)
    await call.message.edit_text(
        "💬 Оставьте ваш комментарий (введите текст):", reply_markup=get_back_quality()
    )


# Получение текста комментария
@review_router.message(ReviewStates.comment)
async def process_comment(message: types.Message, state: FSMContext):
    await state.update_data(comment=message.text)
    data = await state.get_data()
    await state.clear()

    feedback = (
        f"📥 Отзыв получен!\n\n"
        f"🕒 Вовремя: {data['timeliness']}\n"
        f"🔧 Качество: {data['quality']}/5\n"
        f"💬 Комментарий: {data['comment']}"
    )
    await message.answer(feedback)

    # Если нужно, возвращаем меню
    await message.answer("Чем ещё могу помочь?", reply_markup=get_business_main_menu())
