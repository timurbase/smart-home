# TEXNIK TOPSHIRIQ

## YANGILANGAN MAVZU

**Issiqlik tarqalish tenglamasi asosida aqlli uy harorat monitoringi va boshqaruv tizimi**

Ushbu texnik topshiriq 2026 upgrade natijasida yangilandi. Tizim Vue.js 3 frontend, Node.js + Express.js backend, SQLite database, Prisma ORM va Socket.io asosida ishlaydi. Loyiha xonalar bo'yicha real-time harorat monitoringi, issiqlik tarqalishining diskret matematik modeli, heat map ko'rinishi va avtomatik sovutish boshqaruvini ta'minlaydi.

### Matematik model

```text
T_i(t + dt) = T_i(t) + alpha_i * dt * sum(k_ij * (T_j(t) - T_i(t))) + Q_i - C_i
```

Bu yerda `T_i` - joriy xona harorati, `T_j` - qo'shni xona harorati, `k_ij` - issiqlik o'tish koeffitsienti, `alpha_i` - xonaning issiqlik sezuvchanligi, `Q_i` - isitish ta'siri, `C_i` - sovutish ta'siri.

### Yangi funksional talablar

- Xonalar bo'yicha harorat tarqalishini hisoblash
- Har bir xonaga `sovuq`, `normal`, `issiq`, `juda issiq` statusini berish
- Dashboard'da umumiy issiqlik statusi va eng issiq xonani ko'rsatish
- Analytics sahifasida heat snapshot grafigini ko'rsatish
- Rooms sahifasida rangli heat map kartalari
- `HEAT_STATUS` asosida avtomatlashtirish qoidalari
- Harorat me'yordan oshsa konditsioner yoki ventilyatorni avtomatik yoqish
- AI, ML, neural network va prediction ishlatmaslik

### Yangi backend modullari

- `backend/src/services/heatSimulation.js`
- `backend/src/controllers/heatController.js`
- `backend/src/routes/heat.js`
- `backend/src/utils/heatStatus.js`

---

## VUE.JS ASOSIDA "SMART HOME" QURILMALARINI REAL VAQT REJIMIDA BOSHQARISH VA MONITORING QILISH TIZIMI

**Talaba:** Sahobiddinov Adhamjon Vohidjon o'g'li
**Guruh:** 23.12
**Rahbar:** I.Tojmamatov
**Fan:** Web texnologiyalar

---

## 1. LOYIHA MAQSADI

Vue.js frontend freymvorki va Node.js backend platformasi asosida aqlli uy qurilmalarini real vaqt rejimida boshqarish va monitoring qilish uchun mo'ljallangan to'liq funksional veb-ilovani ishlab chiqish.

### 1.1 Asosiy vazifalar

- Sensorlardan (harorat, namlik, yorug'lik, harakat) real vaqt ma'lumotlarini qabul qilish va vizuallashtirish
- Qurilmalarni (yoritish, konditsioner, isitish, xavfsizlik) masofadan boshqarish
- WebSocket orqali ikki tomonlama real vaqt aloqa
- Tarixiy ma'lumotlarni saqlash va grafik ko'rinishda tahlil qilish
- Foydalanuvchi autentifikatsiyasi va avtorizatsiyasi (JWT)
- Avtomatlashtirish stsenariylarini sozlash
- Adaptiv (responsive) interfeys - mobil va desktop

---

## 2. TIZIM ARXITEKTURASI

```
┌─────────────────────────────────────────────────────────┐
│                    FRONTEND (Vue.js 3)                   │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────────┐  │
│  │Dashboard │ │ Devices  │ │Analytics │ │  Settings │  │
│  │  Page    │ │  Page    │ │  Page    │ │   Page    │  │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └─────┬─────┘  │
│       │             │            │              │        │
│  ┌────┴─────────────┴────────────┴──────────────┴────┐  │
│  │              Pinia State Management               │  │
│  └────────────────────┬──────────────────────────────┘  │
│                       │                                  │
│  ┌────────────────────┴──────────────────────────────┐  │
│  │         Socket.io Client + Axios (HTTP)           │  │
│  └────────────────────┬──────────────────────────────┘  │
└───────────────────────┼─────────────────────────────────┘
                        │ WSS / HTTPS
┌───────────────────────┼─────────────────────────────────┐
│                  BACKEND (Node.js)                       │
│  ┌────────────────────┴──────────────────────────────┐  │
│  │          Express.js + Socket.io Server            │  │
│  └────┬──────────┬──────────┬───────────┬────────────┘  │
│       │          │          │           │                │
│  ┌────┴───┐ ┌───┴────┐ ┌──┴─────┐ ┌───┴──────────┐    │
│  │  Auth  │ │ Device │ │ Sensor │ │  Automation  │    │
│  │ Module │ │ Control│ │  Data  │ │   Engine     │    │
│  └────┬───┘ └───┬────┘ └──┬─────┘ └───┬──────────┘    │
│       │         │         │            │                │
│  ┌────┴─────────┴─────────┴────────────┴─────────────┐  │
│  │            PostgreSQL (Prisma ORM)                 │  │
│  └───────────────────────────────────────────────────┘  │
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │        Sensor Simulator (Development Mode)        │  │
│  │   DHT22 | BH1750 | HC-SR501 | Relay Modules      │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

### 2.1 Uch qatlamli arxitektura

| Qatlam | Texnologiya | Vazifasi |
|--------|-------------|----------|
| **Presentation** | Vue.js 3 + Vuetify 3 | Foydalanuvchi interfeysi, vizualizatsiya |
| **Business Logic** | Node.js + Express.js | API, WebSocket, avtomatlashtirish |
| **Data** | PostgreSQL 16 | Ma'lumotlarni saqlash, relyatsion tuzilma, vaqt seriyali so'rovlar |

---

## 3. TEXNOLOGIYALAR STEKI

### 3.1 Frontend

| Texnologiya | Versiya | Maqsad |
|-------------|---------|--------|
| Vue.js | 3.4+ | Asosiy UI freymvork (Composition API) |
| Vite | 5+ | Build tool va dev server |
| Vuetify | 3.5+ | Material Design UI komponentlar |
| Pinia | 2.1+ | State management |
| Vue Router | 4.3+ | Sahifalar navigatsiyasi |
| Socket.io-client | 4.7+ | Real vaqt WebSocket aloqa |
| Chart.js | 4.4+ | Sensor ma'lumotlari grafiklari |
| Axios | 1.6+ | HTTP so'rovlar |
| vue-chartjs | 5.3+ | Chart.js Vue wrapper |

### 3.2 Backend

| Texnologiya | Versiya | Maqsad |
|-------------|---------|--------|
| Node.js | 20 LTS | Runtime platform |
| Express.js | 4.18+ | HTTP server va REST API |
| Socket.io | 4.7+ | WebSocket server |
| Prisma | 5.0+ | PostgreSQL ORM |
| jsonwebtoken | 9.0+ | JWT autentifikatsiya |
| bcryptjs | 2.4+ | Parol heshlash |
| cors | 2.8+ | Cross-Origin Resource Sharing |
| dotenv | 16+ | Environment variables |
| express-validator | 7.0+ | Input validation |
| express-rate-limit | 7.0+ | Rate limiting |
| helmet | 7.0+ | HTTP security headers |
| morgan | 1.10+ | Request logging |
| nodemon | 3.0+ | Development auto-restart |

### 3.3 Database

| Texnologiya | Versiya | Maqsad |
|-------------|---------|--------|
| PostgreSQL | 16 | Asosiy relyatsion ma'lumotlar bazasi |
| Prisma | 5.0+ | Type-safe ORM va migration tool |

---

## 4. FUNKSIONAL TALABLAR

### 4.1 Autentifikatsiya va avtorizatsiya

| # | Funksiya | Tavsif |
|---|----------|--------|
| F-01 | Ro'yxatdan o'tish | Email, ism, parol bilan yangi hisob yaratish |
| F-02 | Kirish (Login) | Email va parol bilan tizimga kirish, JWT token olish |
| F-03 | Chiqish (Logout) | Token bekor qilish va sessiya tugatish |
| F-04 | Profil boshqaruvi | Foydalanuvchi ma'lumotlarini ko'rish va tahrirlash |
| F-05 | Parol o'zgartirish | Joriy parol tasdiqlash va yangi parol o'rnatish |
| F-06 | Rollar tizimi | Admin va oddiy foydalanuvchi rollari |

### 4.2 Dashboard (Bosh sahifa)

| # | Funksiya | Tavsif |
|---|----------|--------|
| F-07 | Umumiy holat ko'rinishi | Barcha xonalar va qurilmalarning joriy holati |
| F-08 | Tezkor boshqaruv | Dashboard dan qurilmalarni yoqish/o'chirish |
| F-09 | Real vaqt yangilanish | WebSocket orqali sensor qiymatlari live yangilanishi |
| F-10 | Ogohlantirish paneli | Kritik holatlar va ogohlantirishlar ro'yxati |
| F-11 | Ob-havo ma'lumoti | Tashqi harorat va ob-havo holati (API integratsiya) |

### 4.3 Xonalar boshqaruvi

| # | Funksiya | Tavsif |
|---|----------|--------|
| F-12 | Xonalar ro'yxati | Barcha xonalar va ularning qurilmalari ro'yxati |
| F-13 | Xona qo'shish/tahrirlash | Yangi xona yaratish, nomi va ikonkasini belgilash |
| F-14 | Xona ko'rinishi | Alohida xonadagi barcha sensorlar va qurilmalar |
| F-15 | Xona o'chirish | Xona va unga biriktirilgan qurilmalarni o'chirish |

### 4.4 Qurilmalar boshqaruvi

| # | Funksiya | Tavsif |
|---|----------|--------|
| F-16 | Qurilmalar ro'yxati | Barcha qurilmalar filtrlash va qidirish bilan |
| F-17 | Qurilma qo'shish | Yangi sensor yoki aktuator qo'shish |
| F-18 | Qurilma holati | Online/offline, joriy qiymat, oxirgi yangilanish |
| F-19 | Yoritish boshqaruvi | Yoqish/o'chirish, yorqinlik darajasi (0-100%) |
| F-20 | Harorat boshqaruvi | Termostat maqsad haroratini o'rnatish |
| F-21 | Xavfsizlik tizimi | Alarm yoqish/o'chirish, kamera holati |
| F-22 | Rele boshqaruvi | Elektr qurilmalarni rele orqali yoqish/o'chirish |

### 4.5 Monitoring va Tahlil

| # | Funksiya | Tavsif |
|---|----------|--------|
| F-23 | Real vaqt grafiklar | Harorat, namlik, yorug'lik - live chiziqli grafik |
| F-24 | Tarixiy ma'lumotlar | Kunlik, haftalik, oylik ma'lumotlar tahlili |
| F-25 | Statistika | O'rtacha, min, max qiymatlar, trendlar |
| F-26 | Eksport | Ma'lumotlarni CSV/JSON formatda yuklab olish |
| F-27 | Energiya sarfi | Qurilmalar bo'yicha energiya sarfi tahlili |

### 4.6 Avtomatlashtirish

| # | Funksiya | Tavsif |
|---|----------|--------|
| F-28 | Stsenariy yaratish | "Agar harorat > 30°C bo'lsa, konditsionerni yoq" |
| F-29 | Jadval (Schedule) | Vaqt bo'yicha qurilmalarni avtomatik boshqarish |
| F-30 | Stsenariy tahrirlash | Mavjud stsenariylarni o'zgartirish |
| F-31 | Stsenariy holati | Aktiv/noaktiv, oxirgi ishga tushish vaqti |

### 4.7 Bildirishnomalar

| # | Funksiya | Tavsif |
|---|----------|--------|
| F-32 | In-app bildirishnomalar | Real vaqt ogohlantirishlar ilovada |
| F-33 | Bildirishnoma tarixi | Barcha bildirishnomalar ro'yxati |
| F-34 | Sozlash | Qaysi hodisalar uchun bildirishnoma olish |

---

## 5. MA'LUMOTLAR BAZASI SXEMASI (PostgreSQL + Prisma)

### 5.1 ER Diagramma

```
┌──────────┐     ┌──────────┐     ┌──────────────┐
│  Users   │────<│  Rooms   │────<│   Devices    │
└──────────┘     └──────────┘     └──────┬───────┘
     │                                    │
     │           ┌──────────────┐         │
     └──────────<│ Automations  │─────────┘
     │           └──────────────┘         │
     │                                    │
     │           ┌──────────────┐         │
     └──────────<│Notifications │─────────┘
                 └──────────────┘         │
                                          │
                 ┌──────────────┐         │
                 │ SensorData   │─────────┘
                 └──────────────┘
```

### 5.2 Prisma Schema

```prisma
generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

enum Role {
  ADMIN
  USER
}

enum DeviceType {
  SENSOR
  ACTUATOR
}

enum DeviceCategory {
  TEMPERATURE
  HUMIDITY
  LIGHT
  MOTION
  RELAY
  THERMOSTAT
}

enum DeviceStatus {
  ONLINE
  OFFLINE
}

enum NotificationType {
  WARNING
  INFO
  ERROR
  SUCCESS
}

enum TriggerType {
  SENSOR
  SCHEDULE
  MANUAL
}

enum ConditionOperator {
  GT
  LT
  EQ
  GTE
  LTE
}

model User {
  id            Int            @id @default(autoincrement())
  name          String
  email         String         @unique
  password      String         // bcrypt hashed
  role          Role           @default(USER)
  avatar        String?
  language      String         @default("uz")   // "uz" | "en" | "ru"
  theme         String         @default("dark")  // "light" | "dark"
  notificationsEnabled Boolean @default(true)
  createdAt     DateTime       @default(now())
  updatedAt     DateTime       @updatedAt

  rooms         Room[]
  devices       Device[]
  automations   Automation[]
  notifications Notification[]

  @@map("users")
}

model Room {
  id          Int      @id @default(autoincrement())
  name        String   // "Yotoqxona", "Oshxona"
  icon        String   @default("mdi-home") // Material Design Icon
  floor       Int      @default(1)
  description String?
  userId      Int
  createdAt   DateTime @default(now())
  updatedAt   DateTime @updatedAt

  user    User     @relation(fields: [userId], references: [id], onDelete: Cascade)
  devices Device[]

  @@index([userId])
  @@map("rooms")
}

model Device {
  id        Int            @id @default(autoincrement())
  name      String         // "Harorat sensori"
  type      DeviceType     // SENSOR | ACTUATOR
  category  DeviceCategory // TEMPERATURE | HUMIDITY | ...
  status    DeviceStatus   @default(ONLINE)
  value     Float?         // joriy qiymat
  valueBool Boolean?       // boolean qurilmalar uchun (relay, motion)
  unit      String?        // "°C" | "%" | "lux"
  minValue  Float?         // minimal qiymat
  maxValue  Float?         // maksimal qiymat
  threshold Float?         // ogohlantirish chegarasi
  pin       Int?           // GPIO pin raqami (simulyatsiya)
  roomId    Int
  userId    Int
  lastSeen  DateTime       @default(now())
  createdAt DateTime       @default(now())
  updatedAt DateTime       @updatedAt

  room          Room           @relation(fields: [roomId], references: [id], onDelete: Cascade)
  user          User           @relation(fields: [userId], references: [id], onDelete: Cascade)
  sensorData    SensorData[]
  notifications Notification[]
  triggerAutomations Automation[] @relation("TriggerDevice")
  actionAutomations  Automation[] @relation("ActionDevice")

  @@index([roomId])
  @@index([userId])
  @@index([category])
  @@index([status])
  @@map("devices")
}

model SensorData {
  id        Int      @id @default(autoincrement())
  deviceId  Int
  value     Float
  timestamp DateTime @default(now())

  device Device @relation(fields: [deviceId], references: [id], onDelete: Cascade)

  @@index([deviceId, timestamp(sort: Desc)])
  @@index([timestamp(sort: Desc)])
  @@map("sensor_data")
}

model Automation {
  id              Int               @id @default(autoincrement())
  name            String            // "Issiq bo'lganda konditsioner"
  userId          Int
  triggerType     TriggerType       // SENSOR | SCHEDULE | MANUAL
  triggerDeviceId Int?              // trigger qurilma
  condition       ConditionOperator? // GT | LT | EQ | GTE | LTE
  triggerValue    Float?            // chegara qiymati
  schedule        String?           // cron format
  actionDeviceId  Int               // boshqariladigan qurilma
  actionCommand   String            // "on" | "off" | "set"
  actionValue     Float?            // qiymat
  isActive        Boolean           @default(true)
  lastTriggered   DateTime?
  createdAt       DateTime          @default(now())
  updatedAt       DateTime          @updatedAt

  user          User    @relation(fields: [userId], references: [id], onDelete: Cascade)
  triggerDevice Device? @relation("TriggerDevice", fields: [triggerDeviceId], references: [id], onDelete: SetNull)
  actionDevice  Device  @relation("ActionDevice", fields: [actionDeviceId], references: [id], onDelete: Cascade)

  @@index([userId, isActive])
  @@map("automations")
}

model Notification {
  id        Int              @id @default(autoincrement())
  userId    Int
  title     String           // "Harorat yuqori!"
  message   String           // "Yotoqxonada harorat 35°C ga yetdi"
  type      NotificationType // WARNING | INFO | ERROR | SUCCESS
  deviceId  Int?
  isRead    Boolean          @default(false)
  createdAt DateTime         @default(now())

  user   User    @relation(fields: [userId], references: [id], onDelete: Cascade)
  device Device? @relation(fields: [deviceId], references: [id], onDelete: SetNull)

  @@index([userId, isRead, createdAt(sort: Desc)])
  @@map("notifications")
}
```

### 5.3 Asosiy indekslar

| Jadval | Indeks | Maqsad |
|--------|--------|--------|
| users | `email` (unique) | Login tezkor qidirish |
| devices | `roomId`, `userId`, `category`, `status` | Filtrlash |
| sensor_data | `(deviceId, timestamp DESC)` | Vaqt bo'yicha so'rovlar |
| sensor_data | `timestamp DESC` | Umumiy vaqt so'rovlari |
| notifications | `(userId, isRead, createdAt DESC)` | O'qilmagan bildirishnomalar |
| automations | `(userId, isActive)` | Aktiv stsenariylar |

---

## 6. API ENDPOINTLARI

### 6.1 Auth API

| Method | Endpoint | Tavsif |
|--------|----------|--------|
| POST | `/api/auth/register` | Ro'yxatdan o'tish |
| POST | `/api/auth/login` | Tizimga kirish |
| POST | `/api/auth/logout` | Tizimdan chiqish |
| GET | `/api/auth/me` | Joriy foydalanuvchi ma'lumotlari |
| PUT | `/api/auth/profile` | Profilni yangilash |
| PUT | `/api/auth/password` | Parolni o'zgartirish |

### 6.2 Rooms API

| Method | Endpoint | Tavsif |
|--------|----------|--------|
| GET | `/api/rooms` | Barcha xonalar ro'yxati |
| GET | `/api/rooms/:id` | Bitta xona (qurilmalari bilan) |
| POST | `/api/rooms` | Yangi xona yaratish |
| PUT | `/api/rooms/:id` | Xonani tahrirlash |
| DELETE | `/api/rooms/:id` | Xonani o'chirish |

### 6.3 Devices API

| Method | Endpoint | Tavsif |
|--------|----------|--------|
| GET | `/api/devices` | Barcha qurilmalar (filter, pagination) |
| GET | `/api/devices/:id` | Bitta qurilma batafsil |
| POST | `/api/devices` | Yangi qurilma qo'shish |
| PUT | `/api/devices/:id` | Qurilmani tahrirlash |
| DELETE | `/api/devices/:id` | Qurilmani o'chirish |
| POST | `/api/devices/:id/control` | Qurilmani boshqarish (on/off/set) |

### 6.4 Sensor Data API

| Method | Endpoint | Tavsif |
|--------|----------|--------|
| GET | `/api/sensors/:deviceId/data` | Sensor ma'lumotlari (vaqt filtri) |
| GET | `/api/sensors/:deviceId/latest` | Oxirgi o'lchov |
| GET | `/api/sensors/stats` | Umumiy statistika |
| GET | `/api/sensors/:deviceId/export` | CSV/JSON export |

### 6.5 Automations API

| Method | Endpoint | Tavsif |
|--------|----------|--------|
| GET | `/api/automations` | Barcha stsenariylar |
| POST | `/api/automations` | Yangi stsenariy |
| PUT | `/api/automations/:id` | Stsenariyni tahrirlash |
| DELETE | `/api/automations/:id` | Stsenariyni o'chirish |
| POST | `/api/automations/:id/toggle` | Aktiv/noaktiv qilish |

### 6.6 Notifications API

| Method | Endpoint | Tavsif |
|--------|----------|--------|
| GET | `/api/notifications` | Bildirishnomalar ro'yxati |
| PUT | `/api/notifications/:id/read` | O'qilgan deb belgilash |
| PUT | `/api/notifications/read-all` | Hammasini o'qilgan qilish |
| DELETE | `/api/notifications/:id` | O'chirish |

### 6.7 Dashboard API

| Method | Endpoint | Tavsif |
|--------|----------|--------|
| GET | `/api/dashboard/summary` | Umumiy statistika |
| GET | `/api/dashboard/weather` | Tashqi ob-havo |

---

## 7. WEBSOCKET HODISALARI

### 7.1 Server → Client

| Hodisa | Ma'lumot | Tavsif |
|--------|----------|--------|
| `sensor:data` | `{ deviceId, value, timestamp }` | Sensor yangi o'lchovi |
| `device:status` | `{ deviceId, status, value }` | Qurilma holati o'zgarishi |
| `notification:new` | `{ title, message, type }` | Yangi bildirishnoma |
| `automation:triggered` | `{ automationId, action }` | Stsenariy ishga tushdi |

### 7.2 Client → Server

| Hodisa | Ma'lumot | Tavsif |
|--------|----------|--------|
| `device:control` | `{ deviceId, command, value }` | Qurilmani boshqarish |
| `room:subscribe` | `{ roomId }` | Xona kanaliga ulanish |
| `room:unsubscribe` | `{ roomId }` | Xona kanalidan chiqish |

---

## 8. SENSOR SIMULYATORI

Haqiqiy Raspberry Pi mavjud bo'lmaganligi sababli, development muhitida sensorlarni simulyatsiya qiluvchi modul ishlab chiqiladi:

### 8.1 Simulyatsiya parametrlari

| Sensor | Diapazon | Yangilanish | O'zgarish tezligi |
|--------|----------|-------------|-------------------|
| Harorat (DHT22) | 15°C - 40°C | 3 soniyada 1 | ±0.5°C |
| Namlik (DHT22) | 20% - 90% | 3 soniyada 1 | ±2% |
| Yorug'lik (BH1750) | 0 - 65535 lux | 2 soniyada 1 | ±50 lux |
| Harakat (HC-SR501) | true/false | 5 soniyada 1 | random |

### 8.2 Simulyatsiya xususiyatlari

- Kun vaqtiga qarab harorat va yorug'lik o'zgaradi (realistik)
- Random anomaliyalar (tutun, yuqori harorat) generatsiya qilinadi
- Qurilma boshqarish buyruqlari simulyatsiyaga ta'sir qiladi
- Tarmoq kechikishi simulyatsiyasi (2-10ms)

---

## 9. XAVFSIZLIK TALABLARI

| # | Talab | Amalga oshirish |
|---|-------|-----------------|
| S-01 | Parollarni xavfsiz saqlash | bcrypt (salt rounds: 12) |
| S-02 | API autentifikatsiya | JWT (access + refresh tokens) |
| S-03 | Input validation | express-validator, Mongoose schema validation |
| S-04 | XSS himoya | Helmet headers, sanitize input |
| S-05 | CSRF himoya | SameSite cookies, token-based |
| S-06 | Rate limiting | express-rate-limit (100 req/15min) |
| S-07 | CORS sozlash | Faqat ruxsat berilgan originlar |
| S-08 | HTTP security headers | Helmet middleware |
| S-09 | WebSocket autentifikatsiya | JWT token handshake da |
| S-10 | Ma'lumotlarni shifrlash | HTTPS (development uchun HTTP) |

---

## 10. UI/UX TALABLARI

### 10.1 Sahifalar

| Sahifa | URL | Tavsif |
|--------|-----|--------|
| Login | `/login` | Kirish formasi |
| Register | `/register` | Ro'yxatdan o'tish |
| Dashboard | `/` | Bosh sahifa - umumiy ko'rinish |
| Rooms | `/rooms` | Xonalar ro'yxati |
| Room Detail | `/rooms/:id` | Bitta xona batafsil |
| Devices | `/devices` | Qurilmalar ro'yxati |
| Analytics | `/analytics` | Grafiklar va tahlil |
| Automations | `/automations` | Stsenariylar boshqaruvi |
| Notifications | `/notifications` | Bildirishnomalar |
| Settings | `/settings` | Tizim sozlamalari |
| Profile | `/profile` | Foydalanuvchi profili |

### 10.2 Responsive breakpointlar

| Qurilma | Kenglik | Layout |
|---------|---------|--------|
| Mobile | < 600px | 1 ustun, hamburger menu |
| Tablet | 600-1024px | 2 ustun, sidebar collapse |
| Desktop | > 1024px | 3+ ustun, to'liq sidebar |

### 10.3 Dizayn yo'nalishi

- **Stil:** Modern dark/light theme (foydalanuvchi tanlovi)
- **Ranglar:** Asosiy - ko'k (#1976D2), accent - yashil (#4CAF50), xavf - qizil (#F44336)
- **Animatsiya:** Smooth transitions, real-time data pulse effects
- **Ikonkalar:** Material Design Icons (mdi)

---

## 11. NOFUNKSIONAL TALABLAR

| # | Talab | Meyori |
|---|-------|--------|
| NF-01 | Sahifa yuklash tezligi | < 2 soniya (LCP) |
| NF-02 | WebSocket kechikish | < 50ms |
| NF-03 | API javob vaqti | < 200ms (o'rtacha) |
| NF-04 | Bir vaqtda foydalanuvchilar | Kamida 50 |
| NF-05 | Ma'lumotlar saqlash | Kamida 1 yillik tarix |
| NF-06 | Brauzer qo'llab-quvvatlash | Chrome, Firefox, Safari, Edge |
| NF-07 | Test coverage | >= 80% |
| NF-08 | Tizim uptime | 99.5% |

---

## 12. LOYIHA FAYLLARI STRUKTURASI

```
smart-home/
├── backend/
│   ├── src/
│   │   ├── config/
│   │   │   ├── database.js          # Prisma client instance
│   │   │   ├── socket.js            # Socket.io konfiguratsiya
│   │   │   └── env.js               # Environment variables
│   ├── prisma/
│   │   ├── schema.prisma            # Database schema
│   │   ├── migrations/              # Auto-generated migrations
│   │   └── seed.js                  # Database seed
│   │   ├── routes/
│   │   │   ├── auth.js
│   │   │   ├── rooms.js
│   │   │   ├── devices.js
│   │   │   ├── sensors.js
│   │   │   ├── automations.js
│   │   │   ├── notifications.js
│   │   │   └── dashboard.js
│   │   ├── controllers/
│   │   │   ├── authController.js
│   │   │   ├── roomController.js
│   │   │   ├── deviceController.js
│   │   │   ├── sensorController.js
│   │   │   ├── automationController.js
│   │   │   ├── notificationController.js
│   │   │   └── dashboardController.js
│   │   ├── middleware/
│   │   │   ├── auth.js               # JWT middleware
│   │   │   ├── validate.js           # Input validation
│   │   │   ├── errorHandler.js       # Global error handler
│   │   │   └── rateLimiter.js        # Rate limiting
│   │   ├── services/
│   │   │   ├── sensorSimulator.js    # Sensor simulyatsiya
│   │   │   ├── automationEngine.js   # Avtomatlashtirish dvigatel
│   │   │   ├── notificationService.js
│   │   │   └── weatherService.js     # Ob-havo API
│   │   ├── socket/
│   │   │   ├── index.js              # Socket.io handlers
│   │   │   ├── deviceHandlers.js
│   │   │   └── roomHandlers.js
│   │   ├── utils/
│   │   │   ├── logger.js
│   │   │   ├── helpers.js
│   │   │   └── constants.js
│   │   ├── seed/
│   │   │   └── seedData.js           # Boshlang'ich ma'lumotlar
│   │   └── app.js                    # Express app
│   ├── tests/
│   │   ├── unit/
│   │   └── integration/
│   ├── .env.example
│   ├── .eslintrc.json
│   ├── package.json
│   └── server.js                     # Entry point
│
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   │   ├── images/
│   │   │   └── styles/
│   │   │       └── main.css
│   │   ├── components/
│   │   │   ├── common/
│   │   │   │   ├── AppHeader.vue
│   │   │   │   ├── AppSidebar.vue
│   │   │   │   ├── AppFooter.vue
│   │   │   │   ├── LoadingSpinner.vue
│   │   │   │   └── ConfirmDialog.vue
│   │   │   ├── dashboard/
│   │   │   │   ├── StatsCard.vue
│   │   │   │   ├── RoomOverview.vue
│   │   │   │   ├── QuickControl.vue
│   │   │   │   ├── AlertPanel.vue
│   │   │   │   └── WeatherWidget.vue
│   │   │   ├── devices/
│   │   │   │   ├── DeviceCard.vue
│   │   │   │   ├── DeviceList.vue
│   │   │   │   ├── DeviceControl.vue
│   │   │   │   ├── TemperatureGauge.vue
│   │   │   │   ├── LightSlider.vue
│   │   │   │   ├── MotionIndicator.vue
│   │   │   │   └── RelaySwitch.vue
│   │   │   ├── rooms/
│   │   │   │   ├── RoomCard.vue
│   │   │   │   ├── RoomList.vue
│   │   │   │   └── RoomForm.vue
│   │   │   ├── charts/
│   │   │   │   ├── TemperatureChart.vue
│   │   │   │   ├── HumidityChart.vue
│   │   │   │   ├── LightChart.vue
│   │   │   │   ├── EnergyChart.vue
│   │   │   │   └── RealtimeChart.vue
│   │   │   ├── automations/
│   │   │   │   ├── AutomationCard.vue
│   │   │   │   ├── AutomationList.vue
│   │   │   │   └── AutomationForm.vue
│   │   │   └── notifications/
│   │   │       ├── NotificationList.vue
│   │   │       ├── NotificationItem.vue
│   │   │       └── NotificationBell.vue
│   │   ├── composables/
│   │   │   ├── useAuth.js
│   │   │   ├── useSocket.js
│   │   │   ├── useDevices.js
│   │   │   ├── useRooms.js
│   │   │   ├── useNotifications.js
│   │   │   └── useTheme.js
│   │   ├── layouts/
│   │   │   ├── DefaultLayout.vue
│   │   │   └── AuthLayout.vue
│   │   ├── pages/
│   │   │   ├── DashboardPage.vue
│   │   │   ├── LoginPage.vue
│   │   │   ├── RegisterPage.vue
│   │   │   ├── RoomsPage.vue
│   │   │   ├── RoomDetailPage.vue
│   │   │   ├── DevicesPage.vue
│   │   │   ├── AnalyticsPage.vue
│   │   │   ├── AutomationsPage.vue
│   │   │   ├── NotificationsPage.vue
│   │   │   ├── SettingsPage.vue
│   │   │   └── ProfilePage.vue
│   │   ├── plugins/
│   │   │   ├── vuetify.js
│   │   │   └── socket.js
│   │   ├── router/
│   │   │   └── index.js
│   │   ├── stores/
│   │   │   ├── auth.js
│   │   │   ├── devices.js
│   │   │   ├── rooms.js
│   │   │   ├── sensors.js
│   │   │   ├── automations.js
│   │   │   ├── notifications.js
│   │   │   └── dashboard.js
│   │   ├── services/
│   │   │   ├── api.js                # Axios instance
│   │   │   ├── authService.js
│   │   │   ├── deviceService.js
│   │   │   ├── roomService.js
│   │   │   ├── sensorService.js
│   │   │   ├── automationService.js
│   │   │   └── notificationService.js
│   │   ├── utils/
│   │   │   ├── formatters.js         # Sana, raqam formatlash
│   │   │   ├── validators.js         # Form validation
│   │   │   └── constants.js
│   │   ├── App.vue
│   │   └── main.js
│   ├── public/
│   │   └── favicon.ico
│   ├── index.html
│   ├── vite.config.js
│   ├── .eslintrc.json
│   └── package.json
│
├── documents/
│   └── kurs ishi Adhamjon.docx
├── TEXNIK_TOPSHIRIQ.md
├── LOYIHA_REJASI.md
└── README.md
```
