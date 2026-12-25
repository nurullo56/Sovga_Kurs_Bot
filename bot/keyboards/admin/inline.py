from aiogram.types import InlineKeyboardMarkup as Markup

from bot.callbacks.admin import (
    BroadcastCallback,
    CourseActionCallback,
    DeleteItemCallback,
    SubscribeMsgCallback,
    WelcomeActionCallback,
)
from bot.db.models import Channel, Course
from bot.keyboards.common import markup


def channels_delete_kb(channels: list[Channel]) -> Markup:
    """Kanallarni o'chirish uchun inline tugmalar"""
    return markup([
        [
            (
                f"❌ {c.title}",
                DeleteItemCallback(kind="ch", item_id=c.chat_id).pack(),
            )
        ]
        for c in channels
    ])


def admins_delete_kb(admin_ids: list[int]) -> Markup:
    """Qo'shilgan adminlarni o'chirish uchun inline tugmalar"""
    return markup([
        [
            (
                f"❌ ID: {adm_id}",
                DeleteItemCallback(kind="adm", item_id=adm_id).pack(),
            )
        ]
        for adm_id in admin_ids
    ])


def courses_list_kb(courses: list[Course]) -> Markup:
    """Kurslarni tanlash va tahrirlash uchun inline tugmalar"""
    return markup([
        [
            (
                f"📚 {c.required_refs} ta: {c.title}",
                CourseActionCallback(action="select", course_id=c.id).pack(),
            )
        ]
        for c in courses
    ])


def course_options_kb(course_id: int) -> Markup:
    """Tanlangan kurs bo'yicha amallar"""
    return markup([
        [
            (
                "✏️ Takliflar sonini o‘zgartirish",
                CourseActionCallback(action="edit", course_id=course_id).pack(),
            )
        ],
        [
            (
                "❌ Kursni o‘chirish",
                CourseActionCallback(action="del", course_id=course_id).pack(),
            )
        ],
        [
            (
                "🔙 Ro‘yxatga qaytish",
                CourseActionCallback(action="back_to_list", course_id=0).pack(),
            )
        ],
    ])


def back_to_course_kb(course_id: int) -> Markup:
    """Kurs tanloviga qaytish"""
    return markup([
        [
            (
                "🔙 Orqaga",
                CourseActionCallback(action="select", course_id=course_id).pack(),
            )
        ]
    ])


def broadcast_confirm_kb() -> Markup:
    """Xabar yuborishni tasdiqlash tugmalari"""
    return markup([
        [
            ("✅ Barchaga yuborish", BroadcastCallback(action="send").pack()),
            ("❌ Bekor qilish", BroadcastCallback(action="cancel").pack()),
        ]
    ])


def welcome_post_mgmt_kb() -> Markup:
    """Tabriknoma postini boshqarish inline tugmalari"""
    return markup([
        [
            (
                "✏️ Postni o‘zgartirish",
                WelcomeActionCallback(action="edit").pack(),
            )
        ],
        [
            (
                "🔄 Standart holatga qaytarish",
                WelcomeActionCallback(action="reset").pack(),
            )
        ],
    ])


def subscribe_msg_mgmt_kb() -> Markup:
    """Majburiy obuna xabarini boshqarish inline tugmalari"""
    return markup([
        [
            (
                "✏️ Xabarni o‘zgartirish",
                SubscribeMsgCallback(action="edit").pack(),
            )
        ],
        [
            (
                "🔄 Standart holatga qaytarish",
                SubscribeMsgCallback(action="reset").pack(),
            )
        ],
    ])
