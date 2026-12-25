from aiogram.types import InlineKeyboardButton as Button
from aiogram.types import InlineKeyboardMarkup as Markup


def markup(rows: list[list[tuple[str, str]]]) -> Markup:
    return Markup(inline_keyboard=[
        [Button(text=t, callback_data=d) for t, d in row] for row in rows
    ])


def link_kb(text: str, url: str) -> Markup:
    return Markup(inline_keyboard=[[Button(text=text, url=url)]])
