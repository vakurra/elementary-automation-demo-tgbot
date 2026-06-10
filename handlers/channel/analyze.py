import re
from aiogram import types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

from keyboards.menus.channel_main_menu_kb import get_channel_main_menu


analyze_router = Router()


# Состояния для анализа поста
class AnalyzeStates(StatesGroup):
    waiting_for_post = State()


@analyze_router.message(F.text == "📊 Анализ поста")
async def start_post_analysis(message: types.Message, state: FSMContext):
    """Запрашивает у пользователя текст поста для анализа"""
    await state.set_state(AnalyzeStates.waiting_for_post)
    await message.answer(
        "📋 Отправьте текст поста, а я покажу базовый анализ: длину, хештеги, эмодзи и рекомендации."
    )


@analyze_router.message(AnalyzeStates.waiting_for_post)
async def analyze_post(message: types.Message, state: FSMContext):
    """Проводит базовый анализ текста"""
    text = message.text
    await state.clear()

    # --- Анализ текста ---
    symbols = len(text)
    words = len(text.split())
    hashtags = re.findall(r"#\w+", text)
    emojis = re.findall(
        r"[\U0001F300-\U0001F6FF\U0001F900-\U0001F9FF\U0001FA70-\U0001FAFF\U0001F1E0-\U0001F1FF]",
        text,
    )

    # --- Оценка длины поста ---
    if symbols < 50:
        length_comment = (
            "🟡 Короткий пост — добавьте немного деталей, чтобы удержать внимание."
        )
    elif 50 <= symbols <= 500:
        length_comment = "🟢 Отличная длина для Telegram — читаемо и ёмко!"
    else:
        length_comment = (
            "🔴 Пост длинноват — можно разделить на 2 части или убрать лишнее."
        )

    # --- Рекомендации по содержанию ---
    recs = []
    if not hashtags:
        recs.append("Добавьте 1–3 релевантных хештега для повышения охвата.")
    if not emojis:
        recs.append(
            "Используйте 1–2 эмодзи для визуального акцента (но без излишеств)."
        )

    # --- Формирование отчёта ---
    analysis_text = (
        f"📊 *Результаты анализа поста:*\n\n"
        f"🔠 Символов: {symbols}\n"
        f"📝 Слов: {words}\n"
        f"🏷 Хештегов: {len(hashtags)} ({', '.join(hashtags) if hashtags else 'нет'})\n"
        f"😊 Эмодзи: {len(emojis)}\n\n"
        f"{length_comment}\n\n"
        + (
            "\n".join(f"💡 {r}" for r in recs)
            if recs
            else "✅ Пост сбалансирован — выглядит отлично!"
        )
    )

    await message.answer(analysis_text, parse_mode="Markdown")

    # Возврат в меню владельцев каналов
    await message.answer(
        "Выберите следующее действие:", reply_markup=get_channel_main_menu()
    )
