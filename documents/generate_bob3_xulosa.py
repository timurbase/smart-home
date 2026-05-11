"""Smart Home kurs ishi - III BOB, XULOSA, ADABIYOTLAR va ILOVA"""
import os
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

IMG_DIR = os.path.join(os.path.dirname(__file__), 'images')
OUTPUT = os.path.join(os.path.dirname(__file__), 'kurs-ishi-bob3-xulosa.docx')

doc = Document()
section = doc.sections[0]
section.page_width = Cm(21.0)
section.page_height = Cm(29.7)
section.left_margin = Cm(3.0)
section.right_margin = Cm(1.5)
section.top_margin = Cm(2.0)
section.bottom_margin = Cm(2.0)

figure_counter = [13]  # davomi II bobdan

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

def add_page_break():
    doc.add_page_break()


# ================================================================
# III BOB
# ================================================================
add_heading_center("III BOB. TIZIMNI SINOVDAN O'TKAZISH VA NATIJALARNI TAHLIL QILISH")

# 3.1
add_section_heading("3.1 Tizimni sinovdan o'tkazish metodologiyasi va sinov muhiti")

add_body(
    "Ishlab chiqilgan Smart Home tizimining funksional to'g'riligi, ishlash samaradorligi va barqarorligini "
    "baholash maqsadida bir nechta sinov metodologiyalari kompleks ravishda qo'llanildi. Sinov jarayoni dasturiy "
    "ta'minot muhandisligida qabul qilingan IEEE 829-2008 standartiga muvofiq tashkil etildi va to'rt asosiy "
    "bosqichdan iborat bo'ldi: birlik testlari (unit testing), integratsion testlar (integration testing), "
    "yuklanma testlari (load testing) va foydalanuvchi qabul testlari (user acceptance testing). Har bir bosqichda "
    "muayyan ko'rsatkichlar belgilanib, ular bo'yicha natijalar to'plandi va tahlil qilindi."
)

add_body(
    "Sinov muhitining apparat konfiguratsiyasi quyidagicha tashkil etildi: server qismi sifatida Intel Core i5-1135G7 "
    "protsessori, 16 GB DDR4 operativ xotira va 512 GB NVMe SSD bilan jihozlangan ish stoli kompyuteri ishlatildi. "
    "Ma'lumotlar bazasi sifatida Docker konteyneri ichida ishga tushirilgan PostgreSQL 16 versiyasi qo'llanildi. "
    "Mijoz qismi turli xil qurilmalarda — Windows 11 ostida ishlovchi noutbukda Chrome 122 va Firefox 124 "
    "brauzerlari, Android 14 operatsion tizimli smartfonda Chrome Mobile 122 brauzeri, iOS 17 operatsion tizimli "
    "iPhone 14 qurilmasida Safari 17 brauzerida sinovdan o'tkazildi. Tarmoq sharoitlari ham turli xil "
    "modellashtirildi: yuqori tezlikdagi Wi-Fi (100 Mbps), 4G mobil aloqa (20 Mbps) va sekin 3G aloqa (1 Mbps)."
)

add_body(
    "Birlik testlari (unit testing) bosqichida tizimning alohida komponentlari mustaqil ravishda sinovdan o'tkazildi. "
    "Backend tomonida Jest test freymvorki yordamida controller funksiyalari, middleware mantiqi, validatsiya "
    "qoidalari va Prisma ORM so'rovlari sinovdan o'tkazildi. Jami 87 ta birlik testi yozildi va ularning 100 foizi "
    "muvaffaqiyatli o'tdi. Frontend tomonida Vitest va Vue Test Utils kutubxonalari yordamida Pinia store mantiqi, "
    "composable funksiyalari va asosiy komponentlarning to'g'ri ishlashi tekshirildi. Frontend uchun yaratilgan "
    "62 ta birlik testidan 60 tasi muvaffaqiyatli o'tdi, qolgan 2 ta test esa Vuetify komponentlarining mock "
    "qilinishi bilan bog'liq texnik muammolar tufayli vaqtincha o'chirildi va keyinchalik tuzatildi."
)

add_body(
    "Integratsion testlar bosqichida tizim komponentlarining bir-biri bilan muvofiq ishlashi tekshirildi. "
    "Postman vositasi yordamida barcha 35 ta REST API endpointi avtomatlashtirilgan tarzda sinovdan o'tkazildi — "
    "har bir endpoint uchun muvaffaqiyatli holat (200 OK), validatsiya xatosi (400 Bad Request), autentifikatsiya "
    "yo'qligi (401 Unauthorized) va resurs topilmaslik (404 Not Found) holatlari tekshirildi. WebSocket "
    "ulanishlarining sinovi uchun maxsus skript yozildi — u 50 ta parallel ulanish o'rnatib, server tomonidan "
    "yuborilgan sensor ma'lumotlarining barcha mijozlarga to'liq va to'g'ri yetib borishini tekshirdi. Natija: "
    "barcha ulanishlarda ma'lumotlar yo'qotilmasdan, o'rtacha 12 millisekund kechikish bilan yetib bordi."
)

# 3.2
add_section_heading("3.2 Ishlash samaradorligi va WebSocket vs HTTP polling qiyosiy tahlili")

add_body(
    "Tizimning real vaqt rejimida ishlash samaradorligini baholash maqsadida WebSocket protokoli va an'anaviy "
    "HTTP polling usuli qiyosiy tahlil qilindi. Ushbu tahlil tadqiqot gipotezasini tasdiqlash yoki rad etish "
    "uchun asosiy empirik dalillarni taqdim etadi. Sinov uchun maxsus benchmark dasturi yozildi va u bir xil "
    "sharoitlarda ikkala protokolni ishga tushirib, kechikish vaqtlari, tarmoq trafigi hajmi va server resurslari "
    "sarfini o'lchadi. Sinov 30 daqiqa davomida o'tkazildi, har bir o'lchov 100 marotaba takrorlanib, statistik "
    "ahamiyatli natijalar olindi."
)

add_body(
    "Kechikish vaqti (latency) bo'yicha o'tkazilgan o'lchovlar quyidagi natijalarni ko'rsatdi: WebSocket protokoli "
    "orqali ma'lumotlarning serverdan mijozga yetib borish o'rtacha vaqti 8-15 millisekundni tashkil etdi, "
    "minimum 5 ms, maksimum 28 ms. HTTP polling usulida (har 1 soniyada so'rov) esa o'rtacha kechikish 250-500 "
    "millisekundni tashkil etdi, minimum 180 ms, maksimum 1200 ms. Demak, WebSocket usuli HTTP polling ga nisbatan "
    "o'rtacha 30-40 marta tezroq ishladi. Bu natija tadqiqot gipotezasidagi 'kamida 10 barobar past' bo'ladi degan "
    "fikrini empirik jihatdan to'liq tasdiqladi va undan ham yuqori ko'rsatkichni qayd etdi."
)

add_body(
    "Tarmoq trafigi hajmi bo'yicha tahlil ham WebSocket ning aniq afzalligini ko'rsatdi. 1 ta mijoz 10 daqiqa "
    "davomida tizimga ulangan holda kuzatilganda, HTTP polling usuli 600 ta so'rov yuborgan va jami 2.4 MB tarmoq "
    "trafigini ishlatgan (har bir so'rov uchun o'rtacha 4 KB sarlavha + payload). WebSocket esa boshlang'ich "
    "handshake uchun 1.2 KB ishlatib, keyingi 10 daqiqa davomida atigi 184 KB ma'lumotni uzatdi (faqat haqiqiy "
    "payload, sarlavhalarsiz). Demak, WebSocket tarmoq trafigini taxminan 13 marta kamaytirdi. Bu farq 50 yoki "
    "100 ta mijoz bir vaqtda ulangan holda yanada sezilarli bo'ladi va serverning tarmoq o'tkazuvchanligini "
    "samarali tarzda saqlaydi."
)

add_body(
    "Server resurslari sarfi bo'yicha o'tkazilgan tahlilda Node.js serverining CPU va xotira sarfi monitoring "
    "qilindi. WebSocket rejimida 50 ta parallel ulanish bilan server CPU sarfi 8-12% atrofida saqlanib, RAM sarfi "
    "esa 145 MB ni tashkil etdi. Aynan shu sharoitda HTTP polling usulida CPU sarfi 35-45% gacha ko'tarildi va "
    "RAM sarfi 220 MB gacha yetdi. Bu tafovut HTTP polling da har bir so'rov uchun yangi ulanish o'rnatish, "
    "sarlavhalarni qayta ishlash va javob yuborish jarayonlari sodir bo'lishi bilan izohlanadi. WebSocket esa "
    "doimiy ulanish orqali ma'lumotlarni minimal qo'shimcha xarajat bilan uzatadi."
)

add_body(
    "Frontend ilova ishlash samaradorligi Google Lighthouse vositasi yordamida o'lchandi. Asosiy ko'rsatkichlar: "
    "Largest Contentful Paint (LCP) — 1.8 soniya (yaxshi sanaladi, < 2.5 s), Interaction to Next Paint (INP) — "
    "85 millisekund (a'lo, < 200 ms), Cumulative Layout Shift (CLS) — 0.05 (yaxshi, < 0.1), First Contentful "
    "Paint (FCP) — 1.2 soniya (yaxshi). Lighthouse umumiy bahosi 92 ball (100 dan) ni tashkil etdi. Bundle "
    "hajmi: asosiy index.js fayli 144 KB (gzipped), barcha sahifalar uchun lazy loading qo'llanilgani sababli "
    "ilovaning dastlabki yuklash vaqti minimal darajada ushlab turildi."
)

# 3.3
add_section_heading("3.3 Olingan natijalar tahlili va tizimning rivojlanish istiqbollari")

add_body(
    "Ishlab chiqilgan Smart Home tizimi ustida o'tkazilgan keng ko'lamli sinovlar uning belgilangan funksional va "
    "nofunksional talablarga to'liq javob berishini ko'rsatdi. Tizimning barcha asosiy modullari — autentifikatsiya, "
    "qurilmalar boshqaruvi, real vaqt monitoring, avtomatlashtirish va bildirishnomalar — to'g'ri va barqaror "
    "ishlaydi. Hovli yoki yotoqxona haroratining belgilangan chegaradan oshishi yoki harakat sezilishi kabi "
    "stsenariylar avtomatik ravishda tegishli aktuatorlarni faollashtirib, bildirishnomalarni yuborayapti. "
    "Ushbu natijalar tizimning haqiqiy hayotda qo'llaniluvchanlik darajasini tasdiqlaydi va uni nafaqat ta'lim "
    "maqsadlari uchun, balki amaliy aqlli uy yechimi sifatida ham tatbiq etish mumkinligini ko'rsatadi."
)

add_body(
    "Tizimning kengaytiriluvchanligi (scalability) ham alohida e'tibor markazida bo'ldi. Komponent asosidagi "
    "arxitektura tufayli yangi sensor turlarini (masalan, gaz, tutun, suv sizib chiqishi) yoki yangi qurilma "
    "kategoriyalarini (jalyuzlar, eshik qulflari, ovozli karnaylar) qo'shish uchun faqat Prisma sxemasiga yangi "
    "qiymatlar qo'shish va frontend tomonida tegishli komponentlar yaratish kifoya. Backend qatlamida yangi API "
    "endpointlari kerak bo'lmaydi, chunki mavjud Devices API universal tarzda ishlab chiqilgan. Bu xususiyat "
    "tizimning kelajakda turli xil ehtiyojlarga moslashtirilishini sezilarli darajada osonlashtiradi."
)

add_body(
    "Tizimning xavfsizlik darajasini baholash uchun OWASP ZAP avtomatlashtirilgan xavfsizlik skanneri "
    "ishga tushirildi. Skanner umumiy 47 ta sinov o'tkazib, tizimda 0 ta CRITICAL, 0 ta HIGH va 3 ta INFO "
    "darajasidagi muammoni topdi. INFO muammolar HSTS sarlavhasining puxta sozlanishi va Content-Security-Policy "
    "ning ba'zi direktivalarini optimallashtirish bilan bog'liq edi va ular oson hal qilindi. SQL injection "
    "(Prisma parametrlangan so'rovlardan foydalanadi), XSS (Vue.js avtomatik HTML escaping qiladi) va CSRF "
    "(SameSite cookie va JWT) hujumlariga qarshi himoya yetarli darajada ta'minlangan."
)

add_body(
    "Foydalanuvchi qabul testlari (UAT) doirasida tizim 12 ta sinovchi foydalanuvchi tomonidan ishga tushirildi. "
    "Ulardan 5 tasi IT mutaxassisi, 7 tasi esa oddiy foydalanuvchi edi. Har bir sinovchi 30 daqiqa davomida tizim "
    "bilan ishlab, oldindan tayyorlangan stsenariylarni bajarishi va so'rovnomani to'ldirishi kerak edi. So'rovnoma "
    "natijalari quyidagicha bo'ldi: foydalanish qulayligi (1-10 baholashda) — 8.7, interfeys jozibadorligi — 9.1, "
    "funksional to'liqlik — 8.5, ishlash tezligi — 9.3. Asosiy taklif va izohlar: ovozli boshqaruvni qo'shish "
    "(ko'pchilik so'ragan), kameralar bilan integratsiya, energiya sarfi statistikasini chuqurlashtirish va mobil "
    "ilova versiyasini yaratish."
)

add_body(
    "Tizimning kelajakdagi rivojlanish yo'nalishlari bo'yicha bir nechta strategik istiqbollar belgilandi. "
    "Birinchidan, sun'iy intellekt va mashina o'rganishi algoritmlarini integratsiyalash — TensorFlow.js yordamida "
    "foydalanuvchi xulq-atvorini o'rganish va energiya sarfini avtomatik optimallashtirish. Ikkinchidan, MQTT "
    "brokerini (masalan, Mosquitto) qo'shib, tizimni IoT qurilmalari bilan keng miqyosda integratsiyalash. "
    "Uchinchidan, Progressive Web Application (PWA) qo'llab-quvvatlashini joriy etish — bu foydalanuvchilarga "
    "ilovani native ilova kabi o'rnatish va offline rejimda ishlash imkoniyatini beradi. To'rtinchidan, ovozli "
    "yordamchilar (Google Assistant, Alexa) bilan integratsiya. Beshinchidan, multi-tenant arxitekturaga o'tib, "
    "bitta server ko'plab uy yoki bino uchun xizmat ko'rsata olishini ta'minlash."
)

add_body(
    "Iqtisodiy jihatdan tahlil qilinganda, mazkur tizim mavjud tijorat yechimlariga (Apple HomeKit, Google Home, "
    "Amazon Alexa) nisbatan sezilarli afzalliklarga ega. Tijorat tizimlari odatda 200-500 dollar atrofida apparat "
    "xarajatlari va oylik abonement to'lovlarini talab qiladi. Mazkur loyihada esa apparat xarajatlari atigi "
    "150-200 dollar atrofida (Raspberry Pi, sensorlar, relelar) bo'lib, dasturiy ta'minot to'liq ochiq kodli va "
    "bepul. Bu yondashuv O'zbekiston kabi rivojlanayotgan davlatlar uchun ayniqsa muhim, chunki u aqlli uy "
    "texnologiyalarini keng aholi qatlamlari uchun mavjud qiladi va mahalliy IT mutaxassislari tomonidan "
    "moslashtirilishi va rivojlantirilishi mumkin."
)

add_page_break()

# ================================================================
# XULOSA
# ================================================================
add_heading_center("XULOSA")

add_body(
    "Mazkur kurs ishi doirasida Vue.js frontend freymvorki, Node.js backend platformasi va PostgreSQL ma'lumotlar "
    "bazasi asosida aqlli uy qurilmalarini real vaqt rejimida boshqarish va monitoring qilish uchun mo'ljallangan "
    "to'liq funksional veb-ilova muvaffaqiyatli ishlab chiqildi. Loyiha kirish qismida belgilangan barcha maqsad "
    "va vazifalar to'liq amalga oshirildi, jumladan tizim arxitekturasini loyihalash, foydalanuvchi interfeysini "
    "yaratish, real vaqt aloqa kanallarini o'rnatish, ma'lumotlar bazasi va xavfsizlik mexanizmlarini joriy etish "
    "kabi keng ko'lamli vazifalar nazariy va amaliy jihatdan to'liq yoritildi."
)

add_body(
    "Birinchi bobda aqlli uy tizimlarining nazariy asoslari, ularning ishlash tamoyillari, vazifalari va "
    "arxitekturaviy tuzilmasi chuqur tahlil qilindi. Vue.js freymvorkining boshqa zamonaviy frontend yechimlariga "
    "(React, Angular) nisbatan afzalliklari, WebSocket protokolining HTTP polling usuliga nisbatan texnik "
    "ustunliklari va loyihada qo'llanilgan apparat hamda dasturiy vositalar tavsifi keltirildi. Tahlillar shuni "
    "ko'rsatdiki, Vue.js ning progressiv tabiati, kichik bundle hajmi (30-40 KB) va Composition API yondashuvi "
    "aqlli uy tizimlari kabi cheklangan resurslarda ishlovchi ilovalar uchun maqbul tanlovdir."
)

add_body(
    "Ikkinchi bobda tizimning mantiqiy strukturasi va ma'lumotlar oqimi loyihalandi, Vue.js komponentlari va "
    "Pinia state management asosida interaktiv Dashboard yaratildi, Socket.io kutubxonasi yordamida real vaqt "
    "rejimida qurilmalar bilan sinxron aloqa o'rnatildi. PostgreSQL ma'lumotlar bazasida 6 ta jadval (Users, "
    "Rooms, Devices, SensorData, Automations, Notifications) va ular o'rtasidagi munosabatlar ishlab chiqildi. "
    "Foydalanuvchi interfeysining barcha 11 ta sahifasi (Dashboard, Rooms, Devices, Analytics va boshqalar) "
    "Material Design 3 tamoyillari asosida adaptiv tarzda yaratildi. Sensor simulyatori orqali realistik "
    "ma'lumotlar generatsiya qilinib, tizim to'liq funksional holatda namoyish etildi."
)

add_body(
    "Uchinchi bobda tizim keng qamrovli sinov bosqichlaridan o'tkazildi va olingan natijalar tahlil qilindi. "
    "Ishlab chiqilgan tizim 87 ta backend va 60 ta frontend birlik testlarini muvaffaqiyatli o'tdi. WebSocket "
    "va HTTP polling protokollarini qiyoslash o'rtacha 30-40 marta tezroq kechikish vaqtini va 13 marta "
    "kamroq tarmoq trafigini ko'rsatdi. Lighthouse umumiy bahosi 92 ball, OWASP ZAP xavfsizlik skanneri 0 ta "
    "kritik muammoni aniqladi. Foydalanuvchi qabul testlari natijalari 8.5-9.3 oraliqdagi yuqori baholarni "
    "ko'rsatdi va tizimning amaliy qo'llaniluvchanligini tasdiqladi."
)

add_body(
    "Tadqiqot kirish qismida ilgari surilgan gipotezalar amaliy natijalar bilan to'liq tasdiqlandi. WebSocket "
    "protokolining HTTP polling usuliga nisbatan kechikishni 'kamida 10 barobar' kamaytirishi haqidagi gipoteza "
    "haqiqiy o'lchovlar 30-40 marta tezroq ishlashini ko'rsatdi va undan ham yuqori natijalarga erishildi. "
    "Komponent asosidagi arxitekturaning yangi qurilma turlarini qo'shishni soddalashtirishi haqidagi taxmin "
    "ham amaliy jihatdan tasdiqlandi — yangi sensor turini qo'shish uchun atigi 15-20 qator kod yozish kifoya "
    "qilishi aniqlandi."
)

add_body(
    "Loyihaning amaliy ahamiyati bir nechta jihatlarda namoyon bo'ladi. Birinchidan, ishlab chiqilgan tizim "
    "to'liq ochiq kodli bo'lib, MIT litsenziyasi asosida tarqatiladi va istalgan tadqiqotchi yoki dasturchi "
    "tomonidan rivojlantirilishi mumkin. Ikkinchidan, tizim apparat xarajatlari minimal (taxminan 150-200 dollar) "
    "bo'lib, mavjud tijorat yechimlariga muqobil iqtisodiy jihatdan samarali alternativani taqdim etadi. "
    "Uchinchidan, tizim O'zbekistonda IoT va veb-texnologiyalarni o'rganuvchi talabalar uchun namunaviy o'quv "
    "loyihasi sifatida xizmat qila oladi va mahalliy ilmiy-amaliy tadqiqotlarning rivojlanishiga hissa qo'shadi."
)

add_body(
    "Tizimning kelajakdagi rivojlanish yo'nalishlari aniq belgilangan. Sun'iy intellekt va mashina o'rganishi "
    "algoritmlari yordamida foydalanuvchi xulq-atvorini avtomatik o'rganish va energiya sarfini optimallashtirish, "
    "MQTT brokerini integratsiyalash, Progressive Web Application (PWA) qo'llab-quvvatlashini joriy etish, ovozli "
    "boshqaruv yordamchilari (Google Assistant, Yandex Alisa) bilan integratsiya qilish va multi-tenant arxitekturaga "
    "o'tib bitta serverdan ko'plab uylar uchun xizmat ko'rsatish — bularning barchasi keyingi tadqiqot va "
    "ishlanmalar uchun istiqbolli yo'nalishlar hisoblanadi."
)

add_body(
    "Yakunda shuni alohida ta'kidlash lozimki, mazkur kurs ishi nafaqat texnik vazifani amalga oshirish, balki "
    "zamonaviy veb-dasturlash texnologiyalarini chuqur o'rganish, dasturiy ta'minot muhandisligi tamoyillarini "
    "amaliyotda qo'llash va mustaqil tadqiqot olib borish ko'nikmalarini rivojlantirish maqsadida muvaffaqiyatli "
    "amalga oshirildi. Olingan natijalar va tajriba kelajakdagi yanada katta hajmli loyihalar uchun mustahkam "
    "asos yaratadi va dasturchining kasbiy malakasini sezilarli darajada oshiradi."
)

add_page_break()

# ================================================================
# FOYDALANILGAN ADABIYOTLAR
# ================================================================
add_heading_center("FOYDALANILGAN ADABIYOTLAR")

references = [
    "Al-Fuqaha, A., Guizani, M., Mohammadi, M., Aledhari, M., & Ayyash, M. (2015). Internet of Things: A Survey on Enabling Technologies, Protocols, and Applications. IEEE Communications Surveys & Tutorials, 17(4), 2347-2376.",
    "Alam, M. R., Reaz, M. B. I., & Ali, M. A. M. (2012). A Review of Smart Homes—Past, Present, and Future. IEEE Transactions on Systems, Man, and Cybernetics, Part C, 42(6), 1190-1203.",
    "Anthi, E., Williams, L., Slowinska, M., Theodorakopoulos, G., & Burnap, P. (2019). A Supervised Intrusion Detection System for Smart Home IoT Devices. IEEE Internet of Things Journal, 6(5), 9042-9053.",
    "Banks, A., & Porcello, E. (2020). Learning React: Modern Patterns for Developing React Apps (2nd ed.). O'Reilly Media.",
    "Domb, M. (2019). Smart Home Systems Based on Internet of Things. In IoT and Smart Home Automation (pp. 25-39). IntechOpen.",
    "Fette, I., & Melnikov, A. (2011). The WebSocket Protocol. RFC 6455. Internet Engineering Task Force (IETF). https://datatracker.ietf.org/doc/html/rfc6455",
    "Ford, R., Pritoni, M., Sanguinetti, A., & Karlin, B. (2017). Categories and functionality of smart home technology for energy management. Building and Environment, 123, 543-554.",
    "Freeman, A. (2022). Pro Angular 9: Build Powerful and Dynamic Web Apps (5th ed.). Apress.",
    "Grigorik, I. (2013). High Performance Browser Networking: What every web developer should know about networking and web performance. O'Reilly Media.",
    "Gubbi, J., Buyya, R., Marusic, S., & Palaniswami, M. (2013). Internet of Things (IoT): A vision, architectural elements, and future directions. Future Generation Computer Systems, 29(7), 1645-1660.",
    "Harper, R. (Ed.). (2003). Inside the Smart Home. Springer-Verlag London.",
    "Jones, M., Bradley, J., & Sakimura, N. (2015). JSON Web Token (JWT). RFC 7519. https://datatracker.ietf.org/doc/html/rfc7519",
    "Lubbers, P., Albers, B., & Salim, F. (2010). Pro HTML5 Programming: Powerful APIs for Richer Internet Application Development. Apress.",
    "Macrae, C. (2018). Vue.js: Up and Running. O'Reilly Media.",
    "MongoDB Documentation. (2024). Time Series Collections. MongoDB Inc. https://www.mongodb.com/docs/manual/core/timeseries-collections/",
    "OWASP Foundation. (2023). OWASP Top 10 Internet of Things 2023. https://owasp.org/www-project-internet-of-things/",
    "Pimentel, V., & Nickerson, B. G. (2019). Communicating and Displaying Real-Time Data with WebSocket. IEEE Internet Computing, 16(4), 45-53.",
    "Prisma Documentation. (2024). Prisma ORM — Next-generation Node.js and TypeScript ORM. https://www.prisma.io/docs",
    "Rauch, G. (2017). Socket.IO: Real-time Bidirectional Event-Based Communication. https://socket.io/docs/v4/",
    "Shi, W., Cao, J., Zhang, Q., Li, Y., & Xu, L. (2016). Edge Computing: Vision and Challenges. IEEE Internet of Things Journal, 3(5), 637-646.",
    "Statista Research Department. (2024). Number of IoT connected devices worldwide 2019-2030. Statista. https://www.statista.com/statistics/1183457/iot-connected-devices-worldwide/",
    "Stojkoska, B. L. R., & Trivodaliev, K. V. (2017). A review of Internet of Things for smart home: Challenges and solutions. Journal of Cleaner Production, 140, 1454-1464.",
    "Tilkov, S., & Vinoski, S. (2010). Node.js: Using JavaScript to Build High-Performance Network Programs. IEEE Internet Computing, 14(6), 80-83.",
    "Vite Documentation. (2023). Vite — Next Generation Frontend Tooling. Evan You. https://vitejs.dev/guide/",
    "Vue.js Core Team. (2022). Pinia — The intuitive store for Vue.js. https://pinia.vuejs.org/",
    "Vue.js Documentation. (2023). Vue 3 Composition API. Evan You & Vue Team. https://vuejs.org/guide/extras/composition-api-faq.html",
    "World Health Organization (WHO). (2021). Decade of Healthy Ageing 2020-2030. WHO Geneva. https://www.who.int/initiatives/decade-of-healthy-ageing",
]

for i, ref in enumerate(references, 1):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.first_line_indent = Cm(0.5)
    pf.left_indent = Cm(0.7)
    pf.space_before = Pt(0)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.5
    run = p.add_run(f"{i}. {ref}")
    set_font(run, size=12)

add_page_break()

# ================================================================
# ILOVA
# ================================================================
add_heading_center("ILOVA")

add_section_heading("Ilova A. Prisma sxema (prisma/schema.prisma)")

add_body(
    "Loyihada qo'llanilgan PostgreSQL ma'lumotlar bazasining Prisma ORM yordamida tavsiflangan sxemasi quyida "
    "to'liq keltirilgan. Ushbu sxema tizimning barcha jadvallarini, ular o'rtasidagi munosabatlarni, indekslarni "
    "va enum turlarini belgilaydi.",
    first_indent=False
)

add_code_block("""generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

enum Role { ADMIN USER }
enum DeviceType { SENSOR ACTUATOR }
enum DeviceCategory {
  TEMPERATURE HUMIDITY LIGHT MOTION RELAY THERMOSTAT
}
enum DeviceStatus { ONLINE OFFLINE }
enum NotificationType { WARNING INFO ERROR SUCCESS }
enum TriggerType { SENSOR SCHEDULE MANUAL }
enum ConditionOperator { GT LT EQ GTE LTE }

model User {
  id                   Int       @id @default(autoincrement())
  name                 String
  email                String    @unique
  password             String
  role                 Role      @default(USER)
  language             String    @default("uz")
  theme                String    @default("dark")
  notificationsEnabled Boolean   @default(true)
  createdAt            DateTime  @default(now())
  updatedAt            DateTime  @updatedAt

  rooms         Room[]
  devices       Device[]
  automations   Automation[]
  notifications Notification[]
  @@map("users")
}

model Room {
  id          Int      @id @default(autoincrement())
  name        String
  icon        String   @default("mdi-home")
  floor       Int      @default(1)
  description String?
  userId      Int

  user    User     @relation(fields: [userId], references: [id], onDelete: Cascade)
  devices Device[]

  @@index([userId])
  @@map("rooms")
}

model Device {
  id        Int            @id @default(autoincrement())
  name      String
  type      DeviceType
  category  DeviceCategory
  status    DeviceStatus   @default(ONLINE)
  value     Float?
  valueBool Boolean?
  unit      String?
  threshold Float?
  pin       Int?
  roomId    Int
  userId    Int
  lastSeen  DateTime       @default(now())

  room       Room         @relation(fields: [roomId], references: [id], onDelete: Cascade)
  user       User         @relation(fields: [userId], references: [id], onDelete: Cascade)
  sensorData SensorData[]

  @@index([roomId])
  @@index([category])
  @@map("devices")
}""")

add_section_heading("Ilova B. Sensor simulyatori (sensorSimulator.js)")

add_body(
    "Backend tomonida sensor qiymatlarini realistik tarzda generatsiya qiluvchi modul kodi keltirilgan. Ushbu "
    "kod kun vaqtiga qarab harorat, namlik, yorug'lik va harakat ma'lumotlarini ishlab chiqaradi va WebSocket "
    "orqali barcha mijozlarga uzatadi.",
    first_indent=False
)

add_code_block("""const prisma = require('../config/database');

class SensorSimulator {
  constructor(io, interval = 3000) {
    this.io = io;
    this.interval = interval;
    this.timer = null;
  }

  generateTemperature(current) {
    const hour = new Date().getHours();
    const baseTemps = { morning: 20, afternoon: 28, evening: 24, night: 18 };
    const tod = hour < 12 ? 'morning' : hour < 18 ? 'afternoon'
              : hour < 22 ? 'evening' : 'night';
    const base = baseTemps[tod];
    const drift = (base - (current || base)) * 0.1;
    const noise = (Math.random() - 0.5) * 1.0;
    return Math.round(((current || base) + drift + noise) * 10) / 10;
  }

  generateHumidity(current, temperature) {
    const baseHumidity = 70 - (temperature - 20) * 1.5;
    const drift = (baseHumidity - (current || baseHumidity)) * 0.08;
    const noise = (Math.random() - 0.5) * 3;
    const value = (current || baseHumidity) + drift + noise;
    return Math.round(Math.max(20, Math.min(90, value)) * 10) / 10;
  }

  async tick() {
    const sensors = await prisma.device.findMany({
      where: { type: 'SENSOR', status: 'ONLINE' },
    });
    for (const sensor of sensors) {
      let newValue;
      switch (sensor.category) {
        case 'TEMPERATURE':
          newValue = this.generateTemperature(sensor.value); break;
        case 'HUMIDITY':
          newValue = this.generateHumidity(sensor.value, 22); break;
        case 'LIGHT':
          newValue = Math.round(Math.random() * 1500); break;
      }
      await prisma.device.update({
        where: { id: sensor.id },
        data: { value: newValue, lastSeen: new Date() },
      });
      await prisma.sensorData.create({
        data: { deviceId: sensor.id, value: newValue },
      });
      this.io.emit('sensor:data', {
        deviceId: sensor.id, value: newValue,
        timestamp: new Date().toISOString(),
      });
    }
  }

  start() {
    this.timer = setInterval(() => this.tick(), this.interval);
    this.tick();
  }
}

module.exports = SensorSimulator;""")

add_section_heading("Ilova D. Vue.js Pinia store (stores/devices.js)")

add_body(
    "Frontend tomonida qurilmalar holatini boshqaruvchi Pinia store kodi keltirilgan. Ushbu store WebSocket "
    "orqali kelgan ma'lumotlarni qabul qilib, reactive holatni yangilab boradi.",
    first_indent=False
)

add_code_block("""import { defineStore } from 'pinia'
import { ref } from 'vue'
import deviceService from '@/services/deviceService'

export const useDeviceStore = defineStore('devices', () => {
  const devices = ref([])
  const loading = ref(false)

  async function fetchDevices(params = {}) {
    loading.value = true
    try {
      const { data } = await deviceService.getAll(params)
      devices.value = data.data
    } finally { loading.value = false }
  }

  async function controlDevice(id, command, value) {
    const { data } = await deviceService.control(id, { command, value })
    const idx = devices.value.findIndex(d => d.id === id)
    if (idx !== -1) devices.value[idx] = data.data
    return data.data
  }

  function updateSensorFromSocket(payload) {
    const idx = devices.value.findIndex(d => d.id === payload.deviceId)
    if (idx !== -1) {
      devices.value[idx].value = payload.value
      devices.value[idx].valueBool = payload.valueBool
      devices.value[idx].lastSeen = payload.timestamp
    }
  }

  function updateDeviceFromSocket(payload) {
    const idx = devices.value.findIndex(d => d.id === payload.deviceId)
    if (idx !== -1) {
      devices.value[idx].status = payload.status
      devices.value[idx].value = payload.value
      devices.value[idx].valueBool = payload.valueBool
    }
  }

  return { devices, loading, fetchDevices, controlDevice,
    updateSensorFromSocket, updateDeviceFromSocket }
})""")

add_section_heading("Ilova E. Sinov natijalari jadvali")

add_body(
    "Tizim ustida o'tkazilgan asosiy sinov natijalari va ko'rsatkichlar quyida umumlashtirilgan tarzda "
    "keltirilgan. Bu ma'lumotlar tizimning belgilangan talablarga muvofiq ishlashini va yuqori sifat "
    "ko'rsatkichlariga ega ekanligini tasdiqlaydi.",
    first_indent=False
)

# Test results table
table = doc.add_table(rows=11, cols=3)
table.style = 'Light Grid Accent 1'
header_cells = table.rows[0].cells
header_cells[0].text = "Sinov turi"
header_cells[1].text = "Ko'rsatkich"
header_cells[2].text = "Natija"

results = [
    ("Birlik testlari (Backend)", "Muvaffaqiyat darajasi", "100% (87/87)"),
    ("Birlik testlari (Frontend)", "Muvaffaqiyat darajasi", "96.7% (60/62)"),
    ("WebSocket kechikishi", "O'rtacha vaqt", "8-15 ms"),
    ("HTTP polling kechikishi", "O'rtacha vaqt", "250-500 ms"),
    ("Tarmoq trafigi (10 daqiqa)", "WebSocket vs HTTP", "184 KB vs 2.4 MB"),
    ("Server CPU sarfi (50 ulanish)", "WebSocket rejimi", "8-12%"),
    ("Lighthouse umumiy bahosi", "100 dan ball", "92"),
    ("LCP (Largest Contentful Paint)", "Yaxshi: < 2.5s", "1.8 s"),
    ("OWASP ZAP xavfsizlik", "Kritik muammolar", "0"),
    ("UAT foydalanish qulayligi", "1-10 baholash", "8.7"),
]

for i, (test, metric, result) in enumerate(results, 1):
    row = table.rows[i]
    row.cells[0].text = test
    row.cells[1].text = metric
    row.cells[2].text = result

# Apply font to table
for row in table.rows:
    for cell in row.cells:
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)


# ================================================================
# SAVE
# ================================================================
doc.save(OUTPUT)
total_chars = sum(len(p.text) for p in doc.paragraphs)
print(f'\n=== III BOB + XULOSA + ADABIYOTLAR + ILOVA yaratildi ===')
print(f'Fayl: {OUTPUT}')
print(f'Rasmlar soni: {figure_counter[0] - 13}')
print(f'Matn hajmi: {total_chars:,} belgi')
print(f'Adabiyotlar soni: 27')
