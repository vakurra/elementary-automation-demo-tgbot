from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message, ReplyKeyboardRemove
from aiogram.filters import Command

from keyboards.inline.appointment_kbs import (
    name_inline_kb,
    phone_inline_kb,
    description_inline_kb,
    confirm_inline_kb,
)
from keyboards.reply.business_main_menu_kb import business_main_menu_reply_kb
from keyboards.reply.contact_kb import contact_reply_kb
from services.text_service import TextService

appointment_router = Router()

class AppointmentStates(StatesGroup):
    name = State()
    phone = State()
    description = State()
    confirm = State()


async def render_form(state: FSMContext, text: TextService) -> str:
    """Формирует текст анкеты."""

    data = await state.get_data()

    return text(
        "appointment-form",
        name=data.get("name") or "—",
        phone=data.get("phone") or "—",
        description=data.get("description") or "—",
    )


async def update_form(
    message: Message,
    state: FSMContext,
    text: str,
    reply_markup,
) -> None:
    """Обновляет анкету."""

    data = await state.get_data()

    await message.bot.edit_message_text(
        chat_id=message.chat.id,
        message_id=data["form_message_id"],
        text=text,
        reply_markup=reply_markup,
    )


async def send_prompt(
    message: Message,
    state: FSMContext,
    text: str,
    reply_markup=None,
) -> None:
    """Показывает текущий вопрос."""

    data = await state.get_data()

    if prompt_id := data.get("prompt_message_id"):
        try:
            await message.bot.delete_message(
                chat_id=message.chat.id,
                message_id=prompt_id,
            )
        except Exception:
            pass

    prompt = await message.answer(text, reply_markup=reply_markup)
    await state.update_data(prompt_message_id=prompt.message_id)


async def next_step(
    message: Message,
    state: FSMContext,
    next_state: State,
    form_text: str,
    form_keyboard,
    prompt_text: str,
    prompt_keyboard=None,
) -> None:
    """Переходит к следующему шагу."""

    await state.set_state(next_state)
    await message.delete()

    await update_form(
        message,
        state,
        form_text,
        form_keyboard,
    )

    await send_prompt(
        message,
        state,
        prompt_text,
        prompt_keyboard,
    )

@appointment_router.message(Command("appointment"))
@appointment_router.message(F.text == "Оставить заявку")
async def start_appointment(
    message: Message,
    state: FSMContext,
    text: TextService,
) -> None:
    """Начинает оформление заявки."""

    await state.set_state(AppointmentStates.name)

    form = await message.answer(
        await render_form(state, text),
        reply_markup=name_inline_kb,
    )

    await state.update_data(form_message_id=form.message_id)

    await send_prompt(
        message,
        state,
        text("appointment-question-name"),
    )


@appointment_router.message(AppointmentStates.name)
async def process_name(
    message: Message,
    state: FSMContext,
    text: TextService,
) -> None:
    """Обрабатывает имя."""

    if not message.text:
        await message.delete()

        await send_prompt(
            message,
            state,
            text("appointment-invalid-name"),
        )
        return

    await state.update_data(name=message.text.strip())

    await next_step(
        message,
        state,
        AppointmentStates.phone,
        await render_form(state, text),
        phone_inline_kb,
        text("appointment-question-phone"),
        contact_reply_kb,
    )


@appointment_router.message(AppointmentStates.phone, F.contact)
async def process_contact(
    message: Message,
    state: FSMContext,
    text: TextService,
) -> None:
    """Обрабатывает контакт."""

    await state.update_data(phone=message.contact.phone_number)

    await next_step(
        message,
        state,
        AppointmentStates.description,
        await render_form(state, text),
        description_inline_kb,
        text("appointment-question-description"),
        ReplyKeyboardRemove(),
    )


@appointment_router.message(AppointmentStates.phone)
async def process_phone(
    message: Message,
    state: FSMContext,
    text: TextService,
) -> None:
    """Обрабатывает телефон."""

    if not message.text:
        await message.delete()

        await send_prompt(
            message,
            state,
            text("appointment-invalid-phone"),
            contact_reply_kb,
        )
        return

    await state.update_data(phone=message.text.strip())

    await next_step(
        message,
        state,
        AppointmentStates.description,
        await render_form(state, text),
        description_inline_kb,
        text("appointment-question-description"),
        ReplyKeyboardRemove(),
    )


@appointment_router.message(AppointmentStates.description)
async def process_description(
    message: Message,
    state: FSMContext,
    text: TextService,
) -> None:
    """Обрабатывает описание заявки."""

    if not message.text:
        await message.delete()

        await send_prompt(
            message,
            state,
            text("appointment-invalid-description"),
        )
        return

    await state.update_data(description=message.text.strip())
    await state.set_state(AppointmentStates.confirm)
    await message.delete()
    data = await state.get_data()

    await update_form(
        message,
        state,
        text(
            "appointment-confirm",
            name=data["name"],
            phone=data["phone"],
            description=data["description"],
        ),
        confirm_inline_kb,
    )

    await send_prompt(
        message,
        state,
        text("appointment-question-confirm"),
        ReplyKeyboardRemove(),
    )


@appointment_router.callback_query(AppointmentStates.confirm, F.data == "appointment:send")
async def send_appointment(
    call: CallbackQuery,
    state: FSMContext,
    text: TextService,
) -> None:
    """Отправляет заявку."""

    data = await state.get_data()

    appointment_text = (
        "<b>Новая заявка</b>\n\n"
        f"<b>Имя:</b> {data['name']}\n"
        f"<b>Телефон:</b> {data['phone']}\n"
        f"<b>Описание:</b>\n {data['description']}\n"
    )

    await call.bot.delete_message(chat_id=call.message.chat.id, message_id=data.get("prompt_message_id"))
    await call.message.answer(text=appointment_text)
    await state.clear()
    await call.message.edit_text(text("appointment-success"))
    await call.message.answer(text("appointment-demo"), reply_markup=business_main_menu_reply_kb)
    await call.answer()


@appointment_router.callback_query(F.data.startswith("appointment:back:"))
async def back_step(
    call: CallbackQuery,
    state: FSMContext,
    text: TextService,
) -> None:
    """Возвращает к предыдущему шагу."""

    target = call.data.split(":")[-1]
    await call.answer()

    match target:

        case "name":
            await state.update_data(name=None)
            await state.set_state(AppointmentStates.name)

            await update_form(
                call.message,
                state,
                await render_form(state, text),
                name_inline_kb,
            )

            await send_prompt(
                call.message,
                state,
                text("appointment-question-name"),
            )

        case "phone":
            await state.update_data(phone=None)
            await state.set_state(AppointmentStates.phone)

            await update_form(
                call.message,
                state,
                await render_form(state, text),
                phone_inline_kb,
            )

            await send_prompt(
                call.message,
                state,
                text("appointment-question-phone"),
                contact_reply_kb,
            )

        case "description":
            await state.update_data(description=None)
            await state.set_state(AppointmentStates.description)

            await update_form(
                call.message,
                state,
                await render_form(state, text),
                description_inline_kb,
            )

            await send_prompt(
                call.message,
                state,
                text("appointment-question-description"),
            )


@appointment_router.callback_query(F.data == "appointment:cancel")
async def cancel_appointment(
    call: CallbackQuery,
    state: FSMContext,
    text: TextService,
) -> None:
    """Отменяет оформление заявки."""

    data = await state.get_data()

    if prompt_id := data.get("prompt_message_id"):
        try:
            await call.bot.delete_message(
                chat_id=call.message.chat.id,
                message_id=prompt_id,
            )
        except Exception:
            pass

    await state.clear()
    await call.message.edit_text(text("appointment-cancelled"))
    await call.message.answer("Что хотите сделать дальше?", reply_markup=business_main_menu_reply_kb)
    await call.answer()