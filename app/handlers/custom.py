from aiogram import Router
from aiogram.filters import Command
from aiogram.filters.callback_data import CallbackData
from aiogram.types import Message
from app.keyboards.inline import custom_builder


class MyCallbackBtn(CallbackData, prefix="barber"):
    id: int


router = Router()


@router.message(Command("custom-reply"))
async def command_custom_reply_handler(message: Message) -> None:
    markup = custom_builder()

    await message.answer('this is my custom function', reply_markup=markup)
