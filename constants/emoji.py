from dataclasses import dataclass
from aiogram.types import RichTextCustomEmoji

@dataclass(frozen=True)
class Emoji:
    custom_id: str
    fallback: str

    def html(self) -> str:
        return (
            f'<tg-emoji emoji-id="{self.custom_id}">'
            f"{self.fallback}"
            "</tg-emoji>"
        )

    def rich(self) -> RichTextCustomEmoji:
        return RichTextCustomEmoji(
            custom_emoji_id=self.custom_id,
            alternative_text=self.fallback,
        )


HI = Emoji("5458904472598095631", "👋")  # приветственное сообщение

# ГЛАВНОЕ МЕНЮ
BUSINESS = Emoji("5967389567781703494", "💼")  # кнопка Для бизнеса
CHANNEL = Emoji("5771695636411847302", "📢")  # кнопка Для владельцев каналов
LINK = Emoji("6028171274939797252", "🔗")  # кнопка Ссылка на kwork

LINK_DESC = Emoji("5271604874419647061", "🔗")  # описание ссылки на kwork

# БИЗНЕС МЕНЮ
APPOINTMENT = Emoji("5985774024968379294", "📝")  # кнопка Оставить заявку
CATALOG = Emoji("5904462880941545555", "")  # кнопка Каталог услуг
FAQ = Emoji("6030848053177486888", "❓")  # FAQ(вопросик)
INFO = Emoji("6028435952299413210", "")  # значок информации

# КАНАЛА МЕНЮ
CHECK_SUB = Emoji("5920052658743283381", "")  # кнопка Проверить подписку
PAY = Emoji("5769126056262898415", "")  # кнопка Оплатить пост

# ОПИСАНИЯ
BUSINESS_DESC = Emoji("5244837092042750681", "💼")  # описание Для бизнеса
ANTISPAM_DESC = Emoji("5251203410396458957", "🛡")  # описание антиспама
APPOINTMENT_DESC = Emoji("5212959359440527136", "📝")  # описание заявки
CANCEL_DESC = Emoji("5399849634350768407", "❌")  # описание отмены действия
CHECK_DESC = Emoji("5332801398109120907", "📝")  # описание подтверждения заявки
SEND_DESC = Emoji("5774022692642492953", "✅")  # описание отправки
ERROR = Emoji("5399849634350768407", "⚠️")  # описание ошибка
SUCCESS = Emoji("5980930633298350051", "✅")  # описание успех
CHANNEL_DESC = Emoji("5424818078833715060", "📢")  # описание для каналов
PAYMENT_DESC = Emoji("5985379274524202415", "💳")  # описание платежной информации
PAYMENT_SUCCESS = Emoji("5206607081334906820", "ℹ️")  # описание

# ИНЛАЙН ДЕЙСТВИЯ
ADD = Emoji("5775937998948404844", "➕")  # кнопка добавить
DELETE = Emoji("5879896690210639947","🗑")  # кнопка удалить
UPDATE = Emoji("5879841310902324730","✏️")  # кнопка изменения
CANCEL = Emoji("5778527486270770928", "❌")  # кнопка отмены действия
BACK = Emoji("5960671702059848143", "⬅️")  # кнопка возврата на 1 шаг
SEND = Emoji("5774022692642492953", "✅")  # кнопка отправки
SUBSCRIBE = Emoji("5920090136627908485", "➕")  # кнопка Подписаться
FOLLOW = Emoji("5372917041193828849", "")  # кнопка Перейти 

# ПРОЧЕЕ

CONTACT = Emoji("6037418554276452311", "📱")  # кнопка отправки контакта

