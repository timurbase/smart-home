"""README - Loyihani ishga tushirish bo'yicha qo'llanma (docx)"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUTPUT = os.path.join(os.path.dirname(__file__), 'README.docx')

doc = Document()
section = doc.sections[0]
section.page_width = Cm(21.0)
section.page_height = Cm(29.7)
section.left_margin = Cm(2.5)
section.right_margin = Cm(2.0)
section.top_margin = Cm(2.0)
section.bottom_margin = Cm(2.0)

def set_font(run, name="Times New Roman", size=12, bold=False, italic=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color

def add_title(text, size=18, color=RGBColor(0x1A, 0x37, 0x6D)):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(6)
    pf.space_after = Pt(12)
    run = p.add_run(text)
    set_font(run, size=size, bold=True, color=color)

def add_h1(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(18)
    pf.space_after = Pt(8)
    run = p.add_run(text)
    set_font(run, size=15, bold=True, color=RGBColor(0x1A, 0x37, 0x6D))

def add_h2(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(12)
    pf.space_after = Pt(6)
    run = p.add_run(text)
    set_font(run, size=13, bold=True, color=RGBColor(0x2E, 0x7D, 0x32))

def add_body(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing = 1.4
    pf.space_after = Pt(4)
    run = p.add_run(text)
    set_font(run, size=12)

def add_bullet(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    pf = p.paragraph_format
    pf.left_indent = Cm(0.5 + level * 0.7)
    pf.line_spacing = 1.3
    pf.space_after = Pt(2)
    run = p.add_run(text)
    set_font(run, size=12)

def add_step(num, title, desc=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(6)
    pf.space_after = Pt(2)
    run1 = p.add_run(f"{num}. ")
    set_font(run1, size=12, bold=True, color=RGBColor(0xC6, 0x28, 0x28))
    run2 = p.add_run(title)
    set_font(run2, size=12, bold=True)
    if desc:
        p2 = doc.add_paragraph()
        pf2 = p2.paragraph_format
        pf2.left_indent = Cm(0.7)
        pf2.line_spacing = 1.3
        pf2.space_after = Pt(2)
        run3 = p2.add_run(desc)
        set_font(run3, size=12)

def add_code(code_text, lang_label=None):
    if lang_label:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(6)
        pf.space_after = Pt(0)
        run = p.add_run(lang_label)
        set_font(run, name="Consolas", size=10, italic=True, color=RGBColor(0x66, 0x66, 0x66))

    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.5)
    pf.space_before = Pt(2)
    pf.space_after = Pt(8)
    pf.line_spacing = 1.1

    # Background shading
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), 'F5F5F5')
    pPr.append(shd)

    run = p.add_run(code_text)
    set_font(run, name="Consolas", size=10, color=RGBColor(0x2E, 0x2E, 0x2E))

def add_info_box(title, text, color=RGBColor(0xFF, 0x98, 0x00)):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(8)
    pf.space_after = Pt(4)
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), 'FFF8E1')
    pPr.append(shd)
    run1 = p.add_run(f"⚠ {title}: ")
    set_font(run1, size=12, bold=True, color=color)
    run2 = p.add_run(text)
    set_font(run2, size=12)


# ================================================================
# CONTENT
# ================================================================
add_title("SMART HOME LOYIHASI")
add_title("Ishga tushirish bo'yicha qo'llanma", size=14, color=RGBColor(0x55, 0x55, 0x55))

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Vue.js + Node.js + SQLite asosida real vaqt aqlli uy boshqaruv tizimi")
set_font(run, size=12, italic=True, color=RGBColor(0x77, 0x77, 0x77))

# ================================================================
add_h1("1. LOYIHA HAQIDA")
add_body(
    "Smart Home — bu Vue.js 3 frontend freymvorki, Node.js + Express.js backend platformasi va SQLite "
    "ma'lumotlar bazasi asosida ishlab chiqilgan to'liq funksional aqlli uy boshqaruv tizimidir. Tizim "
    "WebSocket orqali real vaqt rejimida sensor ma'lumotlarini yangilash, qurilmalarni masofadan boshqarish, "
    "interaktiv grafiklar, avtomatlashtirish stsenariyalari va bildirishnomalar tizimini o'z ichiga oladi."
)

add_h2("Asosiy imkoniyatlari:")
add_bullet("Real vaqt sensor monitoringi (harorat, namlik, yorug'lik, harakat)")
add_bullet("Qurilmalarni masofadan boshqarish (yoritish, konditsioner, rele)")
add_bullet("Interaktiv grafiklar va tarixiy ma'lumotlar tahlili")
add_bullet("Avtomatlashtirish stsenariyalari (\"Agar harorat > 30°C bo'lsa, konditsionerni yoq\")")
add_bullet("In-app bildirishnomalar tizimi")
add_bullet("Foydalanuvchi autentifikatsiyasi (JWT)")
add_bullet("Adaptiv (responsive) interfeys — mobil va desktop")
add_bullet("Dark va light tema")

# ================================================================
add_h1("2. TEXNOLOGIYALAR")

add_h2("Frontend:")
add_bullet("Vue.js 3 (Composition API)")
add_bullet("Vite (build tool)")
add_bullet("Vuetify 3 (Material Design UI)")
add_bullet("Pinia (state management)")
add_bullet("Vue Router 4 (routing)")
add_bullet("Socket.io-client (WebSocket)")
add_bullet("Chart.js (grafiklar)")
add_bullet("Axios (HTTP)")

add_h2("Backend:")
add_bullet("Node.js 20+")
add_bullet("Express.js 4 (REST API)")
add_bullet("Socket.io (WebSocket server)")
add_bullet("Prisma 5 (ORM)")
add_bullet("SQLite (ma'lumotlar bazasi)")
add_bullet("JWT (autentifikatsiya)")
add_bullet("bcryptjs (parol heshlash)")
add_bullet("node-cron (jadval bo'yicha avtomatlashtirish)")

# ================================================================
add_h1("3. TIZIM TALABLARI")
add_bullet("Operatsion tizim: Windows 10/11, macOS, Linux")
add_bullet("Node.js: 20.0.0 yoki yuqori versiyasi")
add_bullet("npm: 10.0.0 yoki yuqori versiyasi")
add_bullet("Diskdagi bo'sh joy: kamida 500 MB")
add_bullet("Operativ xotira: kamida 4 GB")
add_bullet("Brauzer: Chrome 100+, Firefox 100+, Edge 100+, Safari 16+")

add_info_box("Eslatma", "PostgreSQL yoki Docker o'rnatish KERAK EMAS. Loyiha SQLite asosida ishlaydi va u Prisma kutubxonasi bilan birga avtomatik o'rnatiladi.")

# ================================================================
add_h1("4. LOYIHANI O'RNATISH")

add_h2("4.1. Node.js o'rnatish")
add_body(
    "Agar Node.js o'rnatilmagan bo'lsa, https://nodejs.org saytidan LTS versiyasini yuklab oling va o'rnating. "
    "O'rnatish tugagandan so'ng terminalda quyidagi buyruqni bajaring va versiya raqami chiqayotganini tekshiring:"
)
add_code("node --version\nnpm --version", "Terminal:")

add_h2("4.2. Loyiha paketlarini o'rnatish")
add_body(
    "Loyiha papkasiga kiring va backend hamda frontend uchun paketlarni o'rnating. Bu jarayon birinchi marta "
    "5-10 daqiqa davom etishi mumkin."
)
add_code(
    'cd "D:\\Ulugbek\\2025-2026\\Kur ishi\\Smart home\\backend"\n'
    'npm install',
    "Backend paketlari:"
)
add_code(
    'cd "D:\\Ulugbek\\2025-2026\\Kur ishi\\Smart home\\frontend"\n'
    'npm install',
    "Frontend paketlari:"
)

add_h2("4.3. Ma'lumotlar bazasini yaratish")
add_body(
    "Backend papkasida quyidagi buyruqlarni bajaring. Bu SQLite ma'lumotlar bazasi faylini yaratadi (dev.db) "
    "va boshlang'ich ma'lumotlar (5 xona, 20 qurilma, demo foydalanuvchilar) bilan to'ldiradi."
)
add_code(
    "npx prisma migrate dev --name init\n"
    "npx prisma db seed",
    "Backend papkasida:"
)

# ================================================================
add_h1("5. LOYIHANI ISHGA TUSHIRISH")

add_h2("Variant A: Avtomatik (start.bat orqali) - TAVSIYA ETILADI")
add_step("1", "Loyiha asosiy papkasini oching", "D:\\Ulugbek\\2025-2026\\Kur ishi\\Smart home\\")
add_step("2", "start.bat fayliga 2 marta bosing", "Bu fayl backend va frontend serverlarini avtomatik ishga tushiradi va brauzerni ochadi.")
add_step("3", "Ikki yangi terminal oynasi ochiladi", "Birinchi oynada — Backend (port 3000), ikkinchi oynada — Frontend (port 5173).")
add_step("4", "Brauzer avtomatik ochiladi", "http://localhost:5173 manzilida loyiha sahifasi yuklanadi.")

add_h2("Variant B: Qo'lda ishga tushirish")
add_body("Agar bat fayl ishlamasa, ikki alohida terminal oynasini oching va quyidagi buyruqlarni bajaring:")

add_code(
    'cd "D:\\Ulugbek\\2025-2026\\Kur ishi\\Smart home\\backend"\n'
    'npm run dev',
    "Terminal 1 (Backend):"
)
add_body("Backend muvaffaqiyatli ishga tushganda quyidagi xabarlar ko'rinadi:")
add_code(
    "Sensor simulator started (interval: 3000ms)\n"
    "Smart Home server running on port 3000\n"
    "Environment: development\n"
    "Sensor simulator: ON"
)

add_code(
    'cd "D:\\Ulugbek\\2025-2026\\Kur ishi\\Smart home\\frontend"\n'
    'npm run dev',
    "Terminal 2 (Frontend):"
)
add_body("Frontend muvaffaqiyatli ishga tushganda:")
add_code(
    "VITE v8.0.8  ready in 1884 ms\n"
    "➜  Local:   http://localhost:5173/"
)

add_body("Brauzeringizda http://localhost:5173 manzilini oching.")

# ================================================================
add_h1("6. TIZIMGA KIRISH")

add_body("Tizimga kirish uchun quyidagi demo hisoblardan foydalaning:")

add_h2("Demo foydalanuvchi (USER):")
add_code("Email: demo@smarthome.uz\nParol: demo123")

add_h2("Administrator (ADMIN):")
add_code("Email: admin@smarthome.uz\nParol: admin123")

# ================================================================
add_h1("7. LOYIHA TUZILMASI")

add_code(
    "Smart home/\n"
    "├── backend/                # Node.js + Express.js API\n"
    "│   ├── prisma/\n"
    "│   │   ├── schema.prisma  # Ma'lumotlar bazasi sxemasi\n"
    "│   │   ├── dev.db         # SQLite ma'lumotlar bazasi\n"
    "│   │   ├── migrations/    # Migration fayllari\n"
    "│   │   └── seed.js        # Boshlang'ich ma'lumotlar\n"
    "│   ├── src/\n"
    "│   │   ├── config/        # Database, Socket, Env\n"
    "│   │   ├── controllers/   # Auth, Room, Device, Sensor, ...\n"
    "│   │   ├── middleware/    # Auth, validate, rateLimiter\n"
    "│   │   ├── routes/        # API routes\n"
    "│   │   ├── services/      # Sensor simulator, Automation\n"
    "│   │   ├── socket/        # WebSocket handlers\n"
    "│   │   └── app.js         # Express app\n"
    "│   ├── server.js          # Entry point\n"
    "│   ├── .env               # Environment variables\n"
    "│   └── package.json\n"
    "│\n"
    "├── frontend/              # Vue.js 3 + Vite + Vuetify\n"
    "│   ├── src/\n"
    "│   │   ├── pages/         # Dashboard, Login, Rooms, ...\n"
    "│   │   ├── components/    # Reusable Vue komponentlari\n"
    "│   │   ├── layouts/       # DefaultLayout, AuthLayout\n"
    "│   │   ├── stores/        # Pinia state management\n"
    "│   │   ├── services/      # API services (Axios)\n"
    "│   │   ├── composables/   # useSocket, useTheme, useAuth\n"
    "│   │   ├── plugins/       # Vuetify, Socket.io\n"
    "│   │   ├── router/        # Vue Router konfiguratsiya\n"
    "│   │   ├── App.vue\n"
    "│   │   └── main.js\n"
    "│   ├── .env               # Frontend environment\n"
    "│   ├── vite.config.js\n"
    "│   └── package.json\n"
    "│\n"
    "├── documents/             # Hujjatlar va kurs ishi\n"
    "├── start.bat              # Loyihani ishga tushirish\n"
    "├── stop.bat               # Loyihani to'xtatish\n"
    "├── TEXNIK_TOPSHIRIQ.md\n"
    "├── LOYIHA_REJASI.md\n"
    "└── README.docx            # Bu fayl"
)

# ================================================================
add_h1("8. ASOSIY SAHIFALAR")
add_bullet("Dashboard (/) — bosh sahifa, umumiy statistika va tezkor boshqaruv")
add_bullet("Xonalar (/rooms) — barcha xonalar ro'yxati va boshqaruvi")
add_bullet("Xona batafsil (/rooms/:id) — bitta xonadagi qurilmalar")
add_bullet("Qurilmalar (/devices) — barcha qurilmalar (filter, search)")
add_bullet("Tahlil (/analytics) — sensor ma'lumotlari grafiklari")
add_bullet("Avtomatlashtirish (/automations) — stsenariylar boshqaruvi")
add_bullet("Bildirishnomalar (/notifications) — tizim ogohlantirishlari")
add_bullet("Sozlamalar (/settings) — tema, til, profil")

# ================================================================
add_h1("9. PORTLAR VA MANZILLAR")
add_code(
    "Backend API:    http://localhost:3000\n"
    "Frontend (Web): http://localhost:5173\n"
    "Health check:   http://localhost:3000/api/health\n"
    "API Base:       http://localhost:3000/api\n"
    "WebSocket:      ws://localhost:3000\n"
    "SQLite DB:      backend/prisma/dev.db"
)

# ================================================================
add_h1("10. TIPIK MUAMMOLAR VA YECHIMLARI")

add_h2("Muammo: \"Port 3000 already in use\"")
add_body("Yechim: Backend allaqachon ishlamoqda. stop.bat ni ishga tushiring yoki Task Manager orqali node.exe jarayonini to'xtating.")

add_h2("Muammo: \"npm install\" xato beradi")
add_body("Yechim: Node.js versiyasini tekshiring (20+ bo'lishi kerak). package-lock.json va node_modules ni o'chirib qayta urinib ko'ring:")
add_code(
    "rm -rf node_modules package-lock.json\n"
    "npm install"
)

add_h2("Muammo: Sensor ma'lumotlari yangilanmayapti")
add_body("Yechim: Brauzer konsolida (F12) WebSocket ulanish xatolarini tekshiring. Backend serveri ishlab turganini tasdiqlang.")

add_h2("Muammo: \"Database error\" yoki \"Migration not found\"")
add_body("Yechim: Backend papkasida quyidagi buyruqni bajaring:")
add_code(
    "cd backend\n"
    "rm -rf prisma/dev.db prisma/migrations\n"
    "npx prisma migrate dev --name init\n"
    "npx prisma db seed"
)

add_h2("Muammo: Frontend yuklanmayapti")
add_body("Yechim: frontend/.env faylida API URL to'g'ri ekanligini tekshiring:")
add_code(
    "VITE_API_URL=http://localhost:3000/api\n"
    "VITE_SOCKET_URL=http://localhost:3000"
)

# ================================================================
add_h1("11. LOYIHANI TO'XTATISH")
add_body("Loyihani to'xtatish uchun ikki usul mavjud:")
add_step("Avtomatik", "stop.bat fayliga 2 marta bosing", "Bu fayl barcha node.exe jarayonlarini to'xtatadi.")
add_step("Qo'lda", "Backend va frontend terminallarida Ctrl+C tugmalarini bosing")

# ================================================================
add_h1("12. QO'SHIMCHA BUYRUQLAR")

add_h2("Backend buyruqlari:")
add_code(
    "npm run dev          # Development serverni ishga tushirish (nodemon)\n"
    "npm start            # Production serverni ishga tushirish\n"
    "npm run seed         # Ma'lumotlar bazasini qayta seed qilish\n"
    "npm run db:migrate   # Yangi migration yaratish\n"
    "npm run db:studio    # Prisma Studio ochish (DB GUI)"
)

add_h2("Frontend buyruqlari:")
add_code(
    "npm run dev          # Development serverni ishga tushirish\n"
    "npm run build        # Production build yaratish\n"
    "npm run preview      # Production build ni preview qilish"
)

add_h2("Prisma Studio (Ma'lumotlar bazasi GUI):")
add_body("Ma'lumotlar bazasini brauzerdan ko'rish va tahrirlash uchun:")
add_code(
    "cd backend\n"
    "npx prisma studio"
)
add_body("Bu http://localhost:5555 manzilida Prisma Studio'ni ochadi.")

# ================================================================
add_h1("13. MUALLIFLAR")
p = doc.add_paragraph()
pf = p.paragraph_format
pf.line_spacing = 1.5
run1 = p.add_run("Talaba: ")
set_font(run1, bold=True, size=12)
run2 = p.add_run("Sahobiddinov Adhamjon Vohidjon o'g'li")
set_font(run2, size=12)

p = doc.add_paragraph()
pf = p.paragraph_format
pf.line_spacing = 1.5
run1 = p.add_run("Guruh: ")
set_font(run1, bold=True, size=12)
run2 = p.add_run("23.12")
set_font(run2, size=12)

p = doc.add_paragraph()
pf = p.paragraph_format
pf.line_spacing = 1.5
run1 = p.add_run("Rahbar: ")
set_font(run1, bold=True, size=12)
run2 = p.add_run("I.Tojmamatov")
set_font(run2, size=12)

p = doc.add_paragraph()
pf = p.paragraph_format
pf.line_spacing = 1.5
run1 = p.add_run("Universitet: ")
set_font(run1, bold=True, size=12)
run2 = p.add_run("Farg'ona Davlat Universiteti, Fizika-Matematika fakulteti")
set_font(run2, size=12)

p = doc.add_paragraph()
pf = p.paragraph_format
pf.line_spacing = 1.5
run1 = p.add_run("Fan: ")
set_font(run1, bold=True, size=12)
run2 = p.add_run("Web texnologiyalar")
set_font(run2, size=12)

p = doc.add_paragraph()
pf = p.paragraph_format
pf.line_spacing = 1.5
pf.space_before = Pt(12)
run = p.add_run("Farg'ona — 2025")
set_font(run, size=12, italic=True, color=RGBColor(0x77, 0x77, 0x77))


# Save
doc.save(OUTPUT)
print(f'README.docx yaratildi: {OUTPUT}')
print(f'Hajm: {os.path.getsize(OUTPUT) / 1024:.1f} KB')
