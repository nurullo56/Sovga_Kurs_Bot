from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, WebAppInfo


def device_verify_kb(verify_url: str) -> ReplyKeyboardMarkup:
    """Foydalanuvchi qurilmasini tekshirish uchun WebApp reply klaviaturasi."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="🛡 Xavfsizlik tekshiruvi (1 soniya)",
                    web_app=WebAppInfo(url=verify_url),
                )
            ]
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
    )

