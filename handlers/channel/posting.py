import re
from aiogram import types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

from keyboards.menus.posting_kb import get_posting_time_menu, get_posting_freq_menu
from keyboards.menus.channel_main_menu_kb import get_channel_main_menu

posting_router = Router()


# Состояния для регулярного постинга
class PostingStates(StatesGroup):
    waiting_for_post = State()
    waiting_for_time = State()
    waiting_for_frequency = State()


@posting_router.message(F.text == "🔁 Регулярный постинг")
async def start_posting(message: types.Message, state: FSMContext):
    """Запрашивает текст поста"""
    await state.set_state(PostingStates.waiting_for_post)
    await message.answer(
        "✍️ Отправьте текст поста, который вы хотите публиковать регулярно:"
    )


@posting_router.message(PostingStates.waiting_for_post)
async def get_post_text(message: types.Message, state: FSMContext):
    """Сохраняет текст поста и спрашивает время публикации"""
    await state.update_data(post_text=message.text)
    await state.set_state(PostingStates.waiting_for_time)
    await message.answer(
        "⏰ Выберите время публикации:", reply_markup=get_posting_time_menu()
    )


@posting_router.callback_query(F.data.startswith("posting_time_"))
async def get_post_time(call: types.CallbackQuery, state: FSMContext):
    """Сохраняет выбранное время и спрашивает частоту"""
    time_selected = call.data.split("_")[-1]
    time_map = {"08": "08:00", "12": "12:00", "18": "18:00"}
    await state.update_data(post_time=time_map.get(time_selected, "не указано"))
    await state.set_state(PostingStates.waiting_for_frequency)
    await call.message.edit_text(
        "🔁 Выберите частоту публикации:", reply_markup=get_posting_freq_menu()
    )


@posting_router.callback_query(F.data.startswith("posting_freq_"))
async def get_post_frequency(call: types.CallbackQuery, state: FSMContext):
    """Сохраняет частоту и завершает процесс"""
    freq_key = call.data.split("_")[-1]
    freq_map = {
        "daily": "Каждый день",
        "2days": "Через день",
        "weekly": "Раз в неделю",
    }
    await state.update_data(frequency=freq_map.get(freq_key, "не указано"))
    data = await state.get_data()
    await state.clear()

    confirmation_text = (
        f"✅ Пост запланирован (демо)!\n\n"
        f"✍️ Текст поста: {data['post_text']}\n"
        f"⏰ Время публикации: {data['post_time']}\n"
        f"🔁 Частота: {data['frequency']}\n\n"
        f"⚠️ Это демонстрация работы бота. Поэтому"
        f" самого постинга сейчас никуда не происходит"
    )

    await call.message.edit_text(confirmation_text)

    # Возврат в меню владельцев каналов
    await call.message.answer(
        "Выберите следующее действие:", reply_markup=get_channel_main_menu()
    )


# Обработка кнопок "Назад"
@posting_router.callback_query(F.data.startswith("posting_back_"))
async def go_back(call: types.CallbackQuery, state: FSMContext):
    step = call.data.split("_")[-1]

    if step == "post":
        await state.set_state(PostingStates.waiting_for_post)
        await call.message.edit_text(
            "✍️ Отправьте текст поста, который вы хотите публиковать регулярно:"
        )
    elif step == "time":
        await state.set_state(PostingStates.waiting_for_time)
        await call.message.edit_text(
            "⏰ Выберите время публикации:", reply_markup=get_posting_time_menu()
        )
