from aiogram import types, Router, F

from keyboards.menus.channel_main_menu_kb import get_channel_main_menu

channel_faq_router = Router()


# FAQ / Инструкция для владельцев каналов
@channel_faq_router.message(F.text == "❓ FAQ / Инструкция")
async def channel_faq(message: types.Message):
    faq_text = (
        "❓ FAQ — Быстрые инструкции для владельцев каналов\n\n"
        "📌 Основное\n"
        "• Бот может публиковать сообщения в канал только если он добавлен в администраторы"
        '  с правом "Публиковать сообщения".\n\n'
        '"🔁 Регулярный постинг"\n• Подойдет, если вам нужно не только отложить публикацию,'
        " но и делать ее регулярно(например, каждый день в 9:00)\n\n"
        '"📊 Анализ поста"\n'
        "• Простейший анализ поста (символы, слова, эмодзи) и советы по улучшению.\n\n"
        '"✅ Проверить подписку"\n'
        "• Проверить подписку у пользователя для выдачи приватного контента\n\n"
        '"📝 Оплатить пост"\n'
        "• Сделать платный пост в ваш канал\n\n"
    )

    await message.answer(faq_text)
    await message.answer("Выберите действие:", reply_markup=get_channel_main_menu())
