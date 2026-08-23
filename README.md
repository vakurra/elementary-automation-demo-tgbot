# TG Elementary Automation Showcase Bot
Telegram-бот для демонстрации типовых сценариев автоматизации бизнеса и Telegram-каналов.

Проект используется как интерактивное портфолио и демонстрирует возможности Telegram-ботов для решения распространённых задач:
приёма заявок, записи клиентов, автоматизации работы каналов и обработки пользовательских запросов.

## Реализованные сценарии
### Бизнес
- Приём заявок на услуги
- Онлайн-запись на консультацию или встречу
### Telegram-каналы
- Проверка подписки на канал
- Платное размещение постов

## Требования
- Создать `.env`-файл для хранения переменных окружения `BOT_TOKEN`, `ADMIN_ID`, `CHANNEL_ID`, `PAYMENT_TOKEN`

## Пример .env-файла
```
BOT_TOKEN="your_bot_token"
ADMIN_ID="your_tg_id"
CHANNEL_ID="your_channel_id"
PAYMENT_TOKEN="your_payment_token"
```

## Запуск
```bash
docker compose up -f docker-compose.prod.yml --build
```

## Используемые технологии
- python
- aiogram

## Demo
Протестировать работу бота можно здесь:

https://t.me/elementary128_bot
