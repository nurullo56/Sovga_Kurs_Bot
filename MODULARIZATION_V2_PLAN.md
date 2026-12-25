# To‘liq Modulli Arxitektura Rejasi (MODULARIZATION_V2_PLAN.md) 🏗️

Ushbu reja foydalanuvchining talabiga binoan loyihani 100% toza, kengaytiriladigan va professional darajada to‘liq papkalar/modullarga ajratish yo‘l xaritasidir.

---

## Yangi To‘liq Modulli Tuzilma

```text
bot/
├── __init__.py
├── main.py                  # Bot kirish nuqtasi va Dispatcher sozlamalari
├── config.py                # Muhit sozlamalari (load_config)
├── constants.py             # Doimiy qiymatlar (TZ, limitlar)
│
├── utils/                   # Yordamchi utilitlar
│   ├── __init__.py
│   └── commands.py          # Telegram menyu buyruqlarini o'rnatish
│
├── middlewares/             # O‘rta qatlam
│   ├── __init__.py
│   ├── logging.py           # Update va hodisalarni loglash
│   └── throttling.py        # Spamdan himoya (rate-limiting)
│
├── callbacks/               # CallbackData fabrikalari
│   ├── __init__.py
│   ├── admin.py             # Admin navigatsiyasi, o‘chirish, kurs, broadcast
│   └── user.py              # Foydalanuvchi tugmalari (check, post, my)
│
├── states/                  # FSM holatlari
│   ├── __init__.py
│   ├── admin/               # Admin holatlari
│   │   ├── __init__.py
│   │   └── forms.py         # AdminForm (aksiya, kanal, kurs, admin, broadcast)
│   └── user/                # Foydalanuvchi holatlari (kelajak uchun tayyor)
│       └── __init__.py
│
├── texts/                   # Xabarlar va matn andozalari
│   ├── __init__.py
│   ├── admin/
│   │   ├── __init__.py
│   │   ├── greetings.py     # 15 xil tasodifiy salomlashuv
│   │   └── messages.py      # Barcha admin xabarlari, xatoliklar, hisobotlar
│   └── user/
│       ├── __init__.py
│       ├── messages.py      # Start, obuna, eslatma, progress-bar
│       └── templates.py     # Taklif posti shablonlari
│
├── keyboards/               # Klaviaturalar moduli
│   ├── __init__.py
│   ├── common.py            # Umumiy yordamchi tugmalar
│   ├── admin/
│   │   ├── __init__.py
│   │   ├── reply.py         # Reply boshqaruv panellari
│   │   └── inline.py        # Inline kurs, kanal, admin va broadcast tugmalari
│   └── user/
│       ├── __init__.py
│       ├── reply.py         # Foydalanuvchi asosiy reply tugmalari
│       └── inline.py        # Obuna, ulashish va statistika inline tugmalari
│
├── db/                      # Ma'lumotlar bazasi qatlami
│   ├── __init__.py
│   ├── schema.sql           # SQLite jadvallar strukturasi
│   ├── models.py            # Dataclass modellar (Campaign, Course, Channel)
│   └── repositories/        # SQL amallari (Jadvallar bo'yicha ajratilgan)
│       ├── __init__.py      # Unified Repository klassi
│       ├── base_repo.py     # Baza ulanishi va tranzaksiyalar
│       ├── users_repo.py    # Foydalanuvchilar va referallar
│       ├── campaigns_repo.py# Aksiya va statistika
│       ├── courses_repo.py  # Kurslar va yutuqlar (grants)
│       ├── channels_repo.py # Majburiy kanallar
│       ├── admins_repo.py   # Dinamik adminlar boshqaruvi
│       ├── reminders_repo.py# Eslatmalar va harakatsizlik nazorati
│       └── stats_repo.py    # Umumiy bot statistikasi
│
├── services/                # Sof biznes mantiq
│   ├── __init__.py
│   ├── referral.py          # Ro‘yxatdan o‘tkazish va referal hisobi
│   ├── rewards.py           # Kurslarni berish va motivatsiya
│   ├── scheduler.py         # Eslatmalar fon xizmati
│   ├── subscription.py      # Obunani tekshirish va gate()
│   └── broadcast.py         # Xabar tarqatish xizmati
│
└── handlers/                # Hodisalar va routerlar
    ├── __init__.py
    ├── errors.py            # Xatoliklarni markaziy ushlash
    ├── admin/               # Admin routerlari
    │   ├── __init__.py      # Birlashtiruvchi router
    │   ├── main.py          # Asosiy navigatsiya, bekor qilish, statistika, aksiya
    │   ├── channels.py      # Kanal qo‘shish, o‘chirish, ro‘yxat
    │   ├── courses.py       # Kurs qo‘shish, tahrirlash, o‘chirish
    │   ├── admins.py        # Admin qo‘shish, o‘chirish, ro‘yxat
    │   └── broadcast.py     # Xabar tarqatish handlerlari
    └── user/                # Foydalanuvchi routerlari
        ├── __init__.py      # Birlashtiruvchi router
        ├── start.py         # /start va ro'yxatdan o'tish
        ├── subscription.py  # Obunani tekshirish (check)
        ├── invite.py        # Taklif posti olish
        ├── stats.py         # Natijalar va kurslar holati
        └── join.py          # Chat join request
```

---

## Amalga Oshirish Bosqichlari:
1. `bot/utils/` yaratish va `commands.py` ni ko‘chirish.
2. `bot/middlewares/` (`throttling.py`, `logging.py`) yaratish.
3. `bot/callbacks/user.py` qo‘shish.
4. `bot/texts/` ni `admin/` va `user/` paketlariga ajratish.
5. `bot/keyboards/` ni `admin/` va `user/` paketlariga ajratish.
6. `bot/states/` ni `admin/` va `user/` paketlariga ajratish.
7. `bot/db/repositories/` paketini yaratib, vazifalar bo‘yicha alohida repository modullariga bo‘lish.
8. `bot/services/broadcast.py` xizmatini yaratish.
9. `bot/handlers/admin/` va `bot/handlers/user/` routerlarini alohida modullarga ajratish.
10. `bot/main.py` va barcha importlarni yangilab, loyihani test qilish.
