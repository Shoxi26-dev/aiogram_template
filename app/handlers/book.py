from email import message

from aiogram import Router, F
from aiogram.filters.callback_data import CallbackData
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message, CallbackQuery
import logging

from app.db.requests import get_services, get_masters, set_application
from app.keyboards.inline import date_keyboard, time_keyboard, service_keyboard, MasterType
from app.keyboards.inline import masters_keyboard
from app.utils.logger_config import setup_logger

setup_logger()
logger = logging.getLogger(__name__)

router = Router()


class Form(StatesGroup):
    name = State()
    phone = State()
    master = State()
    service = State()
    date = State()
    time = State()


MASTERS = [
    'азиз',
    'андрей',
    'олег'
]


@router.message(F.text == "✂️ Записаться")
async def book_handler(message: Message, state: FSMContext):
    await state.set_state(Form.name)
    await message.answer("Введите ваше имя:")


@router.message(Form.name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Form.phone)
    await message.answer("Введите ваш номер телефона:")


@router.message(Form.phone)
async def process_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.text)
    masters = await get_masters()
    await state.set_state(Form.master)
    await message.answer(
        text="Выберите мастера:",
        reply_markup=masters_keyboard(masters)
    )


@router.callback_query(
    Form.master,
    MasterType.filter()
)
async def process_master(callback: CallbackQuery, callback_data: MasterType, state: FSMContext):
    services = await get_services()

    await state.update_data(master=callback_data.name)
    await state.set_state(Form.service)
    await callback.message.delete()
    await callback.message.answer(
        text="Напишите название сервиса:",
        reply_markup=service_keyboard(services)
    )


@router.callback_query(
    Form.service,
    F.data.startswith('service_')

)
async def process_service(callback: CallbackQuery, state: FSMContext):
    await state.update_data(service=callback.data.split('_')[1])
    await state.set_state(Form.date)
    data = await state.get_data()
    await callback.message.delete()

    await callback.message.answer(
        text=f'Вы выбрали:\nМастер: {data["master"]}\nУслуга: {data["service"]}'
    )
    await callback.message.answer(
        text=f'Выберите дату:',
        reply_markup=date_keyboard()
    )


@router.callback_query(
    Form.date,
    F.data.startswith("date:"),

)
async def process_date(callback: CallbackQuery, state: FSMContext):
    selected_date = callback.data.split(":")[1]

    await state.update_data(date=selected_date)
    await state.set_state(Form.time)
    await callback.answer("Вы выбрали дату")

    await callback.message.edit_text(
        text=f"Вы выбрали дату {selected_date}\n\nТеперь выберите время:",
        reply_markup=time_keyboard()
    )


@router.callback_query(
    Form.time,
    F.data.startswith("time:")
)
async def process_time(callback: CallbackQuery, state: FSMContext):
    selected_time = callback.data.removeprefix("time:")
    await state.update_data(time=selected_time)
    data = await state.get_data()

    await callback.answer("Вы выбрали время")

    await callback.message.edit_text(
        text=f"Вы выбрали дату {data['date']}\nВыбрали время: {data['time']}"
    )
    
    await set_application(
        name=data['name'],
        user_phone=data['phone'],
        master_name=data['master'],
        service_name=data['service']
    )

    await state.clear()
