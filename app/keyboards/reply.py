from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import ReplyKeyboardMarkup


def custom_builder(
        params: list[str] | None

) -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()

    for i in params:
        builder.button(
            text=f"{i}",

        )
        builder.adjust(1)
    return builder.as_markup(resize_keyboard=True)