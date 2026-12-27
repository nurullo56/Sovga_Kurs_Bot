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

### `bot/` (Ilova ildizi)
- 📄 `bot/__init__.py` — Bot paketining initsializatsiya fayli.
- 📄 `bot/main.py` — Botni ishga tushirish, dispatcher, routerlar, ma'lumotlar bazasi, scheduler va bot yoqilganda/o'chganda adminga bildirishnoma yuborish nuqtasi.
- 📄 `bot/config.py` — Konfiguratsiya yuklovchi (`load_config`).
- 📄 `bot/constants.py` — Vaqt mintaqasi (`Asia/Tashkent`), kanal limitlari va eslatma kunlari.
- 📄 `bot/commands.py` — Telegram chap pastki "Menu" buyruqlarini foydalanuvchi va admin uchun alohida sozlash.
### `bot/keyboards/` (Tugmalar moduli)
- 📄 `bot/keyboards/__init__.py` — Barcha klaviaturalar eksporti.
- 📄 `bot/keyboards/common.py` — Umumiy yordamchi tugma funksiyalari (`markup`, `link_kb`).
- 📄 `bot/keyboards/user.py` — Foydalanuvchi menyusi, ulashish va bitta bosishda xabarni nusxalash (`CopyTextButton`), obuna tugmalari hamda xavfsizlik tekshiruvi WebApp tugmasi (`device_verify_kb`).
- 📄 `bot/keyboards/admin.py` — Admin boshqaruv paneli ierarxik Reply tugmalari (Asosiy menyu, Kanal boshqaruvi, Kurs boshqaruvi, Admin boshqaruvi) va inline boshqaruv klaviaturalari (`stats_options_kb`, `emoji_wizard_kb` orqali Custom Emojilar ustasi tugmalari, xabar tarqatishda oxirgi tasdiq va rad etish tugmalari `broadcast_confirm_kb`, `broadcast_final_confirm_kb`).

### `bot/texts/` (Bot matnlari va xabarlar)
- 📄 `bot/texts/__init__.py` — Matnlar moduli eksporti.
- 📄 `bot/texts/user.py` — Foydalanuvchiga yuboriladigan xabarlar va shablonlar (start, taklif, eslatma, obuna, keyingi kurs motivatsiyasi, vizual progress-bar `render_progress_bar`, bot nomi `BOT_NAME`, bio `BOT_SHORT_DESCRIPTION`, tavsif `BOT_DESCRIPTION`).
- 📄 `bot/texts/admin.py` — Admin paneliga oid xabarlar, xatolik matnlari va 15 xil dinamik salomlashuv andozalari (profil havolasi bilan).

### `bot/filters/` (Maxsus Filtrlar)
- 📄 `bot/filters/__init__.py` — Filtrlar paketi eksporti.
- 📄 `bot/filters/admin.py` — Admin huquqini tekshiruvchi maxsus filtr (`IsAdminFilter`).

### `bot/handlers/` (Routerlar va Hodisalar)
- 📄 `bot/handlers/__init__.py` — Handlerlar paketi eksporti.
- 📄 `bot/handlers/admin/main.py` — Admin asosiy paneli, navigatsiya va tezkor amallar handleri.
- 📄 `bot/handlers/admin/courses_manage.py` — Kurslarni yaratish, tahrirlash, o'chirish va ro'yxatini boshqarish handleri.
- 📄 `bot/handlers/admin/channels_manage.py` — Majburiy homiy kanallarni qo'shish, o'chirish va obuna postini sozlash handleri.
- 📄 `bot/handlers/admin/admins_manage.py` — Adminlarni qo'shish, o'chirish va ro'yxatini boshqarish handleri.
- 📄 `bot/handlers/admin/broadcast.py` — Ikki bosqichli xavfsiz va shaxsiylashtirilgan ({fullname}) xabar tarqatish tizimi.
- 📄 `bot/handlers/admin/welcome.py` — Tabriknoma posti (rasm va matn)ni sozlash handleri.
- 📄 `bot/handlers/admin/emojis_wizard.py` — Telegram Premium Custom Emojilarni sozlash ustasi handleri.
- 📄 `bot/handlers/channel.py` — Homiy kanallarda a'zolik o'zgarishini (`ChatMemberUpdated`) nazorat qilib, foydalanuvchi kanaldan chiqqanda referal ballini ayirish (-1) va qaytib kirganda tiklash (+1) handleri.
- 📄 `bot/handlers/user.py` — Foydalanuvchi buyruqlari va hodisalari (`my_stats` da ochilgan/qulflangan kurslar, xavfsizlik tekshiruvi `verify.py` va vizual progress-bar).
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
- 📄 `bot/db/repositories.py` — Baza bilan asinxron ishlash, adminlarni dinamik boshqarish, qurilmalarni ro'yxatga olish (`devices_repo.py`), faol referallarni nazorat qilish (`deactivate_referral`, `reactivate_referral`), statistika olish va kurslarni boshqarish.

### `bot/services/` (Biznes mantiq)
- 📄 `bot/services/__init__.py` — Servislar paketi eksporti.
- 📄 `bot/services/referral.py` — Foydalanuvchilarni ro'yxatdan o'tkazish, referallarni tasdiqlash va taklif qilgan odamga yangi do'stining to'liq ismi (Full Name va profil havolasi) bilan xabar yuborish.
- 📄 `bot/services/charts.py` — Matplotlib orqali Telegram Dark mavzusida Donut chart va Bar chart bilan boyitilgan infografika rasmini xotirada tezkor generatsiya qilish servisi (`generate_stats_infographic`).
- 📄 `bot/services/rewards.py` — Yetarli referal to'plaganda kursga kirish havolasini yaratish, foydalanuvchiga yuborish (bitta foydalanuvchiga bir xil matn takrorlanmasligi uchun 6 xil tartibli shablon `COURSE_UNLOCK_TEMPLATES` orqali) va darhol keyingi kursga motivatsiya berish (`NEXT_COURSE_MOTIVATION`).
- 📄 `bot/services/scheduler.py` — Aksiya muddati tugashiga oz qolganda va keyingi kurs uchun 12+ soat harakatsiz qolganlarga avtomatik motivatsiya eslatmalarini yuboruvchi fon xizmati.
- 📄 `bot/services/subscription.py` — Majburiy kanallarga foydalanuvchi obunasini tekshirish va `gate()` darvoza xizmati.

### `web/` (Telegram Mini App Dashboard va Xavfsizlik)
- 📄 `web/index.html` — Telegram WebApp SDK, Chart.js va Tailwind CSS yordamida interaktiv statistik dashboard (`https://app.smart-tools.uk/index.html`).
- 📄 `web/verify.html` — Bitta telefondan bir nechta akkaunt ochib firibgarlik qilishni to'xtatuvchi 0.8 soniyalik zamonaviy Cyberpunk/Glassmorphism uslubidagi lazerli skaner va qurilma barmoq izi (fingerprint) tekshiruv sahifasi (`https://app.smart-tools.uk/verify.html`).
- 📄 `web/README.md` — Mini App dashboardini joylashtirish va `.env` dagi `MINI_APP_URL` ga ulash yo'riqnomasi (Cloudflare Worker `sovga-kurs-miniapp` orqali `https://app.smart-tools.uk` ga joylashtirilgan).

### `bot/utils/` (Yordamchi utilitlar)
- 📄 `bot/utils/commands.py` — Telegram chap pastki menyu komandalari (`set_bot_commands`) hamda bot profili (Nomi, Bio va "Bu bot nimalar qila oladi?" tavsifi)ni Telegram serveriga biriktiruvchi servis (`set_bot_profile`).
- 📄 `bot/utils/emojis.py` — Telegram Premium Custom Emojilar tizimi: `custom_btn` (Telegram Bot API 9.4+ style va icon_custom_emoji_id), `tg_emoji` xavfsiz formatlovchi va `strip_custom_emojis` (DOCUMENT_INVALID xatolarining oldini oluvchi zaxira tozalash funksiyasi).
- 📄 `bot/handlers/admin/emojis_wizard.py` — 16 bosqichli Telegram Premium Custom Emojilarni sozlash ustasi (`/setemojis` va «✨ Emojilarni sozlash»); sovg'a, olov, chaqmoq, qalpoqcha, raketa, kubok, toj, statistika, qalqon, tasdiq, ogohlantirish, tabriklash, orqaga qaytish (`back`), asosiy shartlar (`terms`), bot yoqilishi (`bot_online`) va bot to'xtatilishi (`bot_offline`) tugma va xabarlarini to'liq jonli animatsiyali emojilar bilan ta'minlaydi.
