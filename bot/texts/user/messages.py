from bot.utils.emojis import (
    CHECK,
    FIRE,
    GIFT,
    GRAD,
    LIGHTNING,
    PARTY,
    ROCKET,
    SHIELD,
    TROPHY,
    WARNING,
    tg_emoji,
)

BOT_NAME = "PULIK KURSLARNI BEPULGA BERAMIZ 🎁"

BOT_SHORT_DESCRIPTION = (
    "🎁 Do‘stlaringizni taklif qiling va qimmatli pulik kurslarga bepul kirish havolasini qo‘lga kiriting!"
)

BOT_DESCRIPTION = (
    "🎓 Ushbu bot orqali siz eng sara va qimmatli darslarni mutlaqo BEPUL ochishingiz mumkin!\n\n"
    "🔥 Sharti juda oddiy:\n"
    "1️⃣ Botga kiring va homiy kanallarga obuna bo‘ling\n"
    "2️⃣ Shaxsiy taklif havolangizni oling va do‘stlaringizga yuboring\n"
    "3️⃣ Har bir taklif uchun ball to‘plang va yopiq darsliklarga kirish havolasiga ega bo‘ling!\n\n"
    "🚀 Boshlash uchun pastdagi «Start» tugmasini bosing!"
)

PROMPT_DEVICE_VERIFY = (
    SHIELD + " <b>Xavfsizlik tekshiruvi</b>\n\n"
    "Botdan to‘liq foydalanish va tizim adolatliligini ta’minlash uchun "
    "pastdagi <b>«" + SHIELD + " Xavfsizlik tekshiruvi (1 soniya)»</b> tugmasini bosing 👇\n\n"
    "<i>(Ushbu tekshiruv 1 soniyada avtomatik yakunlanadi)</i>"
)
DEVICE_VERIFIED_SUCCESS = CHECK + " <b>Qurilmangiz tasdiqlandi!</b>"
DEVICE_MULTI_ACCOUNT_WARNING = (
    WARNING + " <b>Eslatma:</b> Ushbu qurilmadan (telefondan) ilgari boshqa profil orqali ro‘yxatdan o‘tilgan.\n\n"
    "Siz botdan to‘liq foydalanishingiz mumkin, ammo tizim soxta ko‘paytirilgan hisoblarni cheklash maqsadida "
    "ushbu kirishingizni taklif qilgan do‘stingizga referal sifatida hisoblamaydi."
)

REQUIRE_SUBSCRIBE = "Davom etish uchun kanallarga obuna bo‘ling 👇"
WELCOME = "Xush kelibsiz! 🎓"
DEFAULT_WELCOME_POST = (
    "Tabriklayman!\n"
    "Siz darslarga bepul kirish uchun 1-qadamni tashladingiz.\n\n"
    "🔥Sharti oddiy:\n"
    "Botga taklif qilgan har 4 ta yaqiningiz uchun 1 tadan kurs oling!\n\n"
    "• 2 ta taklif — “Sovunli gul” hunar kursi\n"
    "• 4 ta taklif — “Napaleon va Palovxonto’ra” kursi\n"
    "• 8 ta taklif — 10 xil trenddagi sotuvbob shirinlik retsepti\n"
    "• 12 ta taklif — Sun’iy intellekt masterclass\n"
    "• 15 ta taklif — 8 xil davlatdan buyurtma qilish kursi\n\n"
    "✅ Shartni bajarasiz-u, darsga kirish uchun botning o’zi sizga darhol ssilka beradi.\n\n\n"
    "🫆 “Taklif posti” tugmasi ustiga bosing davom etish uchun👇🏻"
)
SUBSCRIBE_CONFIRMED = "✅ Obuna tasdiqlandi!"
NO_ACTIVE_CAMPAIGN = "Hozir aksiya yo‘q."
REFERRAL_STATISTICS = "👥 Takliflaringiz: {invited} ta"
COURSE_GRANTED = GIFT + " <b>{title}</b> kursi ochildi!"
ENTER_COURSE = "Kursga kirish"

# 6 xil takrorlanmas kurs ochilish shablonlari (matn va tugma)
COURSE_UNLOCK_TEMPLATES: list[dict] = [
    {
        "text": lambda title: (
            f"{tg_emoji('party', '🎉')} <b>Qoyilmaqom g‘alaba! Siz uddaladingiz!</b>\n\n"
            f"Takliflaringiz yetarli bo‘ldi va siz uchun <b>«{title}»</b> kursi eshiklari ochildi! "
            f"Yangi bilimlarni egallash sari olg‘a! {tg_emoji('rocket', '🚀')}"
        ),
        "btn_text": "Sovg‘a kursini olish",
        "emoji_name": "enter_course",
    },
    {
        "text": lambda title: (
            f"{tg_emoji('crown', '👑')} <b>Maxfiy kirish kaliti sizniki!</b>\n\n"
            f"Siz barcha shartlarni to‘liq bajarib, <b>«{title}»</b> yopiq darslariga bepul kirish huquqini qo‘lga kiritdingiz! "
            f"Quyidagi tugma orqali darslikka kiring 👇"
        ),
        "btn_text": "Yopiq guruhga kirish",
        "emoji_name": "enter_course",
    },
    {
        "text": lambda title: (
            f"{tg_emoji('fire', '🔥')} <b>Harakatlaringiz o‘z samarasini berdi!</b>\n\n"
            f"Do‘stlaringizni chorlab ajoyib natija ko‘rsatdingiz. <b>«{title}»</b> kursi aynan siz kabi intiluvchanlar uchun! "
            f"To‘xtab qolmang! 📈"
        ),
        "btn_text": "Darsni hoziroq boshlash",
        "emoji_name": "rocket",
    },
    {
        "text": lambda title: (
            f"{tg_emoji('trophy', '🏆')} <b>Yangi daraja (Level) ochildi!</b>\n\n"
            f"Yangi marra zabt etildi: <b>«{title}»</b> kursi qulfi yechildi! "
            f"Siz o‘z maqsadlaringiz sari yana bir katta qadam tashladingiz! {tg_emoji('lightning', '⚡')}"
        ),
        "btn_text": "Mukofotni faollashtirish",
        "emoji_name": "trophy",
    },
    {
        "text": lambda title: (
            f"{tg_emoji('grad', '🎓')} <b>Tabriklaymiz, aziz do‘stimiz!</b>\n\n"
            f"Botimizga ishonch bildirib, do‘stlaringizni taklif qilganingiz uchun rahmat. "
            f"Va’da qilinganidek, <b>«{title}»</b> kursi mutlaqo bepul sizga taqdim etiladi! 😊"
        ),
        "btn_text": "Kursga o‘tish",
        "emoji_name": "enter_course",
    },
    {
        "text": lambda title: (
            f"{tg_emoji('check', '✅')} <b>Kurs ochildi: {title}!</b>\n\n"
            f"Shartlar muvaffaqiyatli bajarildi. Shaxsiy taklifnomangiz tayyor, "
            f"quyidagi havola orqali darslarga start bering 👇"
        ),
        "btn_text": "Darslikka kirish",
        "emoji_name": "enter_course",
    },
]


def get_course_unlock_payload(course_title: str, course_idx: int = 0) -> tuple[str, str, str]:
    """
    Foydalanuvchiga 6 xil takrorlanmas, qiziqarli kurs ochilish xabari va tugmasini qaytaradi.
    course_idx bo'yicha tartib bilan beriladi, shunda bitta kishiga bir xil matn takrorlanmaydi.
    """
    tpl = COURSE_UNLOCK_TEMPLATES[course_idx % len(COURSE_UNLOCK_TEMPLATES)]
    return tpl["text"](course_title), tpl["btn_text"], tpl["emoji_name"]

NOT_SUBSCRIBED_ALERT = "Siz hali barcha kanallarga a‘zo bo‘lmadingiz! ❌"
SHARE_BUTTON_TEXT = "🚀 Do‘stlarga ulashish"
REFERRAL_CONFIRMED = (
    PARTY + " Siz orqali yangi do‘stingiz — <b>{invitee}</b> qo‘shildi!\n\n"
    "👥 Jami takliflaringiz: <b>{invited}</b> ta."
)
REFERRAL_UNSUBSCRIBED_ALERT = (
    WARNING + " <b>Diqqat! Taklif balingiz kamaydi!</b>\n\n"
    "Siz taklif qilgan do‘stingiz — <b>{invitee}</b> homiy kanalimizdan chiqib ketdi.\n\n"
    "📉 Faol takliflaringiz: <b>{invited} ta</b> (-1 ta kamaydi).\n\n"
    "<i>💡 Kursni ochish uchun do‘stingizni kanalga qaytaring yoki yangi do‘stlaringizni taklif qiling!</i> " + ROCKET
)
REFERRAL_RESUBSCRIBED_ALERT = (
    PARTY + " <b>Xushxabar! Taklif balingiz qayta tiklandi!</b>\n\n"
    "Do‘stingiz — <b>{invitee}</b> homiy kanalimizga qayta a’zo bo‘ldi.\n\n"
    "📈 Faol takliflaringiz: <b>{invited} ta</b> (+1 ta qaytdi)! " + FIRE
)
REFERRAL_NEXT_GOAL = "\nKeyingi kursga yana <b>{need}</b> ta qoldi 🔥"
NEXT_COURSE_MOTIVATION = (
    FIRE + " <b>Ajoyib natija!</b>\n\n"
    "Lekin bu hali hammasi emas! Keyingi qimmatli kursimiz — <b>{next_title}</b>!\n"
    "Uni ochish uchun sizga yana bor-yo‘g‘i <b>{need} ta</b> taklif kerak!\n\n"
    "To‘xtab qolmang, do‘stlaringizni taklif qilishda davom eting! " + ROCKET
)
ALL_COURSES_UNLOCKED = (
    TROPHY + " <b>Qoyilmaqom! Barcha kurslarni ochdingiz!</b>\n\n"
    "Siz barcha kurslarni muvaffaqiyatli qo‘lga kiritdingiz. Bilim olishda omad tilaymiz! " + GRAD
)
INACTIVITY_REMINDER = (
    LIGHTNING + " <b>Keyingi qimmatli kurs sizni kutmoqda!</b>\n\n"
    "Siz allaqachon ajoyib natija ko‘rsatgansiz! Keyingi <b>{title}</b> kursini bepul ochishingizga "
    "bor-yo‘g‘i <b>{need} ta</b> do‘stingiz qoldi! " + FIRE + "\n\n"
    "Imkoniyatni boy bermang, do‘stlaringizga xabar yuboring 👇"
)
GET_INVITE_POST_BTN = "📨 Taklif postini olish"
REMINDER_MESSAGE = (
    "⏳ Taxminan <b>{days}</b> kun qoldi!\n"
    "Siz {invited} ta odam chaqirgansiz. Yana <b>{need} ta</b> chaqirsangiz, "
    "<b>{title}</b> kursi sizniki 🔥"
)


def render_progress_bar(current: int, total: int, length: int = 10) -> str:
    if total <= 0:
        return f"{'🟩' * length} 100%"
    filled = min(length, int((current / total) * length))
    percent = min(100, int((current / total) * 100))
    bar = "🟩" * filled + "⬜" * (length - filled)
    return f"{bar} {percent}%"
