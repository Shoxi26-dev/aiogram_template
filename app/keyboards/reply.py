from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import ReplyKeyboardMarkup


def custom_builder(
        params: list[str] | None

) -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()

    for i in range(1, 9):
        builder.button(
            text=f"Barber {i}",
            callback_data=f'button_{i}'
        )
        builder.adjust(3, 2, 3)
        return builder.as_markup()