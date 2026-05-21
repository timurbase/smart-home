# LOYIHA REJASI (Implementation Plan)

## 2026 Upgrade: Issiqlik Tarqalish Tenglamasi Asosidagi ThermoHome

Ushbu loyiha endi "Issiqlik tarqalish tenglamasi asosida aqlli uy harorat monitoringi va boshqaruv tizimi" mavzusiga moslashtirildi. Upgrade doirasida AI, machine learning, neural network yoki prediction qo'shilmadi. Boshqaruv faqat sensor ma'lumotlari, diskret issiqlik tarqalish modeli va avtomatlashtirish qoidalariga asoslanadi.

### Upgrade qilingan modullar

- `backend/src/services/heatSimulation.js` - xonalar bo'yicha issiqlik tarqalishini hisoblash
- `backend/src/routes/heat.js` va `backend/src/controllers/heatController.js` - heat API endpointlari
- `backend/prisma/schema.prisma` - `RoomAdjacency`, `HeatSnapshot`, xona issiqlik parametrlarining qo'shilishi
- `backend/src/services/automationEngine.js` - `HEAT_STATUS` triggerlarini bajarish
- `frontend/src/stores/heat.js` va `frontend/src/services/heatService.js` - frontend heat state
- `DashboardPage.vue`, `RoomsPage.vue`, `RoomDetailPage.vue`, `AnalyticsPage.vue`, `AutomationsPage.vue` - heat map, status, grafik va qoidalar

### Amaliy bosqichlar

1. Xona parametrlarini kiritish: maydon, hajm, comfortMin, comfortMax, criticalMax, thermalCoeff.
2. Xonalar orasidagi bog'lanishni `RoomAdjacency` jadvalida saqlash.
3. Harorat sensorlaridan real qiymatlarni olish.
4. Diskret issiqlik tarqalish modeli orqali `simulatedTemp` hisoblash.
5. Xonaga `COLD`, `NORMAL`, `HOT`, `VERY_HOT` statusini berish.
6. `HeatSnapshot` jadvaliga tarixiy model natijalarini yozish.
7. Dashboard va Rooms sahifalarida rangli holatlarni ko'rsatish.
8. Analytics sahifasida heat history grafigini chiqarish.
9. `HEAT_STATUS` avtomatlashtirish qoidasiga ko'ra konditsioner/ventilyatorni yoqish.
10. README va texnik hujjatlarni yangi mavzuga mos yangilash.

---

## Smart Home - Real Vaqt Boshqarish va Monitoring Tizimi

---

## UMUMIY MA'LUMOT

| Parametr | Qiymat |
|----------|--------|
| **Frontend** | Vue.js 3 + Vite + Vuetify 3 + Pinia |
| **Backend** | Node.js + Express.js + Socket.io |
| **Database** | PostgreSQL 16 + Prisma ORM |
| **Real-time** | Socket.io (WebSocket) |
| **Auth** | JWT (access + refresh tokens) |

---

## BOSQICHLAR

### BOSQICH 1: LOYIHA INFRATUZILMASI
> Backend va Frontend asosiy skeletini o'rnatish

#### 1.1 Backend infratuzilma
- [ ] `backend/` papka yaratish va `npm init`
- [ ] Express.js, Socket.io, Prisma, JWT va boshqa paketlarni o'rnatish
- [ ] `.env` va `.env.example` fayllarini yaratish
- [ ] Express app konfiguratsiyasi (`app.js`)
  - CORS, Helmet, Morgan, JSON parser
  - Rate limiting
  - Global error handler
- [ ] Server entry point (`server.js`)
  - HTTP server + Socket.io attach
- [ ] Prisma schema yaratish (`prisma/schema.prisma`)
  - User, Room, Device, SensorData, Automation, Notification modellari
  - Enum'lar va relation'lar
- [ ] Prisma migration ishga tushirish
- [ ] Prisma client instance (`src/config/database.js`)
- [ ] Socket.io konfiguratsiyasi (`src/config/socket.js`)
- [ ] Environment konfiguratsiyasi (`src/config/env.js`)
- [ ] Logger utility (`src/utils/logger.js`)

#### 1.2 Frontend infratuzilma
- [ ] `npm create vue@latest` bilan Vue 3 + Vite loyihasi
- [ ] Vuetify 3 o'rnatish va konfiguratsiya (`src/plugins/vuetify.js`)
- [ ] Vue Router sozlash (`src/router/index.js`)
- [ ] Pinia sozlash
- [ ] Axios instance yaratish (`src/services/api.js`)
- [ ] Socket.io client plugin (`src/plugins/socket.js`)
- [ ] Layout komponentlari
  - `DefaultLayout.vue` (Sidebar + Header + Content)
  - `AuthLayout.vue` (Login/Register uchun)
- [ ] Asosiy sahifa skeletlari (bo'sh)

---

### BOSQICH 2: AUTENTIFIKATSIYA TIZIMI
> Ro'yxatdan o'tish, kirish, JWT token boshqaruvi

#### 2.1 Backend Auth
- [ ] Auth middleware (`src/middleware/auth.js`)
  - JWT token tekshirish
  - Foydalanuvchi ma'lumotlarini `req.user` ga biriktirish
- [ ] Validation middleware (`src/middleware/validate.js`)
- [ ] Auth controller (`src/controllers/authController.js`)
  - `register` - yangi foydalanuvchi (bcrypt parol)
  - `login` - email/parol, JWT token qaytarish
  - `logout` - token invalidation
  - `getMe` - joriy foydalanuvchi
  - `updateProfile` - profil yangilash
  - `changePassword` - parol o'zgartirish
- [ ] Auth routes (`src/routes/auth.js`)
- [ ] Input validation qoidalari

#### 2.2 Frontend Auth
- [ ] Auth store (`src/stores/auth.js`)
  - `login()`, `register()`, `logout()`, `fetchUser()`
  - Token localStorage'da saqlash
  - Auto-login (sahifa yangilanganda)
- [ ] Auth service (`src/services/authService.js`)
- [ ] Axios interceptor - token qo'shish va 401 handling
- [ ] `LoginPage.vue` - email/parol forma
- [ ] `RegisterPage.vue` - ro'yxatdan o'tish forma
- [ ] Router guard - himoyalangan sahifalar uchun
- [ ] Auth composable (`src/composables/useAuth.js`)

---

### BOSQICH 3: XONALAR VA QURILMALAR (CRUD)
> Asosiy ma'lumotlarni boshqarish

#### 3.1 Backend Rooms & Devices
- [ ] Room controller + routes
  - CRUD: create, getAll, getById (devices bilan), update, delete
- [ ] Device controller + routes
  - CRUD: create, getAll (filter, pagination), getById, update, delete
  - `control` endpoint - qurilmani boshqarish (on/off/set)
- [ ] Pagination utility
- [ ] Filter/search utility

#### 3.2 Frontend Rooms
- [ ] Rooms store (`src/stores/rooms.js`)
- [ ] Room service (`src/services/roomService.js`)
- [ ] `RoomsPage.vue` - xonalar ro'yxati (grid cards)
- [ ] `RoomCard.vue` - bitta xona kartasi
- [ ] `RoomForm.vue` - xona qo'shish/tahrirlash dialog
- [ ] `RoomDetailPage.vue` - xona ichidagi qurilmalar

#### 3.3 Frontend Devices
- [ ] Devices store (`src/stores/devices.js`)
- [ ] Device service (`src/services/deviceService.js`)
- [ ] `DevicesPage.vue` - qurilmalar ro'yxati (filter, search)
- [ ] `DeviceCard.vue` - qurilma kartasi (holat ko'rsatish)
- [ ] `DeviceControl.vue` - qurilma boshqarish (toggle, slider)
- [ ] Qurilma turlari bo'yicha komponentlar:
  - `TemperatureGauge.vue` - harorat ko'rsatkich
  - `LightSlider.vue` - yorqinlik slider
  - `MotionIndicator.vue` - harakat indikatori
  - `RelaySwitch.vue` - rele tugmasi

---

### BOSQICH 4: REAL VAQT TIZIMI (WebSocket)
> Sensor simulyatsiya va live ma'lumot uzatish

#### 4.1 Backend Real-time
- [ ] Sensor Simulator service (`src/services/sensorSimulator.js`)
  - Harorat: 15-40°C, kun vaqtiga qarab o'zgarish
  - Namlik: 20-90%, haroratga teskari korrelyatsiya
  - Yorug'lik: 0-65535 lux, kun/tun sikli
  - Harakat: random true/false
  - Qurilma boshqarish simulyatsiyaga ta'sir qiladi
- [ ] Socket.io handlers (`src/socket/index.js`)
  - `sensor:data` - sensor ma'lumotlarini broadcasting
  - `device:status` - qurilma holati o'zgarishi
  - `device:control` - client buyruqlarini qabul qilish
  - Room-based subscription (xona kanallari)
- [ ] JWT autentifikatsiya WebSocket handshake'da
- [ ] Sensor ma'lumotlarini PostgreSQL ga yozish (SensorData)

#### 4.2 Frontend Real-time
- [ ] Socket composable (`src/composables/useSocket.js`)
  - Ulanish, qayta ulanish, event listeners
- [ ] Devices store'ga WebSocket integratsiya
  - Real vaqt holat yangilanishi
- [ ] Live data ko'rsatish komponentlarda
  - Sensor qiymatlari animatsiya bilan yangilanishi
  - Online/offline status indicator

---

### BOSQICH 5: DASHBOARD
> Bosh sahifa - umumiy ko'rinish, tezkor boshqaruv

#### 5.1 Backend Dashboard
- [ ] Dashboard controller (`src/controllers/dashboardController.js`)
  - `getSummary` - umumiy statistika (xonalar soni, qurilmalar, aktiv/offline)
  - `getWeather` - tashqi ob-havo (OpenWeatherMap API yoki simulyatsiya)
- [ ] Dashboard routes

#### 5.2 Frontend Dashboard
- [ ] Dashboard store (`src/stores/dashboard.js`)
- [ ] `DashboardPage.vue` - bosh sahifa layout
- [ ] Dashboard komponentlari:
  - `StatsCard.vue` - statistika kartasi (xonalar, qurilmalar, alertlar soni)
  - `RoomOverview.vue` - xonalar holati grid
  - `QuickControl.vue` - tezkor yoqish/o'chirish tugmalari
  - `AlertPanel.vue` - kritik ogohlantirishlar
  - `WeatherWidget.vue` - ob-havo ma'lumoti

---

### BOSQICH 6: MONITORING VA GRAFIKLAR
> Tarixiy ma'lumotlar tahlili, grafiklar

#### 6.1 Backend Analytics
- [ ] Sensor controller (`src/controllers/sensorController.js`)
  - `getData` - vaqt oralig'i bo'yicha ma'lumotlar (1h, 24h, 7d, 30d)
  - `getLatest` - oxirgi o'lchov
  - `getStats` - o'rtacha, min, max, count
  - `exportData` - CSV/JSON export
- [ ] Sensor routes

#### 6.2 Frontend Charts
- [ ] Chart.js + vue-chartjs o'rnatish
- [ ] Sensors store (`src/stores/sensors.js`)
- [ ] Sensor service (`src/services/sensorService.js`)
- [ ] `AnalyticsPage.vue` - tahlil sahifasi
- [ ] Chart komponentlari:
  - `TemperatureChart.vue` - harorat grafigi (Line)
  - `HumidityChart.vue` - namlik grafigi (Line)
  - `LightChart.vue` - yorug'lik grafigi (Area)
  - `EnergyChart.vue` - energiya sarfi (Bar)
  - `RealtimeChart.vue` - real vaqt updating grafik
- [ ] Vaqt oralig'i tanlash (1 soat, 24 soat, 7 kun, 30 kun)
- [ ] Export tugmasi (CSV/JSON)

---

### BOSQICH 7: AVTOMATLASHTIRISH
> Stsenariylar va jadval bo'yicha boshqarish

#### 7.1 Backend Automations
- [ ] Automation controller + routes
  - CRUD + toggle (aktiv/noaktiv)
- [ ] Automation Engine (`src/services/automationEngine.js`)
  - Sensor trigger: "Agar harorat > 30°C, konditsionerni yoq"
  - Schedule trigger: "Har kuni 22:00 da yoritishni o'chir"
  - Action bajarish va loglash
- [ ] node-cron integratsiya (jadval uchun)

#### 7.2 Frontend Automations
- [ ] Automations store (`src/stores/automations.js`)
- [ ] Automation service (`src/services/automationService.js`)
- [ ] `AutomationsPage.vue` - stsenariylar ro'yxati
- [ ] `AutomationCard.vue` - stsenariy kartasi (toggle, edit, delete)
- [ ] `AutomationForm.vue` - stsenariy yaratish/tahrirlash
  - Trigger tanlash (sensor/jadval)
  - Shart tanlash (>, <, =)
  - Action tanlash (qurilma + buyruq)

---

### BOSQICH 8: BILDIRISHNOMALAR
> In-app notification tizimi

#### 8.1 Backend Notifications
- [ ] Notification controller + routes
  - getAll, markAsRead, markAllAsRead, delete
- [ ] Notification service (`src/services/notificationService.js`)
  - Yaratish va WebSocket orqali yuborish
  - Sensor threshold oshganda avtomatik yaratish

#### 8.2 Frontend Notifications
- [ ] Notifications store (`src/stores/notifications.js`)
- [ ] `NotificationsPage.vue` - bildirishnomalar tarixi
- [ ] `NotificationBell.vue` - header'dagi qo'ng'iroq (badge bilan)
- [ ] `NotificationItem.vue` - bitta bildirishnoma
- [ ] Toast/snackbar - yangi bildirishnoma kelganda

---

### BOSQICH 9: SOZLAMALAR VA PROFIL
> Foydalanuvchi sozlamalari, tema, til

#### 9.1 Frontend Settings
- [ ] `SettingsPage.vue`
  - Tema tanlash (dark/light)
  - Til tanlash (uz/en/ru)
  - Bildirishnoma sozlamalari
- [ ] `ProfilePage.vue`
  - Ism, email ko'rish/tahrirlash
  - Parol o'zgartirish
  - Avatar
- [ ] Theme composable (`src/composables/useTheme.js`)

---

### BOSQICH 10: SEED DATA VA YAKUNIY TEST
> Demo ma'lumotlar va integratsiya testi

#### 10.1 Seed Data
- [ ] `prisma/seed.js` - boshlang'ich ma'lumotlar
  - Admin foydalanuvchi (admin@smarthome.uz / admin123)
  - Demo foydalanuvchi (demo@smarthome.uz / demo123)
  - 5 ta xona: Yotoqxona, Mehmonxona, Oshxona, Hammom, Hovli
  - Har bir xonaga 3-5 ta qurilma (sensorlar + aktuatorlar)
  - Namuna avtomatlashtirish stsenariylar
  - Namuna bildirishnomalar
- [ ] Seed script'ni `package.json`ga qo'shish

#### 10.2 Yakuniy integratsiya
- [ ] Barcha sahifalar ishlayotganini tekshirish
- [ ] WebSocket ulanish barqarorligi
- [ ] Mobile responsive tekshirish
- [ ] Error handling barcha joylarda
- [ ] Loading state'lar
- [ ] Empty state'lar (ma'lumot yo'q holati)

---

## TEXNIK QARORLAR

### Backend arxitektura pattern
```
Request → Route → Middleware (auth, validate) → Controller → Service → Prisma → PostgreSQL
                                                                    ↓
                                                              Socket.io → Client
```

### Frontend arxitektura pattern
```
Page → Composable → Store (Pinia) → Service (Axios/Socket) → Backend API
  ↓
Component → Props/Events → Child Components
```

### Environment variables (.env)

```env
# Backend
PORT=3000
NODE_ENV=development
DATABASE_URL=postgresql://postgres:password@localhost:5432/smarthome
JWT_SECRET=your-super-secret-jwt-key-here
JWT_EXPIRES_IN=7d
CORS_ORIGIN=http://localhost:5173

# Sensor Simulator
SENSOR_INTERVAL=3000
SIMULATOR_ENABLED=true

# Weather API (ixtiyoriy)
WEATHER_API_KEY=your-openweathermap-key
WEATHER_CITY=Fergana
```

```env
# Frontend (.env)
VITE_API_URL=http://localhost:3000/api
VITE_SOCKET_URL=http://localhost:3000
```

---

## ISHGA TUSHIRISH TARTIBI

```bash
# 1. PostgreSQL ishga tushirish (Docker yoki lokal)
# 2. Backend
cd backend
npm install
npx prisma migrate dev --name init
npx prisma db seed
npm run dev

# 3. Frontend
cd frontend
npm install
npm run dev
```

### Docker Compose (ixtiyoriy)

```yaml
version: '3.8'
services:
  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: smarthome
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:
```

---

## KUTILGAN NATIJA

Loyiha tugallangandan keyin quyidagi funksional veb-ilova tayyor bo'ladi:

1. **Login/Register** - foydalanuvchi autentifikatsiyasi
2. **Dashboard** - real vaqt sensor ma'lumotlari, tezkor boshqaruv
3. **Rooms** - xonalar va ularning qurilmalarini boshqarish
4. **Devices** - har bir qurilmani alohida boshqarish (on/off, slider)
5. **Analytics** - grafik va statistika (harorat, namlik, yorug'lik trendi)
6. **Automations** - "Agar...bo'lsa...qil" stsenariylar
7. **Notifications** - real vaqt ogohlantirishlar
8. **Settings** - tema, til, profil sozlamalari

Barcha ma'lumotlar WebSocket orqali real vaqtda yangilanadi. Sensor simulyatori realistik qiymatlar generatsiya qiladi.
