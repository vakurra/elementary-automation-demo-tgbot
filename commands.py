from aiogram import Bot
from aiogram.types import BotCommand


# Список доступных команд
bot_commands = [
    BotCommand(command="start", description="Начать работу с ботом"),
    BotCommand(command="kwork", description="Получить ссылку на kwork"),
    BotCommand(command="business", description="Функционал, полезный бизнесу"),
    BotCommand(command="channel", description="Функционал для владельцов каналов"),
]


async def set_bot_commands(bot: Bot):
    await bot.set_my_commands(bot_commands)
