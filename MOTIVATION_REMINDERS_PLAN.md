# Keyingi Kursga Motivatsiya va Avtomatik Eslatmalar Rejasi 🎯

Ushbu reja foydalanuvchi 1-kursni yutib olgandan keyin töxtab qolmasligi, keyingi (2- va undan keyingi) kurslarni ham ochishi uçun avtomatik motivatsiya va eslatma xabarlari yuborish mexanizmini joriy etadi.

---

## 1. Asosiy Maqsad va Mexanizm

Foydalanuvchi birinchi kursni olgandan söng:
1. **Kurs ochilgandagi birinchi turtki (Immediate Next Goal)**:
   - 1-kurs ochilishi bilan bot foydalanuvchiga kurs havolasini beradi va DARHOL keyingi kurs haqida xabar beradi:
   > *"🔥 Tabriklaymiz! 1-kursni qo‘lga kiritdingiz! Lekin bu hali hammasi emas! Keyingi kursimiz — **{next_title}**! Uni ochish uchun sizga yana bor-yo‘g‘i **{need} ta** taklif kerak! To‘xtab qolmang! 🚀"*
   - Tagida qulay `📨 Taklif postini olish` tugmasi böladi.

2. **Harakatsizlikni aniqlash va avtomatik eslatma (Inactivity Reminder Scheduler)**:
   - Agar foydalanuvchi biror kursni ochgan bölsa (yoki taklif boshlagan bölsa), lekin oxirgi taklifidan söng ma'lum vaqt (masalan, 12-24 soat) davomida hech kimni taklif qilmasa va keyingi kursga yetmagan bölsa:
   - Fon xizmati (`scheduler.py`) buni aniqlaydi va unga qiziqtiruvçi eslatma yuboradi:
   > *"⚡️ **Salom! Keyingi qimmatli kurs esingizdan chiqmadimi?**\nSiz allaqachon ajoyib natija ko‘rsatgansiz! Keyingi **{next_title}** kursini bepul qo‘lga kiritishingizga bor-yo‘g‘i **{need} ta** do‘stingiz qoldi! 🔥\n\nImkoniyatni boy bermang, do‘stlaringizni taklif qiling 👇"*
   - Xabar tagida `📋 Taklif postini olish` va `🚀 Do‘stlarga ulashish` tugmalari böladi.
   - Ketma-ket bezor qilmasligi uçun har bir kurs pog‘onasi uçun eslatmalar vaqti va soni nazorat qilinadi (`reminders` jadvali orqali).

3. **`📊 Natijam va kurslarim` bölimida Vizual Progress Bar**:
   - Foydalanuvçi öz holatini tekshirganda, qaysi kurslar ochilgani va keyingisiga qança qolgani chiroyli grafik progress bilan körsatiladi:
   ```text
   📊 Sizning natijangiz:
   👥 Jami takliflaringiz: 3 ta

   📚 Kurslar:
   ✅ 1. Logistika & Dispatch (3 ta) — OCHILGAN 🎁
   🔒 2. IT Dasturlash (7 ta) — Yana 4 ta qoldi!
   Progress: [████░░░░░░] 42%
   ```

---

## 2. Amalga Oşiriş Qadamlari

1. **`bot/db/schema.sql` va `repositories.py`**:
   - Foydalanuvçining oxirgi referal vaqti yoki harakatsizlik vaqtini tekşiriş funksiyasini qöşiş (`get_inactive_users_for_next_course`).
2. **`bot/texts/user.py`**:
   - Keyingi kursga motivatsiya va harakatsizlik eslatma matnlarini yangi özbek lotin alifbosida shakllantiriş.
3. **`bot/services/rewards.py`**:
   - Kurs ochilganda keyingi kurs bor-yöqligini tekşirib, agar bölsa, unga motivatsiya xabarini qöşiб jönatiş.
4. **`bot/services/scheduler.py`**:
   - Harakatsiz qolgan foydalanuvçilarga vaqti-vaqti bilan (kuniga 1 marta me'yorida) avtomatik motivatsiya xabarlarini yuboriş.
5. **`bot/handlers/user.py`**:
   - `📊 Natijam va kurslarim` bosilganda vizual progress-bar bilan to‘liq hisobot chiqarish.
6. **Sinov va Tekshirish**:
   - Botni qayta ishga tushirib, barcha xabarlar va tugmalar to‘g‘ri ishlashini tekshirish.
