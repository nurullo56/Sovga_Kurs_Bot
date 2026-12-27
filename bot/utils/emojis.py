"""
Telegram Premium Custom Emojis Helper.
Egasida Telegram Premium bo'lgan botlar xabarlarda jonli, animatsiyali Custom Emojilar yuborishi mumkin:
<tg-emoji emoji-id="5368324170671202286">🎁</tg-emoji>
"""

import re

from aiogram.types import InlineKeyboardButton

# Telegram Premium animatsiyali emojilar katalogi
# Standart holatda Telegram botlarida DOCUMENT_INVALID xatosi chiqmasligi uchun bo'sh bo'ladi.
# Faqat botda haqiqiy Premium Custom Emoji mavjud bo'lgandagina ID kiritiladi.
EMOJI_CATALOG: dict[str, str] = {}


def strip_custom_emojis(html_text: str | None) -> str:
    """
    Telegram Premium custom emoji teglarini (<tg-emoji ...>) xavfsiz tozalab,
    uning ichidagi haqiqiy Unicode emojini saqlab qoladi.
    Masalan: <tg-emoji emoji-id="12345">🗝️</tg-emoji> -> 🗝️
    Bu Telegram Bot API da DOCUMENT_INVALID xatosi chiqishining oldini oladi.
    """
    if not html_text:
        return ""
    return re.sub(r"</?tg-emoji[^>]*>", "", html_text).strip()


def tg_emoji(name: str, fallback: str) -> str:
    """
    Katalogdagi nom bo'yicha Telegram Premium custom emoji tegini qaytaradi.
    Agar ID topilmasa, fallback emojining o'zini xavfsiz qaytaradi.
    """
    emoji_id = EMOJI_CATALOG.get(name)
    if emoji_id:
        return f'<tg-emoji emoji-id="{emoji_id}">{fallback}</tg-emoji>'
    return fallback


def set_custom_emoji(name: str, emoji_id: str) -> None:
    """Yangi custom emoji ID sini ro'yxatga kiritish yoki yangilash."""
    EMOJI_CATALOG[name] = emoji_id.strip()


def custom_btn(
    text: str,
    callback_data: str | None = None,
    url: str | None = None,
    emoji_name: str | None = None,
    icon_custom_emoji_id: str | None = None,
    style: str | None = None,
    **kwargs,
) -> InlineKeyboardButton:
    """
    Telegram Bot API 9.4+ bo'yicha custom emoji ikonkali va rangli InlineKeyboardButton yaratadi.
    style: 'primary' (ko'k), 'success' (yashil), 'danger' (qizil) yoki None
    """
    btn_kwargs: dict = {"text": text, **kwargs}
    if callback_data is not None:
        btn_kwargs["callback_data"] = callback_data
    if url is not None:
        btn_kwargs["url"] = url

    # Custom emoji ID sini aniqlash
    emoji_id = icon_custom_emoji_id or (
        EMOJI_CATALOG.get(emoji_name) if emoji_name else None
    )
    if emoji_id:
        btn_kwargs["icon_custom_emoji_id"] = emoji_id

    if style:
        btn_kwargs["style"] = style

    return InlineKeyboardButton(**btn_kwargs)


# Tezkor tayyor qulay konstantalar
GIFT = tg_emoji("gift", "🎁")
FIRE = tg_emoji("fire", "🔥")
LIGHTNING = tg_emoji("lightning", "⚡")
GRAD = tg_emoji("grad", "🎓")
CROWN = tg_emoji("crown", "👑")
ROCKET = tg_emoji("rocket", "🚀")
CHECK = tg_emoji("check", "✅")
SHIELD = tg_emoji("shield", "🛡")
TROPHY = tg_emoji("trophy", "🏆")
CHART = tg_emoji("chart", "📊")
PARTY = tg_emoji("party", "🎉")
WARNING = tg_emoji("warning", "⚠️")
BACK = tg_emoji("back", "🔙")
TERMS = tg_emoji("terms", "📜")
BOT_ONLINE = tg_emoji("bot_online", "🟢")
BOT_OFFLINE = tg_emoji("bot_offline", "🔴")
ENTER_COURSE = tg_emoji("enter_course", "🎓")
LOCK = tg_emoji("lock", "🔒")
BOOK = tg_emoji("book", "📚")
USERS = tg_emoji("users", "👥")
