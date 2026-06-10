import asyncio

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from config import BOT_TOKEN
from commands import set_bot_commands
from handlers import routers

# Бот
bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

# Роутеры
for router in routers:
    dp.include_router(router)


async def main():
    try:
        await bot.delete_webhook(drop_pending_updates=True)
        await set_bot_commands(bot)
        await dp.start_polling(bot)
    except:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
