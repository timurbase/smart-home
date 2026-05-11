"""Smart Home kurs ishi - II BOB generatsiyasi"""
import os
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

IMG_DIR = os.path.join(os.path.dirname(__file__), 'images')
OUTPUT = os.path.join(os.path.dirname(__file__), 'kurs-ishi-bob2.docx')

doc = Document()
section = doc.sections[0]
section.page_width = Cm(21.0)
section.page_height = Cm(29.7)
section.left_margin = Cm(3.0)
section.right_margin = Cm(1.5)
section.top_margin = Cm(2.0)
section.bottom_margin = Cm(2.0)

figure_counter = [0]

def set_font(run, name="Times New Roman", size=14, bold=False, italic=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic

def add_heading_center(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(12)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.5
    run = p.add_run(text)
    set_font(run, size=14, bold=True)

def add_section_heading(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(12)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.5
    pf.first_line_indent = Cm(0)
    run = p.add_run(text)
    set_font(run, size=14, bold=True)

def add_body(text, first_indent=True):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    if first_indent:
        pf.first_line_indent = Cm(1.25)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.5
    run = p.add_run(text)
    set_font(run, size=14)

def add_image(filename, width_cm=15.5, caption=None):
    img_path = os.path.join(IMG_DIR, filename)
    if not os.path.exists(img_path):
        print(f'[SKIP] {filename} not found')
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(6)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.0
    pf.first_line_indent = Cm(0)
    run = p.add_run()
    run.add_picture(img_path, width=Cm(width_cm))
    if caption:
        figure_counter[0] += 1
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf2 = p2.paragraph_format
        pf2.space_before = Pt(2)
        pf2.space_after = Pt(8)
        pf2.line_spacing = 1.5
        pf2.first_line_indent = Cm(0)
        run2 = p2.add_run(f"{figure_counter[0]}-rasm. {caption}")
        set_font(run2, size=12, italic=True)

def add_code_block(code_text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(3)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.0
    pf.first_line_indent = Cm(0)
    run = p.add_run(code_text)
    set_font(run, name="Consolas", size=9)


# ================================================================
# II BOB
# ================================================================
add_heading_center("II BOB. VUE.JS ASOSIDA BOSHQARUV VA MONITORING TIZIMINI ISHLAB CHIQISH")

# ================================================================
# 2.1
# ================================================================
add_section_heading('2.1 "Smart Home" tizimining mantiqiy strukturasi va ma\'lumotlar oqimini loyihalash')

add_body(
    'Mazkur bo\'limda ishlab chiqilgan "Smart Home" tizimining mantiqiy arxitekturasi, komponentlar o\'rtasidagi '
    'o\'zaro aloqalar va ma\'lumotlar oqimining tashkil etilishi batafsil yoritiladi. Tizim loyihalashda zamonaviy '
    'dasturiy ta\'minot muhandisligining asosiy tamoyillari — modullilik, qayta ishlatilishi mumkinlik va '
    'mas\'uliyatlarning ajratilishi (Separation of Concerns) — asosiy yo\'naltiruvchi printsiplar sifatida qo\'llanildi. '
    'Tizim arxitekturasi uch asosiy qatlamdan iborat bo\'lib, ular bir-biridan mustaqil ravishda ishlab chiqilgan '
    'va faqat aniq belgilangan interfeyslar orqali o\'zaro aloqa qiladi.'
)

add_body(
    'Tizimning umumiy arxitekturasi mijoz-server modeliga asoslangan bo\'lib, unda frontend ilova (Vue.js 3), '
    'backend server (Node.js + Express.js) va ma\'lumotlar bazasi (PostgreSQL) asosiy komponentlar sifatida ajralib turadi. '
    'Frontend ilova foydalanuvchi brauzeri muhitida ishlaydi va backend bilan ikki xil aloqa kanali orqali bog\'lanadi: '
    'birinchisi — an\'anaviy HTTP protokoli asosidagi RESTful API so\'rovlari (ma\'lumotlarni olish, yaratish, '
    'yangilash va o\'chirish operatsiyalari uchun); ikkinchisi — WebSocket protokoli asosidagi Socket.io kutubxonasi '
    'orqali ta\'minlanadigan doimiy ikki tomonlama aloqa kanali (sensor ma\'lumotlarining real vaqt rejimida '
    'yangilanishi va qurilmalarni boshqarish buyruqlarining tezkor uzatilishi uchun). Bu ikki kanalli yondashuv '
    'tizimning ham funksional to\'liqligini, ham real vaqt ishlash xususiyatini bir vaqtda ta\'minlash imkoniyatini beradi.'
)

add_image('architecture.png', 15.5, 'Smart Home tizimi arxitekturasi')

add_body(
    'Backend server arxitekturasi MVC (Model-View-Controller) naqshining modifikatsiyalangan shakli bo\'lib, unda '
    'Routes -> Middleware -> Controller -> Service -> Prisma ORM zanjiri asosida so\'rovlar qayta ishlanadi. Har bir '
    'HTTP so\'rov avval Express.js routeriga tushadi, keyin autentifikatsiya (JWT token tekshirish) va validatsiya '
    '(kirish ma\'lumotlarini tekshirish) middleware\'laridan o\'tadi, so\'ngra tegishli controller funksiyasiga yo\'naltiriladi. '
    'Controller biznes mantiqini bajarib, Prisma ORM orqali PostgreSQL ma\'lumotlar bazasiga murojaat qiladi. '
    'Ushbu qatlamli yondashuv kodning toza va tushunarli bo\'lishini, har bir qatlam o\'z mas\'uliyat doirasida '
    'ishlashini va tizimning kengaytiriluvchanligini ta\'minlaydi.'
)

add_body(
    'Ma\'lumotlar bazasi sifatida PostgreSQL 16 relyatsion ma\'lumotlar bazasi boshqarish tizimi tanlangan bo\'lib, '
    'u Prisma ORM (Object-Relational Mapping) kutubxonasi orqali boshqariladi. Prisma dasturchilar uchun '
    'type-safe ma\'lumotlar bazasi so\'rovlarini yozish imkoniyatini beradi va migratsiyalarni avtomatlashtirilgan '
    'tarzda boshqaradi. Tizim ma\'lumotlar bazasi 6 ta asosiy jadvaldan iborat: Users (foydalanuvchilar), '
    'Rooms (xonalar), Devices (qurilmalar), SensorData (sensor o\'lchovlari), Automations (avtomatlashtirish '
    'stsenariyalari) va Notifications (bildirishnomalar). Har bir jadval o\'rtasida aniq belgilangan foreign key '
    'munosabatlari mavjud bo\'lib, ular ma\'lumotlar yaxlitligini (referential integrity) ta\'minlaydi.'
)

add_image('er_diagram.png', 15.5, 'Ma\'lumotlar bazasi ER diagrammasi')

add_body(
    'Ma\'lumotlar oqimi tizimda ikki asosiy yo\'nalishda amalga oshiriladi. Birinchi yo\'nalish — sensorlardan '
    'foydalanuvchi interfeysigacha bo\'lgan ma\'lumot oqimi: sensor simulyatori har 3 soniyada yangi o\'lchovlarni '
    'generatsiya qiladi, ular backend serverga uzatiladi, PostgreSQL ma\'lumotlar bazasiga yoziladi va Socket.io '
    'orqali barcha ulangan mijoz ilovalariga real vaqt rejimida broadcast qilinadi. Ikkinchi yo\'nalish — '
    'foydalanuvchidan qurilmalargacha bo\'lgan boshqaruv buyruqlari oqimi: foydalanuvchi interfeysdagi tugma yoki '
    'slider orqali buyruq beradi, bu buyruq Socket.io kanali orqali serverga yuboriladi, server qurilma holatini '
    'yangilaydi va natijani barcha mijozlarga tarqatadi. Bundan tashqari, avtomatlashtirish dvigatel (Automation '
    'Engine) sensor qiymatlarini kuzatib, oldindan belgilangan shartlar bajarilganda avtomatik ravishda qurilmalarni '
    'boshqarish buyruqlarini ishga tushiradi.'
)

add_image('dataflow.png', 15.0, 'Ma\'lumotlar oqimi diagrammasi')

add_body(
    'Tizimning xavfsizlik qatlami bir nechta darajada amalga oshirilgan. Birinchidan, foydalanuvchi autentifikatsiyasi '
    'JSON Web Token (JWT) texnologiyasi asosida qurilgan — har bir muvaffaqiyatli kirish jarayonida server tomonidan '
    'imzolangan token yaratiladi va keyingi barcha so\'rovlarda ushbu token Authorization headerida yuboriladi. '
    'Ikkinchidan, parollar bcryptjs kutubxonasi yordamida 12 raundlik salt bilan xeshlanadi, bu esa parollarning '
    'ma\'lumotlar bazasida ochiq holda saqlanishini to\'liq bartaraf etadi. Uchinchidan, barcha API endpointlari '
    'rate limiting middleware orqali himoyalangan — 15 daqiqa ichida bitta IP manzildan 200 tadan ortiq so\'rov '
    'yuborilishiga ruxsat berilmaydi, autentifikatsiya endpointlari uchun esa bu chegara 20 tagacha cheklangan. '
    'To\'rtinchidan, Helmet middleware HTTP xavfsizlik headerlarini avtomatik ravishda o\'rnatadi, CORS sozlamalari '
    'esa faqat ruxsat berilgan originlardan kelgan so\'rovlarni qabul qilishni ta\'minlaydi.'
)

add_body(
    'WebSocket ulanishlari ham JWT token asosida autentifikatsiya qilinadi — mijoz Socket.io ulanishni o\'rnatishda '
    'handshake bosqichida tokenni yuboradi, server esa uni tekshirib, faqat autentifikatsiya qilingan foydalanuvchilarga '
    'ulanish ruxsatini beradi. Bundan tashqari, tizimda xonalarga asoslangan kanallar (rooms) mexanizmi joriy etilgan — '
    'foydalanuvchi muayyan xona sahifasiga o\'tganida, faqat o\'sha xonaga tegishli sensor ma\'lumotlarini qabul qiladi, '
    'bu esa tarmoq trafigini optimallashtiradi va keraksiz ma\'lumotlarning uzatilishini oldini oladi. Express-validator '
    'kutubxonasi esa barcha kirish ma\'lumotlarini — email formati, parol uzunligi, qurilma parametrlari — serverga '
    'yetib kelish paytida tekshiradi va noto\'g\'ri ma\'lumotlarni darhol rad etadi.'
)


# ================================================================
# 2.2
# ================================================================
add_section_heading('2.2 Vue.js komponentlari va State Management asosida interaktiv Dashboard yaratish')

add_body(
    'Foydalanuvchi interfeysining ishlab chiqilishi Vue.js 3 freymvorkining Composition API yondashuviga asoslangan '
    'bo\'lib, interfeys komponent asosidagi arxitektura tamoyillariga muvofiq tashkil etilgan. Har bir UI elementi '
    'alohida Vue komponenti sifatida ishlab chiqilgan bo\'lib, bu yondashuv kodning qayta ishlatilishi, mustaqil '
    'sinovdan o\'tkazilishi va jamoaviy ishlab chiqish jarayonida parallel ishlash imkoniyatini beradi. Tizim interfeysi '
    'Vuetify 3 Material Design komponent kutubxonasi asosida qurilgan bo\'lib, u 80 dan ortiq tayyor UI komponentlar — '
    'tugmalar, kartalar, jadvallar, dialoglar, navigatsiya elementlari — to\'plamini taqdim etadi. Vuetify ning '
    'adaptiv grid tizimi (12 ustunli) esa interfeysning turli o\'lchamdagi ekranlarda — smartfondan tortib ish stoli '
    'monitorigacha — to\'g\'ri va qulay ishlashini ta\'minlaydi.'
)

add_body(
    'Ilovaning sahifalar tuzilmasi Vue Router 4 kutubxonasi yordamida tashkil etilgan. Sahifalar ikki asosiy guruhga '
    'bo\'lingan: himoyalangan sahifalar (Dashboard, Rooms, Devices, Analytics, Automations, Notifications, Settings, '
    'Profile) va ochiq sahifalar (Login, Register). Himoyalangan sahifalar DefaultLayout komponenti ichida joylashgan '
    'bo\'lib, bu layout chap tomondagi navigatsiya paneli (sidebar) va yuqoridagi sarlavha paneli (app bar) ni o\'z '
    'ichiga oladi. Router guard mexanizmi har bir sahifaga o\'tishdan oldin foydalanuvchining autentifikatsiya holatini '
    'tekshiradi — agar token mavjud bo\'lmasa, foydalanuvchi avtomatik ravishda kirish sahifasiga yo\'naltiriladi. '
    'Barcha sahifalar lazy loading (dinamik import) usulida yuklanadi, ya\'ni foydalanuvchi muayyan sahifaga birinchi '
    'marta o\'tgandagina uning kodi yuklanadi, bu esa ilovaning dastlabki yuklash tezligini sezilarli darajada oshiradi.'
)

add_image('components.png', 15.5, 'Vue.js komponentlar iyerarxiyasi')

add_body(
    'Ilovaning holat boshqaruvi (state management) Pinia kutubxonasi yordamida markazlashtirilgan tarzda amalga '
    'oshirilgan. Pinia Vue.js 3 uchun rasmiy holat boshqaruv yechimi bo\'lib, Vuex kutubxonasining evolyutsion '
    'davomchisi hisoblanadi. Tizimda 5 ta asosiy store yaratilgan: useAuthStore (foydalanuvchi autentifikatsiyasi '
    'va profil ma\'lumotlari), useRoomStore (xonalar ro\'yxati va joriy xona), useDeviceStore (qurilmalar holati '
    'va boshqaruv), useDashboardStore (umumiy statistika) va useNotificationStore (bildirishnomalar va o\'qilmagan '
    'xabarlar soni). Har bir store reactive holatni saqlaydi va API so\'rovlarini bajaruvchi action funksiyalarini '
    'taqdim etadi. Store\'larning eng muhim xususiyati — WebSocket orqali kelgan ma\'lumotlarni qabul qilib, '
    'reactive holatni yangilash qobiliyatidir, bu esa interfeysning real vaqt rejimida avtomatik yangilanishini '
    'ta\'minlaydi.'
)

add_body(
    'Dashboard sahifasi tizimning asosiy boshqaruv markazi sifatida ishlab chiqilgan bo\'lib, u foydalanuvchiga '
    'uyning umumiy holatini bir qarashda ko\'rish va tezkor boshqaruv amallarini bajarish imkoniyatini beradi. '
    'Dashboard sahifasi to\'rtta asosiy statistika kartasidan (xonalar soni, aktiv qurilmalar, stsenariylar, '
    'bildirishnomalar), sensor holati panelidan (barcha sensorlarning joriy qiymatlari) va tezkor boshqaruv '
    'panelidan (aktuatorlarni yoqish/o\'chirish) iborat. Statistika kartalari useDashboardStore orqali backend '
    'API dan olinadi, sensor qiymatlari esa WebSocket orqali har 3 soniyada avtomatik ravishda yangilanadi.'
)

add_image('login.png', 15.0, 'Tizimga kirish sahifasi')

add_image('dashboard.png', 15.0, 'Bosh sahifa — Dashboard')

add_body(
    'Xonalar boshqaruvi tizimning muhim funksional qismlaridan biri bo\'lib, foydalanuvchiga uyning turli xonalarini '
    'yaratish, tahrirlash va o\'chirish imkoniyatini beradi. RoomsPage sahifasi barcha xonalarni grid ko\'rinishida '
    'ko\'rsatadi, har bir xona kartasida xona nomi, ikonkasi, qurilmalar soni va ularning joriy holati aks ettiriladi. '
    'Foydalanuvchi istalgan xonani bosish orqali RoomDetailPage sahifasiga o\'tadi, bu yerda xonadagi barcha '
    'qurilmalar batafsil ko\'rsatiladi — sensorlar o\'zlarining joriy qiymatlarini real vaqtda ko\'rsatadi, '
    'aktuatorlar esa interaktiv boshqaruv elementlari (switch, slider) orqali boshqariladi. Termostat qurilmalari '
    'uchun maxsus slider komponenti ishlab chiqilgan bo\'lib, foydalanuvchi maqsad haroratni o\'rnatishi mumkin.'
)

add_image('rooms.png', 15.0, 'Xonalar ro\'yxati sahifasi')

add_image('room_detail.png', 15.0, 'Xona batafsil ko\'rinishi — qurilmalar boshqaruvi')

add_body(
    'Qurilmalar sahifasi (DevicesPage) barcha qurilmalarni batafsil filtrlash va qidirish imkoniyatlari bilan '
    'taqdim etadi. Foydalanuvchi qurilmalarni xona, kategoriya (harorat, namlik, yorug\'lik, harakat, rele, '
    'termostat) va holat (online/offline) bo\'yicha filtrlashi, shuningdek, nom bo\'yicha qidirishi mumkin. '
    'Har bir qurilma kartasida qurilma nomi, kategoriyasi, joylashgan xonasi, joriy holati va qiymati ko\'rsatiladi. '
    'Aktuator turdagi qurilmalar uchun boshqaruv elementlari (switch tugmalari) to\'g\'ridan-to\'g\'ri karta ichida '
    'joylashtirilgan bo\'lib, foydalanuvchi sahifadan chiqmasdan qurilmalarni boshqarishi mumkin. Yangi qurilma '
    'qo\'shish uchun dialog oynasi mavjud bo\'lib, unda qurilma nomi, turi, kategoriyasi va joylashgan xonasi '
    'tanlanadi. Qurilma boshqarish buyruqlari deviceStore ning controlDevice funksiyasi orqali backend API ga '
    'yuboriladi va natija WebSocket orqali barcha ulangan foydalanuvchilarga tarqatiladi.'
)

add_image('devices.png', 15.0, 'Qurilmalar ro\'yxati va boshqaruv sahifasi')


# ================================================================
# 2.3
# ================================================================
add_section_heading('2.3 Real vaqt rejimida qurilmalar bilan sinxron aloqa o\'rnatish va tizim barqarorligini baholash')

add_body(
    'Tizimning eng muhim texnik xususiyatlaridan biri — sensor ma\'lumotlarining real vaqt rejimida yangilanishi '
    'va qurilmalar holatining barcha ulangan foydalanuvchilarga bir vaqtda ko\'rsatilishidir. Ushbu funksionallik '
    'Socket.io kutubxonasi orqali amalga oshirilgan bo\'lib, u WebSocket protokolining abstraksiya qatlami sifatida '
    'ishlaydi va bir qator muhim qo\'shimcha imkoniyatlarni — avtomatik qayta ulanish, xonalarga bo\'lish va '
    'hodisalarga asoslangan arxitektura — taqdim etadi. Backend serverda SensorSimulator sinfi har 3 soniyada barcha '
    'ONLINE holatidagi sensorlar uchun yangi qiymatlarni generatsiya qiladi. Generatsiya algoritmi kun vaqtiga '
    'qarab realistik qiymatlarni ishlab chiqadi: harorat kunduzi yuqoriroq (24-28°C), kechasi pastroq (18-20°C); '
    'yorug\'lik kunduzi 500-1500 lux, tungi vaqtda 0-10 lux; harakat kunduzi 30% ehtimollik bilan, tunda 5% '
    'ehtimollik bilan generatsiya qilinadi.'
)

add_body(
    'Frontend tomonida useSocket composable funksiyasi Socket.io mijoz ulanishini boshqaradi. Ushbu composable '
    'Vue.js ning Composition API yondashuvi asosida ishlab chiqilgan bo\'lib, uni istalgan komponentga import qilish '
    'va foydalanish mumkin. useSocket funksiyasi uchta asosiy WebSocket hodisasini tinglaydi: "sensor:data" — sensor '
    'qiymati yangilanganda useDeviceStore ning updateSensorFromSocket funksiyasini chaqiradi va tegishli qurilmaning '
    'reactive holatini yangilaydi; "device:status" — qurilma holati o\'zgarganda (masalan, foydalanuvchi rele ni '
    'yoqganda) updateDeviceFromSocket funksiyasi orqali barcha komponentlardagi qurilma holatini sinxronlaydi; '
    '"notification:new" — yangi bildirishnoma paydo bo\'lganda useNotificationStore ning addFromSocket funksiyasi '
    'orqali bildirishnomalar ro\'yxatiga qo\'shadi va o\'qilmagan xabarlar sonini oshiradi. Ushbu arxitektura '
    'foydalanuvchiga sahifani qayta yuklamasdan barcha o\'zgarishlarni darhol ko\'rish imkoniyatini beradi.'
)

add_body(
    'Tahlil (Analytics) sahifasi sensor ma\'lumotlarining vaqt bo\'yicha o\'zgarishini grafik shaklida vizuallashtirish '
    'imkoniyatini beradi. Chart.js 4 kutubxonasi va uning Vue.js wrapper\'i bo\'lgan vue-chartjs yordamida interaktiv '
    'chiziqli grafiklar yaratilgan. Foydalanuvchi istalgan sensorni tanlashi va vaqt oralig\'ini (1 soat, 24 soat, '
    '7 kun, 30 kun) belgilashi mumkin. Grafik ma\'lumotlari backend API dan olinadi — sensorService.getData funksiyasi '
    'tegishli vaqt oralig\'idagi barcha o\'lchovlarni so\'raydi va Chart.js uchun kerakli formatga o\'zgartiradi. '
    'Grafik sozlamalari (chartOptions) responsive rejimda ishlash, grid chiziqlari, ranglash va tooltip\'larni '
    'o\'z ichiga oladi. Bundan tashqari, sahifada 24 soatlik statistika kartalar — o\'rtacha, minimal va maksimal '
    'qiymatlar — ko\'rsatiladi. Ma\'lumotlarni CSV formatda eksport qilish funksiyasi ham mavjud bo\'lib, '
    'foydalanuvchi tarixiy ma\'lumotlarni yuklab olishi va tashqi vositalarda tahlil qilishi mumkin.'
)

add_image('analytics.png', 15.0, 'Tahlil sahifasi — sensor ma\'lumotlari grafigi')

add_body(
    'Avtomatlashtirish tizimi (Automation Engine) foydalanuvchilarga "Agar ... bo\'lsa ... qil" shaklidagi '
    'stsenariylarni yaratish imkoniyatini beradi. Har bir stsenariy uchta asosiy qismdan iborat: trigger (qachon '
    'ishga tushadi), shart (qaysi holatda) va harakat (nimani bajaradi). Trigger sifatida sensor qiymati yoki '
    'vaqt jadvali (cron format) tanlanishi mumkin. Sensor trigger uchun foydalanuvchi shart operatorini (katta, '
    'kichik, teng, katta-teng, kichik-teng) va chegara qiymatini belgilaydi. Harakat sifatida esa istalgan '
    'aktuator qurilmani yoqish, o\'chirish yoki muayyan qiymatga o\'rnatish buyrug\'i tanlanadi. Masalan, '
    '"Agar yotoqxona harorati 30°C dan oshsa, konditsionerni yoq" yoki "Agar mehmonxonada harakat sezilsa, '
    'chiroqni yoq" kabi stsenariylar yaratilishi mumkin. Backend serverda AutomationEngine sinfi sensor '
    'ma\'lumotlari yangilanganda barcha aktiv stsenariylarni tekshiradi va shartlar bajarilganda avtomatik '
    'ravishda tegishli harakatlarni bajaradi.'
)

add_image('automations.png', 15.0, 'Avtomatlashtirish stsenariyalari sahifasi')

add_body(
    'Bildirishnomalar tizimi foydalanuvchilarni muhim hodisalar haqida xabardor qiladi. Bildirishnomalar to\'rt '
    'turdagi bo\'ladi: ogohlantirish (warning) — sensor qiymati belgilangan chegaradan oshganda avtomatik yaratiladi; '
    'xato (error) — tizim xatoliklari; ma\'lumot (info) — umumiy xabarlar; muvaffaqiyat (success) — ijobiy hodisalar. '
    'Backend serverda SensorSimulator sinfi har bir sensor o\'lchovidan keyin threshold qiymatini tekshiradi — agar '
    'joriy qiymat chegaradan oshgan bo\'lsa va oxirgi 5 daqiqa ichida shu sensor uchun ogohlantirish yaratilmagan '
    'bo\'lsa, yangi bildirishnoma yaratadi va WebSocket orqali foydalanuvchiga yuboradi. Frontend tomonida '
    'NotificationBell komponenti sarlavha panelida joylashgan bo\'lib, o\'qilmagan xabarlar sonini badge ko\'rinishida '
    'ko\'rsatadi. NotificationsPage sahifasi barcha bildirishnomalar tarixini ko\'rsatadi va foydalanuvchiga ularni '
    'o\'qilgan deb belgilash yoki o\'chirish imkoniyatini beradi.'
)

add_image('notifications.png', 15.0, 'Bildirishnomalar sahifasi')

add_body(
    'Tizimning barqarorligi va ishlash samaradorligi bir nechta texnik yechimlar orqali ta\'minlangan. Birinchidan, '
    'PostgreSQL ma\'lumotlar bazasida strategik indekslar yaratilgan — sensor_data jadvali uchun (deviceId, timestamp) '
    'kompozit indeksi vaqt oralig\'i bo\'yicha so\'rovlarni tezlashtiradi, notifications jadvali uchun (userId, isRead, '
    'createdAt) indeksi o\'qilmagan bildirishnomalarni tez topish imkoniyatini beradi. Ikkinchidan, frontend ilovada '
    'barcha sahifalar lazy loading usulida yuklanadi, bu esa dastlabki bundle hajmini kamaytiradi — asosiy index.js '
    'faylining gzipped hajmi atigi 144 KB ni tashkil etadi. Uchinchidan, Pinia store\'lari reactive holatni samarali '
    'boshqaradi — Vue.js ning virtual DOM texnologiyasi faqat o\'zgargan komponentlarni qayta renderlaydi, bu esa '
    'ko\'p sonli sensorlar bir vaqtda yangilanganda ham interfeys ishlash tezligini yuqori darajada saqlaydi.'
)

add_body(
    'Tizimning adaptiv (responsive) dizayni Vuetify 3 ning grid tizimi yordamida amalga oshirilgan. Interfeys uchta '
    'asosiy breakpoint uchun optimallashtirilgan: mobil qurilmalar (< 600px) — navigatsiya paneli hamburger menu '
    'orqali ochiladi, kontent bir ustunda joylashadi; planshetlar (600-1024px) — navigatsiya paneli ixchamlashtirilgan '
    'holda ko\'rsatiladi, kontent ikki ustunda joylashadi; ish stoli kompyuterlari (> 1024px) — to\'liq navigatsiya '
    'paneli va ko\'p ustunli kontent joylashishi. Dark va light tema o\'rtasida almashish imkoniyati mavjud bo\'lib, '
    'tema tanlovi foydalanuvchi profilida saqlanadi va keyingi kirishlarda avtomatik qo\'llaniladi. Barcha ranglar '
    'Vuetify tema konfiguratsiyasida markazlashtirilgan tarzda belgilangan bo\'lib, bu tizimning vizual izchilligini '
    'ta\'minlaydi.'
)

add_image('settings.png', 15.0, 'Sozlamalar sahifasi — tema va til tanlash')

add_body(
    'Xulosa qilib aytganda, ishlab chiqilgan "Smart Home" tizimi zamonaviy veb-texnologiyalar asosida to\'liq '
    'funksional aqlli uy boshqaruv va monitoring yechimini taqdim etadi. Tizim 5 ta xona, 20 ta qurilma (sensorlar '
    'va aktuatorlar), real vaqt rejimida sensor ma\'lumotlarini yangilash, interaktiv grafiklar, avtomatlashtirish '
    'stsenariyalari va bildirishnomalar tizimini o\'z ichiga oladi. WebSocket texnologiyasi orqali ma\'lumotlar har '
    '3 soniyada yangilanadi va barcha ulangan foydalanuvchilarga bir vaqtda tarqatiladi. Tizimning modulli '
    'arxitekturasi yangi sensor turlari, qurilma kategoriyalari va funksional imkoniyatlarni qo\'shishni sezilarli '
    'darajada osonlashtiradi, bu esa uning kelajakda rivojlantiriluvchanligini ta\'minlaydi.'
)


# ================================================================
# SAVE
# ================================================================
doc.save(OUTPUT)
total_chars = sum(len(p.text) for p in doc.paragraphs)
print(f'\n=== II BOB yaratildi ===')
print(f'Fayl: {OUTPUT}')
print(f'Rasmlar soni: {figure_counter[0]}')
print(f'Matn hajmi: {total_chars:,} belgi')
