from handlers.start import start_router
from handlers.kwork import kwork_router

# business
from handlers.business.business_main import business_router
from handlers.business.reviews import review_router
from handlers.business.orders import order_router
from handlers.business.appointments import appointment_router

# channel
from handlers.channel.channel_main import channel_router
from handlers.channel.channel_faq import channel_faq_router
from handlers.channel.analyze import analyze_router
from handlers.channel.posting import posting_router
from handlers.channel.check_sub import channel_check_sub_router
from handlers.channel.paid_posting import paid_post_router

# Список роутеров
routers = [
    start_router,
    kwork_router,
    business_router,
    review_router,
    order_router,
    appointment_router,
    channel_router,
    channel_faq_router,
    analyze_router,
    posting_router,
    channel_check_sub_router,
    paid_post_router,
]
