from aiogram.types import InlineKeyboardButton as Button
from aiogram.types import InlineKeyboardMarkup as Markup

from bot.utils.emojis import custom_btn


def markup(rows: list[list[tuple[str, str]]]) -> Markup:
    return Markup(inline_keyboard=[
        [Button(text=t, callback_data=d) for t, d in row] for row in rows
    ])


def link_kb(
    text: str,
    url: str,
    emoji_name: str | None = "enter_course",
    style: str | None = "success",
) -> Markup:
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text=text,
                    url=url,
                    emoji_name=emoji_name,
                    style=style,
                )
            ]
        ]
    )
