from aiogram.types import CopyTextButton
from aiogram.types import InlineKeyboardButton as Button
from aiogram.types import InlineKeyboardMarkup as Markup

from bot.callbacks.user import UserActionCallback
from bot.db.models import Channel
from bot.keyboards.common import markup
from bot.utils.emojis import custom_btn


def post_kb() -> Markup:
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text="Taklif posti",
                    callback_data=UserActionCallback(action="post").pack(),
                    emoji_name="rocket",
                    style="primary",
                )
            ]
        ]
    )


def next_goal_kb() -> Markup:
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text="Taklif postini olish",
                    callback_data=UserActionCallback(action="post").pack(),
                    emoji_name="rocket",
                    style="primary",
                )
            ],
            [
                custom_btn(
                    text="Asosiy shartlar",
                    callback_data=UserActionCallback(action="welcome").pack(),
                    emoji_name="terms",
                )
            ],
        ]
    )


def menu_kb() -> Markup:
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text="Taklif posti",
                    callback_data=UserActionCallback(action="post").pack(),
                    emoji_name="rocket",
                    style="primary",
                )
            ],
            [
                custom_btn(
                    text="Natijam va kurslarim",
                    callback_data=UserActionCallback(action="my").pack(),
                    emoji_name="chart",
                    style="success",
                )
            ],
        ]
    )


def subscribe_kb(channels: list[Channel]) -> Markup:
    rows = [
        [
            custom_btn(
                text=c.title,
                url=c.invite_link,
                emoji_name="fire",
            )
        ]
        for c in channels
    ]
    rows.append([
        custom_btn(
            text="Tekshirish",
            callback_data=UserActionCallback(action="check").pack(),
            emoji_name="check",
            style="success",
        )
    ])
    return Markup(inline_keyboard=rows)


def share_kb(share_url: str, copy_content: str) -> Markup:
    safe_copy = copy_content[:256] if len(copy_content) > 256 else copy_content
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text="Do‘stlarga ulashish",
                    url=share_url,
                    emoji_name="rocket",
                    style="primary",
                )
            ],
            [
                custom_btn(
                    text="Taklif matnini nusxalash",
                    copy_text=CopyTextButton(text=safe_copy),
                    emoji_name="lightning",
                )
            ],
            [
                custom_btn(
                    text="Natijam va kurslarim",
                    callback_data=UserActionCallback(action="my").pack(),
                    emoji_name="chart",
                    style="success",
                )
            ],
            [
                custom_btn(
                    text="Asosiy shartlar",
                    callback_data=UserActionCallback(action="welcome").pack(),
                    emoji_name="terms",
                )
            ],
        ]
    )
