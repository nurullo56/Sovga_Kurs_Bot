from bot.utils.emojis import CHART, FIRE, GIFT, GRAD, WARNING, tg_emoji

PANEL_TITLE = "⚙️ Admin panel"

ASK_CAMPAIGN = "Boshlanish va kunlar soni:\n01.12.2026 08:00 15"
CAMPAIGN_ERROR = "Xato. Namuna: 01.12.2026 08:00 15"
CAMPAIGN_SUCCESS = "✅ Tugaydi: {end:%d.%m.%Y %H:%M}"
CHANNEL_LIMIT = "Limit: {max_channels} ta kanal."
ASK_CHANNEL = "Botni kanalga admin qiling va kanaldan post forward qiling."
FORWARD_FROM_CHANNEL = "Kanaldan post yuboring."
NOT_CHANNEL_ADMIN = "Bot kanalda admin emas."
CHANNEL_SUCCESS = "✅ Kanallar: {total} ta{note}"
CHANNEL_MGMT_TITLE = "📢 <b>Kanal boshqaruvi bo‘limi</b>\n\nQuyidagi amallardan birini tanlang:"
SUBSCRIBE_MSG_MGMT_TITLE = (
    "📢 <b>Majburiy obuna xabari sozlamasi</b>\n\n"
    "Foydalanuvchi botga kirganda kanallarga a’zo bo‘lish taklifi ko‘rinadigan xabar.\n\n"
    "Quyidagi amallardan birini tanlang:"
)
ASK_SUBSCRIBE_MSG = (
    "Yangi obuna xabarini yuboring:\n\n"
    "• Faqat matn ko‘rinishida yuborishingiz mumkin;\n"
    "• Yoki rasm + izoh (caption) bilan yuborishingiz mumkin.\n\n"
    "<i>Namuna:</i> Davom etish uchun homiy kanallarimizga obuna bo‘ling 👇"
)
SUBSCRIBE_MSG_UPDATED = "✅ Obuna xabari muvaffaqiyatli saqlandi!"
SUBSCRIBE_MSG_RESET = "🔄 Obuna xabari standart holatga qaytarildi!"
CURRENT_SUBSCRIBE_MSG_HEADER = "📋 <b>Hozirgi obuna xabari:</b>"
COURSE_MGMT_TITLE = "📚 <b>Kurs boshqaruvi bo‘limi</b>\n\nQuyidagi amallardan birini tanlang:"
WELCOME_POST_MGMT_TITLE = (
    "🖼 <b>Tabriknoma posti bo‘limi</b>\n\n"
    "Foydalanuvchi majburiy kanallarga a’zo bo‘lib, 'Tekshirish'ni bosganida ushbu post chiqadi.\n\n"
    "Quyidagi amallardan birini tanlang:"
)
ASK_WELCOME_POST = (
    "Yangi tabriknoma xabarini yuboring:\n\n"
    "• Rasm + izoh (caption) bilan yuborishingiz mumkin;\n"
    "• Yoki faqat matn ko‘rinishida yuborishingiz mumkin."
)
WELCOME_POST_UPDATED = "✅ Tabriknoma posti muvaffaqiyatli saqlandi!"
WELCOME_POST_RESET = "🔄 Tabriknoma posti standart holatga qaytarildi!"
ASK_INVITE_POST = (
    "Yangi 2-sahifa (Taklif posti) xabarini yuboring:\n\n"
    "• Rasm + izoh (caption) bilan yuborishingiz mumkin;\n"
    "• Yoki faqat rasm yuborsangiz, matn avtomatik shakllanadi;\n"
    "• Yoki faqat matn ko‘rinishida yuborishingiz mumkin."
)
INVITE_POST_UPDATED = "✅ 2-sahifa (Taklif posti) muvaffaqiyatli saqlandi!"
INVITE_POST_RESET = "🔄 2-sahifa (Taklif posti) standart holatga qaytarildi!"
CURRENT_WELCOME_POST_HEADER = "📋 <b>Hozirgi tabriknoma posti:</b>"
ADMIN_MGMT_TITLE = "👑 <b>Adminlar boshqaruvi bo‘limi</b>\n\nQuyidagi amallardan birini tanlang:"
ASK_ADMIN_ID = (
    "Yangi admin qilish uchun foydalanuvchining <b>Telegram ID raqamini</b> yuboring:\n"
    "(yoki undan biror xabarni botga forward qiling)"
)
INVALID_ADMIN_ID = "Xato. Iltimos, to‘g‘ri Telegram ID raqam yuboring (masalan: 123456789):"
ADMIN_ALREADY_EXISTS = "Ushbu foydalanuvchi allaqachon admin hisoblanadi."
ADMIN_ADDED_SUCCESS = "✅ Yangi admin muvaffaqiyatli qo‘shildi! (ID: <code>{admin_id}</code>)"
ADMIN_DELETED_SUCCESS = "✅ Adminlik huquqi bekor qilindi."
NO_DB_ADMINS_TO_DELETE = "O‘chirish mumkin bo‘lgan qo‘shimcha adminlar yo‘q. (Asosiy adminlarni o‘chirib bo‘lmaydi)."
ADMINS_LIST_HEADER = "👑 <b>Bot Adminlari ro‘yxati:</b>\n\n{items}"
DELETE_ADMIN_PROMPT = "Adminlik huquqini bekor qilish uchun admin ustiga bosing:"
CANNOT_DELETE_ROOT_ADMIN = "Asosiy adminni o‘chirib bo‘lmaydi!"
NO_CHANNELS = "Ullangan majburiy kanallar mavjud emas."
NO_COURSES = "Hozircha faol kurslar mavjud emas."
CHANNELS_LIST_HEADER = "📢 <b>Ulangan majburiy kanallar ({total} ta):</b>\n\n{items}"
DELETE_CHANNEL_PROMPT = "O‘chirmoqchi bo‘lgan kanal ustiga bosing:"
COURSES_LIST_HEADER = "📚 <b>Mavjud kurslar ro‘yxati:</b>\n\nTahrirlash yoki o‘chirish uchun kurs ustiga bosing:"
ASK_CAMPAIGN_FIRST = "Avval aksiya muddatini kiriting."
ASK_COURSE_INFO = "Takliflar soni va nomi:\n4 Napaleon va Palovxonto‘ra"
COURSE_INFO_ERROR = "Xato. Namuna: 4 Kurs nomi"
ASK_COURSE_POST = "Endi kurs kanalidan post forward qiling."
NEED_INVITE_PERMISSION = "Botga 'Invite users' huquqini bering."
COURSE_SUCCESS = "✅ Kurs qo‘shildi"
LIST_TITLE = "O‘chirish uchun bosing:"
LIST_EMPTY = "Ro‘yxat bo‘sh."
ITEM_DELETED = "O‘chirildi"
CANCELLED = "🔙 Bekor qilindi."
STATISTICS_TITLE = (
    CHART + " <b>Bot Asosiy Statistikasi</b>\n\n"
    "👥 Jami foydalanuvchilar: <b>{users:,} ta</b>\n"
    "🔗 Tasdiqlangan referallar: <b>{refs:,} ta</b>\n"
    + GIFT + " Ochilgan kurslar: <b>{grants:,} ta</b>\n"
    + FIRE + " Konversiya darajasi: <b>{conv}%</b>\n\n"
    "<i>💡 So‘nggi 7 kunlik o‘sish dinamikasi va taqsimot yuqoridagi infografikada keltirilgan.</i>"
)
COURSE_DETAIL = (
    GRAD + " <b>Kurs:</b> {title}\n"
    "👥 <b>Kerakli takliflar:</b> {required} ta\n\n"
    "Quyidagi amallardan birini tanlang:"
)
ASK_NEW_COURSE_REFS = (
    "Ushbu kursni ochish uchun yangi takliflar sonini kiriting:\n"
    "(Faqat son, masalan: 5 yoki 10)"
)
INVALID_REFS_NUMBER = "Xato. Iltimos, 0 dan katta butun son kiriting (masalan: 5):"
COURSE_REFS_UPDATED = "✅ <b>{title}</b> kursi uchun kerakli takliflar soni <b>{required} ta</b> qilib belgilandi!"
ASK_BROADCAST_MESSAGE = (
    "✉️ <b>Barcha foydalanuvchilarga xabar yuborish</b>\n\n"
    "Yubormoqchi bo‘lgan xabaringizni jo‘nating:\n"
    "(Matn, rasm, video, audio, ovozli xabar yoki post forward qilishingiz mumkin)\n\n"
    "💡 <b>Shaxsiylashtirish ({fullname}):</b>\n"
    "Agar xabaringizda <code>{fullname}</code> yoki <code>{name}</code> deb yozsangiz, "
    "har bir foydalanuvchiga uning o‘z ismi bilan yetib boradi!\n"
    "✨ <i>Telegram Premium Custom Emojilar ham to‘liq qo‘llab-quvvatlanadi.</i>"
)
BROADCAST_CONFIRM_PROMPT = (
    "👆 Yuqoridagi xabar <b>{total} ta</b> foydalanuvchiga yuboriladi.\n\n"
    "Qaysi usulda yuborishni tanlang:\n"
    "• <b>🚀 Oddiy yuborish:</b> Xabar aslidagidek (nusxa qilib) tezkor uzatiladi.\n"
    "• <b>👤 {{fullname}} bilan:</b> Xabardagi <code>{{fullname}}</code> tegi har bir foydalanuvchining o‘z ismiga almashtirilib, Custom Emojilar bilan yuboriladi.\n\n"
    "Quyidagi tugmalardan birini tanlang 👇"
)
BROADCAST_FINAL_CONFIRM_PLAIN = (
    "⚠️ <b>OXIRGI TASDIQLASH (Oddiy rejim)!</b>\n\n"
    "Ushbu xabar bazadagi jami <b>{total} ta</b> foydalanuvchiga nusxa ko‘rinishida yuboriladi.\n"
    "<i>Eslatma: Xabar tarqatish boshlangach, uni to‘xtatib bo‘lmaydi!</i>\n\n"
    "Haqiqatan ham yuborishni tasdiqlaysizmi?"
)
BROADCAST_FINAL_CONFIRM_PERS = (
    "⚠️ <b>OXIRGI TASDIQLASH ({{fullname}} bilan shaxsiylashtirilgan rejim)!</b>\n\n"
    "Ushbu xabar bazadagi jami <b>{total} ta</b> foydalanuvchiga <b>har birining o‘z ismi</b> "
    "va jonli Custom Emojilari bilan birma-bir yetkaziladi.\n"
    "<i>Eslatma: Xabar tarqatish boshlangach, uni to‘xtatib bo‘lmaydi!</i>\n\n"
    "Haqiqatan ham barchaga yuborishni tasdiqlaysizmi?"
)
BROADCAST_FINAL_CONFIRM_PROMPT = BROADCAST_FINAL_CONFIRM_PLAIN
BROADCAST_CANCELLED = "❌ <b>Xabar yuborish rad etildi va bekor qilindi.</b>"
BROADCAST_STARTING = "⏳ Xabar yuborilmoqda... Iltimos, kuting."
BROADCAST_REPORT = (
    "✅ <b>Xabar tarqatish yakunlandi!</b>\n\n"
    "👥 Jami: <b>{total}</b> ta\n"
    "🟢 Yetkazildi: <b>{sent}</b> ta\n"
    "🔴 Yetib bormadi (bloklagan): <b>{failed}</b> ta\n"
    "⏱ Sarflangan vaqt: <b>{duration:.1f}</b> soniya"
)
NO_USERS_FOR_BROADCAST = "Botda hali foydalanuvchilar mavjud emas."


def get_bot_startup_msg() -> str:
    online = tg_emoji("bot_online", "🟢")
    lightning = tg_emoji("lightning", "⚡")
    return (
        f"{online} <b>Bot muvaffaqiyatli ishga tushdi!</b>\n\n"
        f"{lightning} Barcha xizmatlar faol va yangilanishlarni qabul qilishga tayyor."
    )


def get_bot_shutdown_msg() -> str:
    offline = tg_emoji("bot_offline", "🔴")
    warning = tg_emoji("warning", "⚠️")
    return (
        f"{offline} <b>Bot to‘xtatildi!</b>\n\n"
        f"{warning} Bot faoliyati vaqtincha to‘xtatildi yoki qayta ishga tushirilmoqda."
    )


BOT_STARTUP_MSG = (
    "🟢 <b>Bot muvaffaqiyatli ishga tushdi!</b>\n\n"
    "⚡ Barcha xizmatlar faol va yangilanishlarni qabul qilishga tayyor."
)
BOT_SHUTDOWN_MSG = (
    "🔴 <b>Bot to‘xtatildi!</b>\n\n"
    "⚠️ Bot faoliyati vaqtincha to‘xtatildi yoki qayta ishga tushirilmoqda."
)
