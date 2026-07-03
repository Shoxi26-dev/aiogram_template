from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message

from app.db.requests import set_user

router = Router()


class RegForm(StatesGroup):
    name = State()
    user_phone = State()


@router.message(F.text == "📝 Регистрация")
async def reg_handler(massage: Message, state: FSMContext):
    await  state.set_state(RegForm.name)
    await massage.answer("Введите имя:")


@router.message(
    RegForm.name
)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await  state.set_state(RegForm.user_phone)
    await message.answer("Введите номер телефона:")


@router.message(RegForm.user_phone)
async def process_user_phone(message: Message, state: FSMContext):
    await state.update_data(user_phone=message.text)
    data = await state.get_data()
    await set_user(name=data['name'], user_phone=data['user_phone'])
    await message.answer(text='Success')


@router.message(F.text == "📖 Активные записи")
async def active_bookings_handler(message: Message):
    await message.answer(
        text="Ваши Активные записи"
    )


@router.message(F.text == "🎄 Помощь")
async def help_handler(message: Message):
    await message.answer(
        text="Помощь"
    )
