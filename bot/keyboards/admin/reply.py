from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

# Asosiy admin menyu tugmalari
BTN_STATISTICS = "📊 Statistika"
BTN_CHANNEL_MGMT = "📢 Kanal boshqaruvi"
BTN_COURSE_MGMT = "📚 Kurs boshqaruvi"
BTN_CAMPAIGN = "🗓 Aksiya muddati"

# Kanal boshqaruvi tugmalari
BTN_ADD_CHANNEL = "➕ Kanal qo‘shish"
BTN_DEL_CHANNEL = "❌ Kanal o‘chirish"
BTN_LIST_CHANNELS = "📋 Kanallar ro‘yxati"
BTN_SUBSCRIBE_MSG = "✍️ Obuna xabarini sozlash"

# Kurs boshqaruvi tugmalari
BTN_ADD_COURSE = "➕ Kurs qo‘shish"
BTN_EDIT_COURSE = "✏️ Kursni tahrirlash"
BTN_LIST_COURSES = "📋 Kurslar ro‘yxati"

# Admin boshqaruvi tugmalari
BTN_ADMIN_MGMT = "👑 Admin boshqaruvi"
BTN_ADD_ADMIN = "➕ Admin qo‘shish"
BTN_DEL_ADMIN = "❌ Admin o‘chirish"
BTN_LIST_ADMINS = "📋 Adminlar ro‘yxati"

# Xabar yuborish (Broadcast) tugmasi
BTN_BROADCAST = "✉️ Xabar yuborish"

# Tabriknoma posti tugmasi
BTN_WELCOME_POST = "🖼 Tabriknoma posti"

# Custom emojilarni sozlash tugmasi
BTN_SET_EMOJIS = "✨ Emojilarni sozlash"

# Umumiy navigatsiya tugmalari
BTN_BACK = "🔙 Orqaga"
BTN_CANCEL = "🔙 Bekor qilish"


def admin_reply_kb() -> ReplyKeyboardMarkup:
    """Asosiy admin menyusi"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=BTN_STATISTICS),
                KeyboardButton(text=BTN_SET_EMOJIS),
            ],
            [
                KeyboardButton(text=BTN_CHANNEL_MGMT),
                KeyboardButton(text=BTN_COURSE_MGMT),
            ],
            [
                KeyboardButton(text=BTN_ADMIN_MGMT),
                KeyboardButton(text=BTN_BROADCAST),
            ],
            [
                KeyboardButton(text=BTN_WELCOME_POST),
                KeyboardButton(text=BTN_CAMPAIGN),
            ],
        ],
        resize_keyboard=True,
    )


def admin_mgmt_reply_kb() -> ReplyKeyboardMarkup:
    """Admin boshqaruvi menyusi"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=BTN_ADD_ADMIN),
                KeyboardButton(text=BTN_DEL_ADMIN),
            ],
            [KeyboardButton(text=BTN_LIST_ADMINS)],
            [KeyboardButton(text=BTN_BACK)],
        ],
        resize_keyboard=True,
    )


def channel_mgmt_reply_kb() -> ReplyKeyboardMarkup:
    """Kanal boshqaruvi menyusi"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=BTN_ADD_CHANNEL),
                KeyboardButton(text=BTN_DEL_CHANNEL),
            ],
            [
                KeyboardButton(text=BTN_LIST_CHANNELS),
                KeyboardButton(text=BTN_SUBSCRIBE_MSG),
            ],
            [KeyboardButton(text=BTN_BACK)],
        ],
        resize_keyboard=True,
    )


def course_mgmt_reply_kb() -> ReplyKeyboardMarkup:
    """Kurs boshqaruvi menyusi"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=BTN_ADD_COURSE),
                KeyboardButton(text=BTN_EDIT_COURSE),
            ],
            [KeyboardButton(text=BTN_LIST_COURSES)],
            [KeyboardButton(text=BTN_BACK)],
        ],
        resize_keyboard=True,
    )


def cancel_reply_kb() -> ReplyKeyboardMarkup:
    """FSM holatlarida bekor qilish tugmasi"""
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=BTN_CANCEL)]],
        resize_keyboard=True,
    )
