from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import CallbackQuery

from keyboards.menus.appointments_kb import (
    get_appointments_date_menu,
    get_appointments_time_menu,
    get_back_button,
)
from keyboards.menus.business_main_menu_kb import get_business_main_menu


appointment_router = Router()


# Состояния записи на приём
class AppointmentStates(StatesGroup):
    date = State()
    time = State()
    note = State()


# Старт записи
@appointment_router.message(F.text == "📅 Записаться на приём")
async def start_appointment(message: types.Message, state: FSMContext):
    await state.set_state(AppointmentStates.date)
    await message.answer(
        "Выберите дату для приёма:", reply_markup=get_appointments_date_menu()
    )


# Обработка выбора даты
@appointment_router.callback_query(F.data.startswith("app_date_"))
async def process_date(call: CallbackQuery, state: FSMContext):
    date_option = call.data.split("_")[-1]
    date_map = {
        "today": "Сегодня",
        "tomorrow": "Завтра",
        "3days": "Через 3 дня",
    }
    await state.update_data(date=date_map.get(date_option, "Не указано"))
    await state.set_state(AppointmentStates.time)
    await call.message.edit_text(
        "Выберите время приёма:", reply_markup=get_appointments_time_menu()
    )


# Обработка выбора времени
@appointment_router.callback_query(F.data.startswith("app_time_"))
async def process_time(call: CallbackQuery, state: FSMContext):
    time_option = call.data.split("_")[-1]
    time_map = {
        "10": "10:00",
        "14": "14:00",
        "18": "18:00",
    }
    await state.update_data(time=time_map.get(time_option, "Не указано"))
    await state.set_state(AppointmentStates.note)

    await call.message.edit_text(
        "💬 Есть ли особые пожелания или комментарии к визиту?\n"
        "(Введите текст или напишите 'нет')",
        reply_markup=get_back_button(),
    )


# Возврат на предыдущие шаги
@appointment_router.callback_query(F.data.startswith("app_back_"))
async def go_back(call: CallbackQuery, state: FSMContext):
    step = call.data.split("_")[-1]

    if step == "date":
        await state.set_state(AppointmentStates.date)
        await call.message.edit_text(
            "Выберите дату для приёма:", reply_markup=get_appointments_date_menu()
        )

    elif step == "time":
        await state.set_state(AppointmentStates.time)
        await call.message.edit_text(
            "Выберите время приёма:", reply_markup=get_appointments_time_menu()
        )


# Получение комментария
@appointment_router.message(AppointmentStates.note)
async def process_note(message: types.Message, state: FSMContext):
    await state.update_data(note=message.text)
    data = await state.get_data()
    await state.clear()

    appointment_info = (
        f"📋 Запись оформлена!\n\n"
        f"📅 Дата: {data['date']}\n"
        f"⏰ Время: {data['time']}\n"
        f"💬 Комментарий: {data['note']}"
    )

    await message.answer(appointment_info)

    await message.answer(
        "Что хотите сделать дальше?", reply_markup=get_business_main_menu()
    )
