from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import CallbackQuery

from keyboards.menus.orders_kb import (
    get_orders_type_menu,
    get_orders_time_menu,
    get_back_button,
)
from keyboards.menus.business_main_menu_kb import get_business_main_menu


order_router = Router()


# Состояния оформления заказа
class OrderStates(StatesGroup):
    service = State()
    deadline = State()
    details = State()


# Старт оформления заказа
@order_router.message(F.text == "🛒 Оформить заказ")
async def start_order(message: types.Message, state: FSMContext):
    await state.set_state(OrderStates.service)
    await message.answer("📦 Выберите тип услуги:", reply_markup=get_orders_type_menu())


# Обработка выбора услуги
@order_router.callback_query(F.data.startswith("order_service_"))
async def process_service(call: CallbackQuery, state: FSMContext):
    service = call.data.split("_")[-1]
    service_map = {"design": "Дизайн", "dev": "Разработка", "copy": "Копирайтинг"}
    await state.update_data(service=service_map.get(service, "Неизвестно"))

    await state.set_state(OrderStates.deadline)
    await call.message.edit_text(
        "⏰ Укажите желаемый срок выполнения:", reply_markup=get_orders_time_menu()
    )


# Обработка выбора срока
@order_router.callback_query(F.data.startswith("order_deadline_"))
async def process_deadline(call: CallbackQuery, state: FSMContext):
    deadline = call.data.split("_")[-1]
    await state.update_data(deadline=deadline)

    await state.set_state(OrderStates.details)
    await call.message.edit_text(
        "📝 Опишите детали вашего заказа (введите текст):",
        reply_markup=get_back_button(),
    )


# Возврат на предыдущие шаги
@order_router.callback_query(F.data.startswith("order_back_"))
async def go_back(call: CallbackQuery, state: FSMContext):
    step = call.data.split("_")[-1]

    if step == "service":
        await state.set_state(OrderStates.service)
        await call.message.edit_text(
            "📦 Выберите тип услуги:", reply_markup=get_orders_type_menu()
        )

    elif step == "deadline":
        await state.set_state(OrderStates.deadline)
        await call.message.edit_text(
            "⏰ Укажите желаемый срок выполнения:", reply_markup=get_orders_time_menu()
        )


# Обработка ввода деталей
@order_router.message(OrderStates.details)
async def process_details(message: types.Message, state: FSMContext):
    await state.update_data(details=message.text)
    data = await state.get_data()
    await state.clear()

    order_info = (
        f"✅ Заказ передан администратору!\n\n"
        f"📦 Услуга: {data['service']}\n"
        f"⏰ Срок: {data['deadline']} дн.\n"
        f"📝 Детали: {data['details']}"
    )

    await message.answer(order_info)
    await message.answer(
        "Что хотите сделать дальше?", reply_markup=get_business_main_menu()
    )
