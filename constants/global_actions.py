from commands import bot_commands


BOT_COMMANDS = {
    f"/{command.command}"
    for command in bot_commands
}


MENUS_ACTIONS = {
    "Для бизнеса",
    "Для владельцев каналов",
    "Ссылка на Kwork",
    "Каталог услуг",
    "Оставить заявку",
    "Назад в главное меню",
    "Поделиться контактом",
    "Проверить подписку",
    "Оплатить пост",
}


GLOBAL_ACTIONS = BOT_COMMANDS | MENUS_ACTIONS
