# Dinamik Obuna Xabari Rejasi (SUBSCRIBE_MSG_PLAN.md) 📋

Ushbu reja foydalanuvchi botga kirganida majburiy kanallar ro'yxati tepasida chiqadigan **"Davom etish uchun kanallarga obuna bo‘ling 👇"** xabarini admin panelidan dinamik o‘zgartirish (matn yoki rasm+caption) imkoniyatini taqdim etadi.

---

## 1. Talablar
1. Foydalanuvchi kanallarga a'zo bo'lmaganida ko'rsatiladigan obuna taklifi xabarini admin o'zi qo'lda yozishi (va xohlasa rasm bilan) mumkin bo'ladi.
2. Admin paneli -> **"📢 Kanal boshqaruvi"** bo'limida yangi **"✍️ Obuna xabarini sozlash"** tugmasi paydo bo'ladi.
3. Boshqaruv imkoniyatlari:
   - Hozirgi xabarni ko'rish (Preview);
   - Yangi matn (yoki rasm+caption) yozish;
   - Standart holatga ("Davom etish uchun kanallarga obuna bo‘ling 👇") qaytarish.
4. `bot/services/subscription.py` dagi `gate()` xizmati ushbu dinamik xabarni chiqaradi.

---

## 2. Qadamlar
1. `bot/db/schema.sql` ga `subscribe_post` jadvalini qo'shish.
2. `bot/db/repositories/channels_repo.py` ga `get_subscribe_post`, `save_subscribe_post`, `reset_subscribe_post` metodlarini kiritish.
3. `bot/texts/admin/messages.py` ga admin matnlarini qo'shish.
4. `bot/keyboards/admin/` ga `BTN_SUBSCRIBE_MSG` va inline boshqaruv tugmalarini qo'shish.
5. `bot/states/admin/forms.py` ga `subscribe_post = State()` kiritish.
6. `bot/handlers/admin/channels.py` ga tahrirlash va tiklash handlerlarini ulash.
7. `bot/services/subscription.py` ga yangi dinamik xabarni ulash.
8. Testlash va GitHub ga push qilish.
