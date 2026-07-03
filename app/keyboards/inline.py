from sys import prefix

from aiogram.filters.callback_data import CallbackData
from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from datetime import datetime, timedelta

TIMES = [f"{i}:00" for i in range(10, 24)]

class MasterType(CallbackData, prefix='master'):
    id:int
    name: str


def date_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for i in range(7):
        date = datetime.now() + timedelta(days=i)

        builder.button(
            text=date.strftime("%d.%m"),
            callback_data=f"date:{date.strftime('%Y-%m-%d')}"
        )

    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)

def service_keyboard(services: list) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for service in services:
        builder.button(
            text=f"{service.style}",
            callback_data=f"service_{service.style}"
        )

    builder.adjust(1)

    return builder.as_markup()
def masters_keyboard(masters: list) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for master in masters:
        builder.button(
            text=f"{master.name}",
            callback_data=MasterType(
                id=master.id,
                name=master.name
            ).pack()
        )

    builder.adjust(3,2)

    return builder.as_markup()

def time_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for time in TIMES:
        builder.button(
            text=time,
            callback_data=f"time:{time}"
        )

    builder.adjust(4)

    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)
