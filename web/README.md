# Telegram Mini App Dashboard Qo'llanmasi 📱

Ushbu papkada **Sovg'a Kurs Boti** uchun zamonaviy va interaktiv Telegram Web App (Mini App) joylashgan.

## Qanday ishga tushiriladi?

Telegram Mini App ishlashi uchun sahifa **HTTPS** protokoliga ega bo'lishi shart (Telegram talabi).

### 1-usul: GitHub Pages (1 daqiqada bepul)
1. Ushbu `web/index.html` faylini GitHub omboringizga yuklang (yoki alohida `gh-pages` reposiga).
2. GitHub repository sozlamalaridan: `Settings -> Pages -> Deploy from branch -> main / web` ni tanlang.
3. Sizga berilgan havolani (masalan: `https://username.github.io/Sovga_Kurs_Bot/web/`) `.env` faylidagi `MINI_APP_URL` parametriga yozing:
   ```env
   MINI_APP_URL=https://username.github.io/Sovga_Kurs_Bot/web/
   ```

### 2-usul: Vercel / Cloudflare Pages / Netlify (Bepul va eng tezkor)
1. `web` papkasini Vercel'ga torting (`vercel deploy`) yoki Cloudflare Pages orqali ulang.
2. Olingan `https://...vercel.app` havolasini `.env` dagi `MINI_APP_URL` ga joylang.

---

Endi botingizda admin "📊 Statistika" tugmasini bosganida avtomatik ravishda **"📱 Interaktiv Dashboard (Mini App)"** inline tugmasi chiqadi va Telegram ichida to'liq ekranli interaktiv boshqaruv paneli ochiladi!
