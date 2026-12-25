from aiogram.types import CopyTextButton
from aiogram.types import InlineKeyboardButton as Button
from aiogram.types import InlineKeyboardMarkup as Markup

from bot.callbacks.user import UserActionCallback
from bot.db.models import Channel
from bot.keyboards.common import markup


def post_kb() -> Markup:
    return markup([
        [("📨 Taklif posti", UserActionCallback(action="post").pack())]
    ])


def next_goal_kb() -> Markup:
    return markup([
        [("📨 Taklif postini olish", UserActionCallback(action="post").pack())],
        [("🔙 Asosiy shartlar", UserActionCallback(action="welcome").pack())],
    ])


def menu_kb() -> Markup:
    return markup([
        [("📨 Taklif posti", UserActionCallback(action="post").pack())],
        [("📊 Natijam va kurslarim", UserActionCallback(action="my").pack())],
    ])


def subscribe_kb(channels: list[Channel]) -> Markup:
    rows = [[Button(text=c.title, url=c.invite_link)] for c in channels]
    rows.append([
        Button(
            text="✅ Tekshirish",
            callback_data=UserActionCallback(action="check").pack(),
        )
    ])
    return Markup(inline_keyboard=rows)


def share_kb(share_url: str, copy_content: str) -> Markup:
    safe_copy = copy_content[:256] if len(copy_content) > 256 else copy_content
    return Markup(
        inline_keyboard=[
            [Button(text="🚀 Do‘stlarga ulashish", url=share_url)],
            [
                Button(
                    text="📋 Taklif matnini nusxalash",
                    copy_text=CopyTextButton(text=safe_copy),
                )
            ],
            [
                Button(
                    text="📊 Natijam va kurslarim",
                    callback_data=UserActionCallback(action="my").pack(),
                )
            ],
            [
                Button(
                    text="🔙 Asosiy shartlar",
                    callback_data=UserActionCallback(action="welcome").pack(),
                )
            ],
        ]
    )
