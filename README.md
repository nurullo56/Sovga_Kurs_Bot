# 🎓 Sovg‘a Kurs Bot (Telegram Referal va Kurs Tarqatish Boti)

Zamonaviy **aiogram 3.x** va **asinxron SQLite (aiosqlite)** asosida yaratilgan, to‘liq modulli va professional Telegram referal boti. Bot foydalanuvchilarni do‘stlarini taklif qilish orqali bepul yopiq kurslarga kirish imkoniyati bilan rag‘batlantiradi.

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg?logo=python)](https://www.python.org/)
[![aiogram](https://img.shields.io/badge/aiogram-3.x-2CA5E0.svg?logo=telegram)](https://docs.aiogram.dev/)
[![SQLite](https://img.shields.io/badge/Database-SQLite%20(aiosqlite)-003B57.svg?logo=sqlite)](https://sqlite.org/)
[![Architecture](https://img.shields.io/badge/Architecture-Clean%20%26%20Modular-success.svg)](#-loyiha-tuzilmasi)

---

## 🌟 Asosiy Imkoniyatlar va Xususiyatlar

### 👥 1. Foydalanuvchi Tizimi
- **🔗 Referal tizim (Deep-linking)**: Har bir foydalanuvchi uchun taklif havolasi (`t.me/bot?start=ref_ID`), bitta bosishda do‘stlarga ulashish va xabarni nusxalash (`CopyTextButton`).
- **🛡️ Majburiy obuna (Gatekeeper)**: Botdan foydalanish uchun bir yoki bir nechta homiy kanallarga a’zo bo‘lish sharti. Obuna bo‘lmaguncha bot funksiyalari ochilmaydi.
- **🖼️ Dinamik Tabriknoma Posti (Rasm + Caption)**: Obuna tasdiqlangach, admin tomonidan sozlangan maxsus motivatsion rasm va formatlangan qoidalar posti chiqariladi.
- **⚡ In-place yangilanish (Yagona xabar)**: Foydalanuvchi "Taklif posti", "Natijam va kurslarim" yoki "Asosiy shartlar" tugmalarini bosganida xabar ustiga yangi xabar kelmaydi — mavjud bitta xabar silliq yangilanadi.
- **📊 Vizual progress-bar va hisobot**: Foydalanuvchi takliflari soni, ochilgan (`✅ OCHILGAN`) va qulflangan (`🔒 Yana N ta qoldi`) kurslar holati hamda vizual progress (`🟩🟩🟩⬜⬜ 60%`).
- **🎁 Avtomatik kurs berish**: Yetarli ball to‘planganda kurs havolasi avtomatik yuboriladi va `ChatJoinRequest` orqali faqat shartni bajarganlarga ruxsat beriladi.
- **⏰ Motivatsion eslatmalar**: Aksiya tugashiga oz qolganda yoki foydalanuvchi 12+ soat harakatsiz qolganda avtomatik eslatuvchi fon xizmati.

### 👑 2. Ierarxik Admin Paneli (`/admin`)
- **📊 To‘liq statistika**: Jami foydalanuvchilar, tasdiqlangan takliflar va ochilgan kurslar soni.
- **📢 Kanal boshqaruvi**: Majburiy kanallarni qo‘shish (kanal postini forward qilish orqali), o‘chirish va ro‘yxatini ko‘rish.
- **📚 Kurslar boshqaruvi**: Kurs nomi, kerakli takliflar soni va yopiq kanalni ulash, kurslarni tahrirlash va o‘chirish.
- **🖼️ Tabriknoma postini boshqarish**:
  - Joriy postni ko‘rish (Preview);
  - Yangi rasm va matn yuklash (faqat rasm yoki faqat matn yuborilsa ham avvalgisini saqlab qoladi);
  - Boshlang‘ich andozaga qaytarish (Reset).
- **🗓️ Aksiya muddati**: Aksiyaning boshlanish vaqti va davomiylik kunini sozlash.
- **👑 Adminlar boshqaruvi**: Yangi yordamchi adminlarni qo‘shish va o‘chirish.
- **✉️ Xavfsiz xabar tarqatish (Broadcast)**: Barcha foydalanuvchilarga xabarni preview orqali tekshirib, xavfsiz va limitlarga mos tezlikda tarqatish.

### 🛡️ 3. O‘rta Qatlam (Middlewares)
- **⏳ Throttling (Antiflood)**: Foydalanuvchilar tomonidan tugmalarni ketma-ket haddan tashqari tez bosishining oldini oluvchi spam himoyasi.
- **📝 Event Logging**: Botga kelayotgan barcha xabarlar va hodisalarni tartibli loglash.

---

## 🏗️ Loyiha Tuzilmasi

Loyiha to‘liq **Clean Architecture** tamoyillari asosida modullashtirilgan:

```text
Sovga_Kurs_Bot/
├── bot/
│   ├── callbacks/               # aiogram 3 CallbackData fabrikalari
│   │   ├── admin.py             # Admin navigatsiyasi va amallar
│   │   └── user.py              # Foydalanuvchi tugmalari (check, post, my, welcome)
│   │
│   ├── db/                      # Ma'lumotlar bazasi qatlami
│   │   ├── models.py            # Dataclass modellar (Campaign, Course, Channel)
│   │   ├── schema.sql           # SQLite jadvallari tuzilmasi
│   │   └── repositories/        # Soha bo'yicha ajratilgan asinxron SQL modullari
│   │       ├── base_repo.py     # Asosiy ulanish va yordamchi metodlar
│   │       ├── users_repo.py    # Foydalanuvchilar va referallar
│   │       ├── campaigns_repo.py# Aksiya muddati
│   │       ├── courses_repo.py  # Kurslar va yutuqlar
│   │       ├── channels_repo.py # Majburiy kanallar
│   │       ├── admins_repo.py   # Adminlar
│   │       ├── reminders_repo.py# Eslatmalar
│   │       ├── statistics_repo.py# Statistika
│   │       └── welcome_repo.py  # Dinamik tabriknoma posti
│   │
│   ├── filters/                 # Maxsus filtrlar
│   │   └── admin.py             # IsAdminFilter
│   │
│   ├── handlers/                # Routerlar va hodisalar
│   │   ├── errors.py            # Xatoliklarni markaziy ushlash
│   │   ├── admin/               # Admin routerlari
│   │   │   ├── main.py          # Asosiy menyu, statistika va aksiya
│   │   │   ├── channels.py      # Kanallar boshqaruvi
│   │   │   ├── courses.py       # Kurslar boshqaruvi
│   │   │   ├── admins.py        # Adminlar boshqaruvi
│   │   │   ├── broadcast.py     # Xabar tarqatish
│   │   │   └── welcome.py       # Tabriknoma postini tahrirlash
│   │   └── user/                # Foydalanuvchi routerlari
│   │       ├── start.py         # /start va ro'yxatdan o'tish
│   │       ├── subscription.py  # Obunani tekshirish
│   │       ├── invite.py        # Taklif posti va havolalar
│   │       ├── statistics.py    # Natijalar va progress
│   │       └── join.py          # Kurs kanaliga so'rovlarni tasdiqlash
│   │
│   ├── keyboards/               # Tugmalar moduli
│   │   ├── common.py            # Umumiy klaviatura yordamchilari
│   │   ├── admin/               # Admin Reply va Inline tugmalari
│   │   └── user/                # Foydalanuvchi Inline tugmalari
│   │
│   ├── middlewares/             # O‘rta qatlam
│   │   ├── throttling.py        # Spamdan himoya
│   │   └── logging.py           # Hodisalarni loglash
│   │
│   ├── services/                # Sof biznes mantiq
│   │   ├── broadcast.py         # Xabar yuborish servisi
│   │   ├── referral.py          # Referal hisobi
│   │   ├── rewards.py           # Kurslarni berish
│   │   ├── scheduler.py         # Eslatmalar fon xizmati
│   │   └── subscription.py      # Kanal a'zoligini tekshirish
│   │
│   ├── states/                  # FSM holatlari
│   │   └── admin/forms.py       # AdminForm
│   │
│   ├── texts/                   # Matnlar va andozalar
│   │   ├── admin/               # Admin xabarlari va salomlashuvlari
│   │   └── user/                # Foydalanuvchi xabarlari va shablonlari
│   │
│   ├── utils/                   # Yordamchi utilitlar
│   │   └── commands.py          # Telegram menyu buyruqlarini o'rnatish
│   │
│   ├── config.py                # Konfiguratsiya yuklovchi
│   ├── constants.py             # O'zgarmas kattaliklar (TZ, limitlar)
│   └── main.py                  # Bot kirish nuqtasi
│
├── requirements.txt             # Kerakli Python kutubxonalari
├── run.py                       # Ildizdan ishga tushirish skripti
└── PROJECT_MEMORY.md            # Loyiha arxitekturasi va xotirasi
```

---

## 🚀 O‘rnatish va Ishga Tushirish

### 1. Talablar
- Python 3.11 yoki undan yuqori versiya.
- [BotFather](https://t.me/BotFather) orqali olingan bot tokeni.

### 2. Loyihani yuklab olish
```bash
git clone https://github.com/nurullo56/Sovga_Kurs_Bot.git
cd Sovga_Kurs_Bot
```

### 3. Virtual muhitni yaratish va faollashtirish
**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Bog‘liqliklarni o‘rnatish
```bash
pip install -r requirements.txt
```

### 5. Muhit sozlamalari (`.env`)
Loyiha ildizida `.env.example` asosida `.env` faylini yarating va ma’lumotlarni kiriting:
```env
BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrSTUvwxYZ
ADMIN_IDS=123456789,987654321
DB_PATH=bot.db
```

### 6. Botni ishga tushirish
```bash
python run.py
```

---

## ⚙️ Sozlash Bo‘yicha Maslahatlar

1. **Botni kanallarga admin qilish**: Majburiy kanallarga va kurs kanallariga botni qo‘shib, unga **"Invite Users via Link"** (Taklif havolalarini yaratish) huquqini bering.
2. **Kanal qo‘shish**: `/admin` paneliga kiring -> `📢 Kanal boshqaruvi` -> `➕ Kanal qo‘shish` -> Kanaldagi istalgan xabarni botga forward qiling.
3. **Kurs qo‘shish**: Avval aksiya muddatini belgilang (`🗓 Aksiya muddati`), so‘ng `📚 Kurs boshqaruvi` -> `➕ Kurs qo‘shish` bo‘limidan kerakli ball va kurs kanalidan post forward qiling.
4. **Tabriknoma postini o‘rnatish**: `/admin` -> `🖼 Tabriknoma posti` orqali rasm va matnni istalgan paytda o‘zgartirishingiz mumkin.

---

## 📄 Litsenziya

Ushbu loyiha shaxsiy va tijoriy maqsadlarda foydalanish uchun ochiq. Mualliflik huquqlari himoyalangan.
