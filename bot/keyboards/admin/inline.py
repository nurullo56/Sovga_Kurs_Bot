from aiogram.types import InlineKeyboardMarkup as Markup, WebAppInfo

from bot.callbacks.admin import (
    BroadcastCallback,
    CourseActionCallback,
    DeleteItemCallback,
    SubscribeMsgCallback,
    WelcomeActionCallback,
)
from bot.db.models import Channel, Course
from bot.utils.emojis import custom_btn


def channels_delete_kb(channels: list[Channel]) -> Markup:
    """Kanallarni o'chirish uchun inline tugmalar"""
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text=f"O‘chirish: {c.title}",
                    callback_data=DeleteItemCallback(
                        kind="ch", item_id=c.chat_id
                    ).pack(),
                    emoji_name="warning",
                    style="danger",
                )
            ]
            for c in channels
        ]
    )


def admins_delete_kb(admin_ids: list[int]) -> Markup:
    """Qo'shilgan adminlarni o'chirish uchun inline tugmalar"""
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text=f"O‘chirish: ID {adm_id}",
                    callback_data=DeleteItemCallback(
                        kind="adm", item_id=adm_id
                    ).pack(),
                    emoji_name="warning",
                    style="danger",
                )
            ]
            for adm_id in admin_ids
        ]
    )


def courses_list_kb(courses: list[Course]) -> Markup:
    """Kurslarni tanlash va tahrirlash uchun inline tugmalar"""
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text=f"{c.required_refs} ta: {c.title}",
                    callback_data=CourseActionCallback(
                        action="select", course_id=c.id
                    ).pack(),
                    emoji_name="grad",
                    style="primary",
                )
            ]
            for c in courses
        ]
    )


def course_options_kb(course_id: int) -> Markup:
    """Tanlangan kurs bo'yicha amallar"""
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text="Takliflar sonini o‘zgartirish",
                    callback_data=CourseActionCallback(
                        action="edit", course_id=course_id
                    ).pack(),
                    emoji_name="lightning",
                )
            ],
            [
                custom_btn(
                    text="Kursni o‘chirish",
                    callback_data=CourseActionCallback(
                        action="del", course_id=course_id
                    ).pack(),
                    emoji_name="warning",
                    style="danger",
                )
            ],
            [
                custom_btn(
                    text="Ro‘yxatga qaytish",
                    callback_data=CourseActionCallback(
                        action="back_to_list", course_id=0
                    ).pack(),
                    emoji_name="back",
                )
            ],
        ]
    )


def back_to_course_kb(course_id: int) -> Markup:
    """Kurs tanloviga qaytish"""
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text="Orqaga",
                    callback_data=CourseActionCallback(
                        action="select", course_id=course_id
                    ).pack(),
                    emoji_name="back",
                )
            ]
        ]
    )


def broadcast_confirm_kb() -> Markup:
    """Xabar yuborishni birinchi tasdiqlash tugmalari (Oddiy va {fullname} rejimlari)"""
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text="Oddiy yuborish",
                    callback_data=BroadcastCallback(
                        action="ask_final_plain"
                    ).pack(),
                    emoji_name="rocket",
                    style="primary",
                ),
                custom_btn(
                    text="{fullname} bilan yuborish",
                    callback_data=BroadcastCallback(
                        action="ask_final_pers"
                    ).pack(),
                    emoji_name="party",
                    style="success",
                ),
            ],
            [
                custom_btn(
                    text="Rad etish",
                    callback_data=BroadcastCallback(action="cancel").pack(),
                    emoji_name="warning",
                    style="danger",
                ),
            ],
        ]
    )


def broadcast_final_confirm_kb(mode: str = "plain") -> Markup:
    """Xabar yuborishni oxirgi qat'iy tasdiqlash tugmalari"""
    send_action = (
        "final_send_pers" if mode == "pers" else "final_send_plain"
    )
    btn_text = (
        "Ha, barchaga {fullname} bilan yuborilsin!"
        if mode == "pers"
        else "Ha, barchaga yuborilsin (Oddiy)!"
    )
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text=btn_text,
                    callback_data=BroadcastCallback(
                        action=send_action
                    ).pack(),
                    emoji_name="fire",
                    style="danger",
                )
            ],
            [
                custom_btn(
                    text="Rad etish (Bekor qilish)",
                    callback_data=BroadcastCallback(action="cancel").pack(),
                    emoji_name="warning",
                )
            ],
        ]
    )


def welcome_post_mgmt_kb(page: int = 1) -> Markup:
    """Tabriknoma va taklif posti sahifalarini boshqarish inline tugmalari"""
    if page == 1:
        return Markup(
            inline_keyboard=[
                [
                    custom_btn(
                        text="1-sahifani tahrirlash",
                        callback_data=WelcomeActionCallback(
                            action="edit", page=1
                        ).pack(),
                        emoji_name="lightning",
                    ),
                    custom_btn(
                        text="Standartga qaytarish",
                        callback_data=WelcomeActionCallback(
                            action="reset", page=1
                        ).pack(),
                        emoji_name="warning",
                    ),
                ],
                [
                    custom_btn(
                        text="2-sahifa (Taklif posti)ni ko‘rish",
                        callback_data=WelcomeActionCallback(
                            action="view", page=2
                        ).pack(),
                        emoji_name="rocket",
                        style="primary",
                    )
                ],
            ]
        )
    else:
        return Markup(
            inline_keyboard=[
                [
                    custom_btn(
                        text="2-sahifani tahrirlash",
                        callback_data=WelcomeActionCallback(
                            action="edit", page=2
                        ).pack(),
                        emoji_name="lightning",
                    ),
                    custom_btn(
                        text="Standartga qaytarish",
                        callback_data=WelcomeActionCallback(
                            action="reset", page=2
                        ).pack(),
                        emoji_name="warning",
                    ),
                ],
                [
                    custom_btn(
                        text="1-sahifa (Tabriknoma)ga qaytish",
                        callback_data=WelcomeActionCallback(
                            action="view", page=1
                        ).pack(),
                        emoji_name="back",
                    )
                ],
            ]
        )


def subscribe_msg_mgmt_kb() -> Markup:
    """Majburiy obuna xabarini boshqarish inline tugmalari"""
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text="Xabarni o‘zgartirish",
                    callback_data=SubscribeMsgCallback(action="edit").pack(),
                    emoji_name="lightning",
                )
            ],
            [
                custom_btn(
                    text="Standart holatga qaytarish",
                    callback_data=SubscribeMsgCallback(action="reset").pack(),
                    emoji_name="warning",
                )
            ],
        ]
    )


def statistics_options_kb(mini_app_url: str = "") -> Markup:
    """Statistika uchun inline tugmalar (Mini App va Yangilash)."""
    rows = []
    if mini_app_url.strip():
        rows.append([
            custom_btn(
                text="Interaktiv Dashboard (Mini App)",
                web_app=WebAppInfo(url=mini_app_url.strip()),
                emoji_name="chart",
                style="primary",
            )
        ])
    rows.append([
        custom_btn(
            text="Yangilash",
            callback_data="admin_refresh_statistics",
            emoji_name="lightning",
        )
    ])
    return Markup(inline_keyboard=rows)


def emoji_wizard_kb() -> Markup:
    """Custom emojilarni sozlash ustasi uchun inline tugmalar (O‘tkazib yuborish va Bekor qilish)."""
    return Markup(
        inline_keyboard=[
            [
                custom_btn(
                    text="⏭ O‘tkazib yuborish",
                    callback_data="emoji_wiz_skip",
                ),
                custom_btn(
                    text="Bekor qilish",
                    callback_data="emoji_wiz_cancel",
                    emoji_name="back",
                ),
            ]
        ]
    )


# Moslik uchun qulay alias
wizard_kb = emoji_wizard_kb

