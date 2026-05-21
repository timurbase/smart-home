# ThermoHome - Issiqlik Tarqalishiga Asoslangan Smart Home

Vue.js 3, Node.js, Express.js, SQLite, Prisma va Socket.io asosida ishlab chiqilgan aqlli uy harorat monitoringi va boshqaruv tizimi. Loyiha real vaqt sensor ma'lumotlarini qabul qiladi, xonalar orasidagi issiqlik tarqalishini matematik model orqali hisoblaydi va konditsioner yoki ventilyatorlarni avtomatik boshqaradi.

**Kurs ishi mavzusi:** "Issiqlik tarqalish tenglamasi asosida aqlli uy harorat monitoringi va boshqaruv tizimi"

## Muhim Chegara

Bu loyihada AI ishlatilmaydi. Machine learning, neural network yoki prediction modullari qo'shilmagan. Qarorlar faqat sensor ma'lumotlari, issiqlik tarqalish tenglamasining diskret modeli va avtomatlashtirish qoidalari asosida qabul qilinadi.

## Matematik Model

Har bir xona uchun keyingi holat quyidagi diskret modelga asoslanadi:

```text
T_i(t + dt) = T_i(t) + alpha_i * dt * sum(k_ij * (T_j(t) - T_i(t))) + Q_i - C_i
```

Bu yerda `T_i` xona harorati, `T_j` qo'shni xona harorati, `k_ij` xonalar orasidagi issiqlik o'tish koeffitsienti, `alpha_i` xonaning issiqlik sezuvchanligi, `Q_i` isitish ta'siri, `C_i` sovutish ta'siri.

## Asosiy Imkoniyatlar

- Xonalar bo'yicha harorat tarqalishini hisoblash
- Har bir xonaga status berish: sovuq, normal, issiq, juda issiq
- Dashboard'da umumiy issiqlik holatini ko'rsatish
- Analytics sahifasida issiqlik modeli va sensor grafiklari
- Rangli xona kartalari orqali heat map ko'rinishi
- Issiqlik statusiga mos avtomatlashtirish qoidalari
- Harorat me'yordan oshsa konditsioner yoki ventilyatorni avtomatik yoqish
- Socket.io orqali `heat:updated` va `heat:room-status` real-time eventlari
- JWT login tizimi va bildirishnomalar

## Texnologiyalar

**Frontend:** Vue.js 3, Vite, Vuetify 3, Pinia, Vue Router, Socket.io-client, Chart.js, Axios  
**Backend:** Node.js, Express.js, Socket.io, Prisma ORM, JWT, bcryptjs  
**Database:** SQLite  
**Matematik qatlam:** `backend/src/services/heatSimulation.js`

## Lokal Ishga Tushirish

### Backend

```bash
cd backend
npm install
cp .env.example .env
npx prisma generate
npx prisma db push
npm run seed
npm run dev
```

Agar `prisma db push` lokal muhitda schema engine xatosi bersa, `backend/prisma/dev.db` fayli allaqachon loyiha schema'siga mos yaratilgan bo'lishi mumkin. Bunday holatda `npm run seed` va `npm run dev` ishlatiladi.

### Frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Brauzerda `http://localhost:5173` ni oching.

**Demo login:** `demo@smarthome.uz` / `demo123`

## Yangi Backend Qatlamlari

```text
backend/src/services/heatSimulation.js     # Issiqlik tarqalishini hisoblash
backend/src/controllers/heatController.js  # Heat API controller
backend/src/routes/heat.js                 # /api/heat endpointlari
backend/src/utils/heatStatus.js            # Status va yordamchi funksiyalar
```

Heat API:

```text
GET  /api/heat/summary
GET  /api/heat/rooms
GET  /api/heat/rooms/:roomId
GET  /api/heat/history?period=24h
POST /api/heat/recalculate
```

## Database Yangiliklari

`Room` modeli issiqlik parametrlari bilan kengaytirildi:

```text
area, volume, thermalCoeff, comfortMin, comfortMax, criticalMax
```

Yangi modellar:

```text
RoomAdjacency  # xonalar orasidagi issiqlik o'tish koeffitsientlari
HeatSnapshot   # vaqt bo'yicha hisoblangan issiqlik holatlari
```

`Automation` modeli `HEAT_STATUS` triggerlari uchun `triggerRoomId` va `heatStatus` maydonlari bilan kengaytirildi.

## Frontend Yangiliklari

- Dashboard: umumiy issiqlik statusi, o'rtacha model harorati, eng issiq xona
- Rooms: rangli xona kartalari va heat map ko'rinishi
- Room detail: xona statusi, me'yor oralig'i, qo'shni xona va sovutish ta'siri
- Analytics: issiqlik modeli grafigi va sensor grafigi rejimlari
- Automations: `Issiqlik statusi` trigger turi

## Startup Taqdimoti

**ThermoHome** uy, ofis, yotoqxona va kichik mehmonxonalar uchun matematik modelga asoslangan mikroiqlim boshqaruv platformasi sifatida taqdim qilinadi. Mahsulotning qiymati: qulay harorat, real-time nazorat, energiya tejamkor boshqaruv va tushunarli qoidalarga asoslangan avtomatlashtirish.

## Innovatsion Jihat

Oddiy smart home tizimi sensor qiymatini ko'rsatadi. Bu loyiha esa xonalar orasidagi issiqlik almashinuvini hisoblaydi, umumiy issiqlik holatini baholaydi va sovutish qurilmalarini model asosida boshqaradi. Natijada tizim ilmiy asoslangan, tushunarli va AI'siz ishlaydigan amaliy yechimga aylanadi.
