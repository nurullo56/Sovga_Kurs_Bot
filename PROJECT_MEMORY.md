# Loyiha Xotirasi (PROJECT_MEMORY.md) 🧠

## Loyiha Haqida
- **Nomi**: Sovg'a Kurs Bot (Telegram Referal va Kurs Tarqatish Boti)
- **Asosiy texnologiyalar**: Python 3.11+, aiogram 3.x, aiosqlite, SQLite

---

## Modullar va Fayllar Vazifasi

### Asosiy Fayllar
- 📄 `.env` — Mahalliy muhit sozlamalari (token, admin IDlar, DB yo'li).
- 📄 `.env.example` — Muhit o'zgaruvchilari uchun shablon.
- 📄 `.gitignore` — Git omboriga maxfiy va kesh fayllar tushib ketishining oldini oluvchi qoidalar.
- 📄 `requirements.txt` — Loyiha bog'liqliklari (aiogram, aiosqlite, python-dotenv).
- 📄 `run.py` — Botni ildizdan qulay ishga tushirish kirish nuqtasi.
- 📄 `MODULARIZATION_PLAN.md` — Loyihani modullashtirish va qayta tuzish bo'yicha arxitektura rejasi.

### `bot/` (Ilova ildizi)
- 📄 `bot/__init__.py` — Bot paketining initsializatsiya fayli.
- 📄 `bot/main.py` — Botni ishga tushirish, dispatcher, routerlar, ma'lumotlar bazasi, scheduler va bot yoqilganda/o'chganda adminga bildirishnoma yuborish nuqtasi.
- 📄 `bot/config.py` — Konfiguratsiya yuklovchi (`load_config`).
- 📄 `bot/constants.py` — Vaqt mintaqasi (`Asia/Tashkent`), kanal limitlari va eslatma kunlari.
- 📄 `bot/commands.py` — Telegram chap pastki "Menu" buyruqlarini foydalanuvchi va admin uchun alohida sozlash.
### `bot/keyboards/` (Tugmalar moduli)
- 📄 `bot/keyboards/__init__.py` — Barcha klaviaturalar eksporti.
- 📄 `bot/keyboards/common.py` — Umumiy yordamchi tugma funksiyalari (`markup`, `link_kb`).
- 📄 `bot/keyboards/user.py` — Foydalanuvchi menyusi, ulashish va bitta bosishda xabarni nusxalash (`CopyTextButton`), obuna tugmalari.
- 📄 `bot/keyboards/admin.py` — Admin boshqaruv paneli ierarxik Reply tugmalari (Asosiy menyu, Kanal boshqaruvi, Kurs boshqaruvi, Admin boshqaruvi) va inline boshqaruv klaviaturalari.

### `bot/texts/` (Bot matnlari va xabarlar)
- 📄 `bot/texts/__init__.py` — Matnlar moduli eksporti.
- 📄 `bot/texts/user.py` — Foydalanuvchiga yuboriladigan xabarlar va shablonlar (start, taklif, eslatma, obuna, keyingi kurs motivatsiyasi, vizual progress-bar `render_progress_bar`).
- 📄 `bot/texts/admin.py` — Admin paneliga oid xabarlar, xatolik matnlari va 15 xil dinamik salomlashuv andozalari (profil havolasi bilan).

### `bot/filters/` (Maxsus Filtrlar)
- 📄 `bot/filters/__init__.py` — Filtrlar paketi eksporti.
- 📄 `bot/filters/admin.py` — Admin huquqini tekshiruvchi maxsus filtr (`IsAdminFilter`).

### `bot/handlers/` (Routerlar va Hodisalar)
- 📄 `bot/handlers/__init__.py` — Handlerlar paketi eksporti.
- 📄 `bot/handlers/admin.py` — Admin paneli, ierarxik menyular, kurslarni tahrirlash, adminlarni boshqarish va xavfsiz xabar tarqatish (Broadcast) tizimi.
- 📄 `bot/handlers/user.py` — Foydalanuvchi buyruqlari va hodisalari (`my_stats` da ochilgan/qulflangan kurslar va vizual progress-bar).
- 📄 `bot/handlers/errors.py` — Kutilmagan xatoliklarni markaziy tutuvchi va loglovchi router.

### `bot/states/` (FSM Holatlari)
- 📄 `bot/states/__init__.py` — Holatlar paketi eksporti.
- 📄 `bot/states/admin.py` — Admin paneli FSM holatlari (`AdminForm`).

### `bot/callbacks/` (CallbackData Fabrikalari)
- 📄 `bot/callbacks/__init__.py` — CallbackData paketi eksporti.
- 📄 `bot/callbacks/admin.py` — Admin navigatsiyasi (`AdminNavCallback`) va elementlarni o'chirish (`DeleteItemCallback`) fabrikalari.

### `bot/db/` (Ma'lumotlar bazasi)
- 📄 `bot/db/__init__.py` — DB paketining initsializatsiya fayli va modellar eksporti.
- 📄 `bot/db/schema.sql` — SQLite jadval tuzilmalari (`admins`, `users`, `campaigns`, `referrals`, `courses`, `grants`, `reminders` va `reminded_at` vaqt ustuni, `required_channels`).
- 📄 `bot/db/models.py` — Dataclass modellar (`Campaign`, `Course`, `Channel`).
- 📄 `bot/db/repositories.py` — Baza bilan asinxron ishlash, adminlarni dinamik boshqarish (`add_admin`, `delete_admin`, `is_admin`), statistika olish, kurslarni tahrirlash va harakatsiz foydalanuvchilarni aniqlash (`inactivity_reminder_targets`).

### `bot/services/` (Biznes mantiq)
- 📄 `bot/services/__init__.py` — Servislar paketi eksporti.
- 📄 `bot/services/referral.py` — Foydalanuvchilarni ro'yxatdan o'tkazish, referallarni tasdiqlash va taklif qilgan odamga yangi do'stining to'liq ismi (Full Name va profil havolasi) bilan xabar yuborish.
- 📄 `bot/services/rewards.py` — Yetarli referal to'plaganda kursga kirish havolasini yaratish, foydalanuvchiga yuborish va darhol keyingi kursga motivatsiya berish (`NEXT_COURSE_MOTIVATION`).
- 📄 `bot/services/scheduler.py` — Aksiya muddati tugashiga oz qolganda va keyingi kurs uchun 12+ soat harakatsiz qolganlarga avtomatik motivatsiya eslatmalarini yuboruvchi fon xizmati.
- 📄 `bot/services/subscription.py` — Majburiy kanallarga foydalanuvchi obunasini tekshirish va `gate()` darvoza xizmati.
