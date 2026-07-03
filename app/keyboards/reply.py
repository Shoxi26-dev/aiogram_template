from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

import logging
from app.utils.logger_config import setup_logger


setup_logger()
logger = logging.getLogger(__name__)

def start_menu_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📝 Регистрация")],
            [KeyboardButton(text="✂️ Записаться")],
            [KeyboardButton(text="📖 Активные записи")],
            [KeyboardButton(text="🎄 Помощь")]
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите действие:",
        one_time_keyboard=True
    )




def contact_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="Поделиться контактом",
                    request_contact=True
                )
            ]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
