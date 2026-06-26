from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup


def custom_builder(
        params: list[str] | None

) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for i in range(1, 9):
        builder.button(
            text=f"Barber {i}",
            callback_data=f'button_{i}'
        )
        builder.adjust(3, 2, 3)
        return builder.as_markup()
