# Dinamik Tabriknoma Posti Rejasi (WELCOME_POST_PLAN.md) 📋

Ushbu reja foydalanuvchi kanallarga majburiy obuna bo‘lib, **"✅ Tekshirish"** tugmasini bosganida (yoki botga kirganida) ko‘rsatiladigan rasmli va matnli tabriknoma postini yaratish hamda uni admin panelidan dinamik o‘zgartirish imkoniyatini taqminlaydi.

---

## 1. Talablar
1. Foydalanuvchi majburiy obunani tasdiqlaganidan so‘ng (va `/start` bosganda agar a’zo bo‘lsa), bot unga rasmli yoki matnli tabriknoma xabarini chiqaradi.
2. Xabar tagida **"📨 Taklif posti"** va **"📊 Natijam va kurslarim"** tugmalari bo‘ladi.
3. Boshlang‘ich andoza matni:
```text
Tabriklayman!
Siz darslarga bepul kirish uchun 1-qadamni tashladingiz.

🔥Sharti oddiy: 
Botga taklif qilgan har 4 ta yaqiningiz uchun 1 tadan kurs oling!

• 2 ta taklif — “Sovunli gul” hunar kursi
• 4 ta taklif — “Napaleon va Palovxonto’ra” kursi
• 8 ta taklif — 10 xil trenddagi sotuvbob shirinlik retsepti
• 12 ta taklif — Sun’iy intellekt masterclass
• 15 ta taklif — 8 xil davlatdan buyurtma qilish kursi

✅ Shartni bajarasiz-u, darsga kirish uchun botning o’zi sizga darhol ssilka beradi.


🫆 “Taklif posti” tugmasi ustiga bosing davom etish uchun👇🏻
```
4. Admin panelida **"🖼 Tabriknoma posti"** menyusi bo‘ladi:
   - Joriy postni ko‘rish (Preview);
   - Yangi rasm + izoh (caption) yoki faqat matn yuborish orqali yangilash;
   - Standart holatiga qaytarish (Reset).

---

## 2. Amalga Oshirish Bosqichlari

1. **Ma'lumotlar bazasi (`bot/db/`)**:
   - `schema.sql` ga `welcome_post` jadvalini qo‘shish: `photo_file_id`, `caption`, `updated_at`.
   - `bot/db/repositories/welcome.py` yaratib, `get_welcome_post()`, `save_welcome_post()`, `reset_welcome_post()` funksiyalarini kiritish.
   - `bot/db/repositories/__init__.py` dagi `Repository` ga ulash.

2. **Matnlar (`bot/texts/`)**:
   - `bot/texts/user/messages.py`: `DEFAULT_WELCOME_POST` matnini joylash.
   - `bot/texts/admin/messages.py`: Admin menyusi, tahrirlash va tasdiqlash matnlarini joylash.

3. **Klaviaturalar va FSM (`bot/keyboards/`, `bot/states/`)**:
   - `bot/keyboards/admin/reply.py`: `BTN_WELCOME_POST = "🖼 Tabriknoma posti"` qo‘shish.
   - `bot/keyboards/admin/inline.py`: `welcome_post_mgmt_kb()` inline klaviaturasini yaratish.
   - `bot/states/admin/forms.py`: `welcome_post = State()` holatini kiritish.
   - `bot/callbacks/admin.py`: `WelcomeActionCallback` qo‘shish.

4. **Handlerlar (`bot/handlers/`)**:
   - `bot/handlers/admin/welcome.py`: Admin tomonidan postni ko‘rish, tahrirlash va tiklash routeri.
   - `bot/handlers/user/subscription.py`: "✅ Tekshirish" bosilganda bazadagi tabriknoma xabarini (rasm + caption yoki matn) yuborish.
   - `bot/handlers/user/start.py`: `/start` bosilganda agar a'zo bo'lsa tabriknoma postini yuborish.

5. **Testlash va Yakunlash**:
   - Barcha o'zgarishlarni Python orqali sinovdan o'tkazish.
