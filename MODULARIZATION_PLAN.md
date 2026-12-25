# Modulli Arxitektura va Qayta Tuzilma Rejasi (MODULARIZATION_PLAN.md) 🏗️

Ushbu reja **Sovg'a Kurs Bot** loyihasini professional, kengaytiriladigan va toza kod (Clean Architecture) andozalariga mos ravishda modullashtirish bo'yicha takliflar va bosqichlarni o'z ichiga oladi.

---

## 1. Joriy Holat Tahlili va Kamchiliklar

Hozirgi kod ixcham yozilgan, ammo loyiha kattalashgani sari quyidagi muammolar yuzaga keladi:
1. **FSM States aralashib ketgan**: `Form(StatesGroup)` to'g'ridan-to'g'ri `bot/handlers/admin.py` ichida e'lon qilingan.
2. **String asosidagi Callback'lar**: `del:ch:123`, `adm:channel` kabi xom matnli callback_data ishlatilgan (`call.data.split(":")`). Bu yozuv xatolariga (typo) va turlarni tekshira olmaslikka olib keladi. Aiogram 3 da `CallbackData` fabrikasi ishlatilishi kerak.
3. **Hardcoded Matnlar**: Barcha xabarlar, emojilar va formatlangan matnlar to'g'ridan-to'g'ri handlerlar ichida yozilgan. Matnni o'zgartirish uchun handler kodini titkilash kerak bo'ladi.
4. **Filtrlar va Huquqlar**: Adminlik tekshiruvi router darajasida inline filter bilan qilingan (`F.from_user.id.in_(admin_ids)`). Alohida `IsAdminFilter` filtri yaratilsa, kod o'qilishi ancha osonlashadi.
5. **Darvoza (Gate) mantig'i**: Majburiy obunani tekshiruvchi `gate()` funksiyasi `bot/handlers/user.py` ichida turibdi, aslida bu xizmat (service) yoki middleware bo'lishi lozim.

---

## 2. Tavsiya Etilayotgan Yangi Modulli Tuzilma

```text
bot/
├── __init__.py
├── main.py                  # Botni ishga tushirish (entrypoint)
├── config.py                # Muhit sozlamalari
├── constants.py             # Limitlar, vaqt zonalari va o'zgarmaslar
│
├── callbacks/               # CallbackData fabrikalari (tiplashtirilgan)
│   ├── __init__.py
│   └── admin.py             # AdminActionCallback, DeleteCallback
│
├── states/                  # FSM holatlari
│   ├── __init__.py
│   └── admin.py             # CampaignState, ChannelState, CourseState
│
├── filters/                 # Maxsus filtrlar
│   ├── __init__.py
│   └── admin.py             # IsAdminFilter
│
├── texts/                   # Bot matnlari va xabar shablonlari
│   ├── __init__.py
│   ├── user.py              # Foydalanuvchi xabarlari (start, obuna, post...)
│   └── admin.py             # Admin xabarlari va takliflari
│
├── keyboards/               # Tugmalar moduli
│   ├── __init__.py
│   ├── common.py            # Umumiy va qayta ishlatiluvchi tugmalar
│   ├── user.py              # Foydalanuvchi menyusi va obuna tugmalari
│   └── admin.py             # Admin paneli va o'chirish klaviaturalari
│
├── middlewares/             # O'rta qatlam (middleware)
│   ├── __init__.py
│   ├── logging.py           # Hodisalarni loglash
│   └── throttling.py        # Spamdan himoya (rate limiting)
│
├── handlers/                # Routerlar va hodisa qabul qiluvchilar
│   ├── __init__.py
│   ├── admin.py             # Faqat admin hodisalari
│   ├── user.py              # Faqat foydalanuvchi hodisalari
│   └── errors.py            # Xatoliklarni markaziy tutuvchi handler
│
├── services/                # Sof biznes mantiq
│   ├── __init__.py
│   ├── referral.py          # Referal hisob-kitobi
│   ├── rewards.py           # Kurslarni ulashish
│   ├── scheduler.py         # Eslatmalar fon xizmati
│   └── subscription.py      # Kanallar tekshiruvi va gate xizmati
│
└── db/                      # Ma'lumotlar bazasi qatlami
    ├── __init__.py
    ├── schema.sql           # Jadvallar tuzilmasi
    ├── models.py            # Dataclass modellar (User, Campaign, Course, Channel)
    └── repositories.py      # Asinxron SQL repository
```

---

## 3. Bosqichma-bosqich Amalga Oshirish Rejasi

### 1-bosqich: Baza va Tiplarni Ajratish
- Dataclass modellarini (`Campaign`, `Course`, `Channel`) `bot/db/models.py` ga alohida ajratish.
- O'zgarmas kattaliklarni (`MAX_CHANNELS`, `MIN_CHANNELS`, `TZ`) `bot/constants.py` ga joylash.

### 2-bosqich: Holatlar va CallbackData Fabrikalari
- `bot/states/admin.py` — Admin FSM holatlarini tartiblash.
- `bot/callbacks/admin.py` — aiogram 3 `CallbackData` orqali xavfsiz va tushunarli callback_data yaratish.

### 3-bosqich: Matnlar va Klaviaturalarni Bo'lish
- Barcha qattiq yozilgan (hardcoded) matnlarni `bot/texts/` moduliga olib chiqish.
- Klaviaturalarni `bot/keyboards/admin.py` va `bot/keyboards/user.py` ga ajratish.

### 4-bosqich: Filtrlar va Middleware
- `IsAdminFilter` filtri orqali admin tekshiruvini go'zal va aniq qilish.
- Markaziy xatolik tutuvchi `errors.py` routerini ulash.

### 5-bosqich: Handlerlar va Servislarni Tozalash
- Handlerlardan ortiqcha xom mantiqni olib tashlab, faqat servislar bilan bog'lash.
- `bot/main.py` da barcha router va middleware'larni toza qilib registratsiya qilish.

---

## 4. Kutilayotgan Natija
- Kod 100% o'qilishi oson va testlashga tayyor bo'ladi.
- Yangi funksiya qo'shish (masalan: statistika, kurslar bo'yicha to'liq hisobot, broadcast) juda osonlashadi.
- Bot xatolari keskin kamayadi.
