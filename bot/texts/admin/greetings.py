import random

ADMIN_GREETINGS = [
    "Salom, {user}! Xush kelibsiz! Bugun qaysi amalni bajaramiz? 🚀",
    "Qalaysiz, {user}! Boshqaruv paneli xizmatingizda. Qayerdan başlaymiz? ⚙️",
    "Ajoyib kun, {user}! Bot sozlamalari tayyor. Qaysi bölimni tanlaysiz? ✨",
    "Assalomu alaykum, hurmatli {user}! Bugun qanday vazifalarni amalga oşiramiz? 🎯",
    "Salom, {user}! Kayfiyatlar a'lomi? Qaysi bölim ustida işlaymiz? 💼",
    "Xush kördik, {user}! Admin paneliga xush kelibsiz. Qaysi amalni bajaramiz? 👑",
    "Salom, {user}! Bot tizimi me'yorda işlamoqda. Nimalarni tekşiramiz? 📈",
    "Kuningiz xayrli ötsin, {user}! Boshqaruv uçun qaysi bölimni tanlaysiz? 🌟",
    "Salom, {user}! Bugun yangi kurslar yoki kanallarni sozlaymizmi? 📚",
    "Xush kelibsiz, {user}! Barcha xizmatlar shay holatda. Qaysi amalni tanlaysiz? 🫡",
    "Salom, {user}! Bot statistikasini tekşiramizmi yoki aksiya muddati bilan işlaymizmi? 📊",
    "Ajoyib vaqtda keldingiz, {user}! Bugungi rejamiz qanday? 🚀",
    "Salom, aziz {user}! Qaysi amalni birgalikda bajaramiz? 🤝",
    "Boshqaruv markaziga xush kelibsiz, {user}! Qaysi xizmatni tanlaysiz? 🎛️",
    "Salom, {user}! Bot faol holatda. Qaysi sozlamani özgartiramiz? ⚡",
]


def get_random_admin_greeting(user_mention: str) -> str:
    template = random.choice(ADMIN_GREETINGS)
    return template.format(user=user_mention)
