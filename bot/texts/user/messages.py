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
REFERRAL_STATS = "👥 Takliflaringiz: {invited} ta"
COURSE_GRANTED = "🎁 <b>{title}</b> kursi ochildi!"
ENTER_COURSE = "Kursga kirish"
NOT_SUBSCRIBED_ALERT = "Siz hali barcha kanallarga a‘zo bo‘lmadingiz! ❌"
SHARE_BUTTON_TEXT = "🚀 Do‘stlarga ulashish"
REFERRAL_CONFIRMED = (
    "🎉 Siz orqali yangi do‘stingiz — <b>{invitee}</b> qo‘shildi!\n\n"
    "👥 Jami takliflaringiz: <b>{invited}</b> ta."
)
REFERRAL_NEXT_GOAL = "\nKeyingi kursga yana <b>{need}</b> ta qoldi 🔥"
NEXT_COURSE_MOTIVATION = (
    "🔥 <b>Ajoyib natija!</b>\n\n"
    "Lekin bu hali hammasi emas! Keyingi qimmatli kursimiz — <b>{next_title}</b>!\n"
    "Uni ochish uchun sizga yana bor-yo‘g‘i <b>{need} ta</b> taklif kerak!\n\n"
    "Töxtab qolmang, döstlaringizni taklif qilishda davom eting! 🚀"
)
ALL_COURSES_UNLOCKED = (
    "🏆 <b>Qoyilmaqom! Barcha kurslarni ochdingiz!</b>\n\n"
    "Siz barcha kurslarni muvaffaqiyatli qölga kiritdingiz. Bilim olishda omad tilaymiz! 🎓"
)
INACTIVITY_REMINDER = (
    "⚡️ <b>Keyingi qimmatli kurs sizni kutmoqda!</b>\n\n"
    "Siz allaqachon ajoyib natija körsatgansiz! Keyingi <b>{title}</b> kursini bepul ochishingizga "
    "bor-yo‘g‘i <b>{need} ta</b> döstingiz qoldi! 🔥\n\n"
    "Imkoniyatni boy bermang, döstlaringizga xabar yuboring 👇"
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
