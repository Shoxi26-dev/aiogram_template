from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup


def custom_builder(
        params: list[str] | None

) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for i in params:
        builder.button(
            text=f"Barber {i}",
           
        )
        builder.adjust(3, 2, 3)
    return builder.as_markup(resize_keyboard=True)
