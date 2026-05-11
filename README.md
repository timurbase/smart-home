# Smart Home — Real Vaqt Aqlli Uy Boshqaruv Tizimi

Vue.js 3, Node.js, Express.js va PostgreSQL asosida ishlab chiqilgan to'liq funksional aqlli uy boshqaruv va monitoring tizimi. WebSocket orqali real vaqt rejimida sensor ma'lumotlari yangilanadi.

**Kurs ishi mavzusi:** "VUE.JS ASOSIDA "SMART HOME" QURILMALARINI REAL VAQT REJIMIDA BOSHQARISH VA MONITORING QILISH TIZIMINI ISHLAB CHIQISH"

## Texnologiyalar

**Frontend:** Vue.js 3, Vite, Vuetify 3, Pinia, Vue Router, Socket.io-client, Chart.js, Axios
**Backend:** Node.js, Express.js, Socket.io, Prisma ORM, JWT, bcryptjs, node-cron
**Database:** PostgreSQL 16 (production) / SQLite (development)
**Deployment:** Railway (backend), Vercel (frontend)

## Imkoniyatlar

- Real vaqt sensor monitoringi (harorat, namlik, yorug'lik, harakat)
- Qurilmalarni masofadan boshqarish (yoritish, konditsioner, rele)
- Interaktiv grafiklar va tarixiy tahlil
- Avtomatlashtirish stsenariylari
- In-app bildirishnomalar
- JWT autentifikatsiya
- Adaptiv interfeys (dark/light tema)

## Lokal ishga tushirish

### Talablar
- Node.js 20+
- PostgreSQL 16+ (yoki Docker)

### O'rnatish

```bash
# 1. Backend
cd backend
cp .env.example .env
# .env faylida DATABASE_URL va JWT_SECRET ni sozlang
npm install
npx prisma migrate dev --name init
npm run seed
npm run dev

# 2. Frontend (alohida terminalda)
cd frontend
cp .env.example .env
# .env faylida API URL ni sozlang
npm install
npm run dev
```

Brauzerda http://localhost:5173 ni oching.

**Demo login:** `demo@smarthome.uz` / `demo123`

## Deployment

### Railway (Backend)

1. https://railway.app saytida yangi loyiha yarating
2. GitHub repository'ni ulang va **root directory** ni `backend` qiling
3. Yangi **PostgreSQL** xizmatini qo'shing — Railway avtomatik `DATABASE_URL` ni o'rnatadi
4. Environment Variables sozlamasida quyidagilarni qo'shing:
   ```
   NODE_ENV=production
   JWT_SECRET=<32+ belgili tasodifiy string>
   JWT_EXPIRES_IN=7d
   CORS_ORIGIN=https://your-app.vercel.app
   SENSOR_INTERVAL=3000
   SIMULATOR_ENABLED=true
   ```
5. Deploy avtomatik boshlanadi. Health check: `https://your-backend.railway.app/api/health`
6. Birinchi deploy'dan keyin Railway shell'da `node prisma/seed.js` ni ishga tushiring (demo ma'lumotlar uchun)

### Vercel (Frontend)

1. https://vercel.com saytida yangi loyiha yarating
2. GitHub repository'ni import qiling va **Root Directory** ni `frontend` qiling
3. Framework Preset: **Vite** (avtomatik aniqlanadi)
4. Environment Variables sozlamasida:
   ```
   VITE_API_URL=https://your-backend.railway.app/api
   VITE_SOCKET_URL=https://your-backend.railway.app
   ```
5. Deploy tugmasini bosing

### Deploy ketma-ketligi

1. Avval Railway'da backend deploy qiling
2. Railway'dan public URL'ni oling (`https://xxx.railway.app`)
3. Vercel'da frontend env variables'ga Railway URL'ni kiriting
4. Frontend deploy qiling
5. Railway'da `CORS_ORIGIN` ni Vercel URL'iga yangilang

## Loyiha tuzilmasi

```
smart-home/
├── backend/              # Node.js + Express API
│   ├── prisma/
│   │   ├── schema.prisma
│   │   └── seed.js
│   ├── src/
│   │   ├── config/
│   │   ├── controllers/
│   │   ├── middleware/
│   │   ├── routes/
│   │   ├── services/
│   │   └── socket/
│   ├── railway.json     # Railway config
│   └── package.json
├── frontend/            # Vue.js 3 + Vite
│   ├── src/
│   │   ├── pages/
│   │   ├── components/
│   │   ├── stores/
│   │   ├── services/
│   │   └── composables/
│   ├── vercel.json     # Vercel config
│   └── package.json
└── documents/          # Kurs ishi hujjatlari
```

## Litsenziya

MIT
