"""Smart Home loyihasi uchun screenshot va diagrammalar yaratish"""
import os
import time
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

IMG_DIR = os.path.join(os.path.dirname(__file__), 'images')
os.makedirs(IMG_DIR, exist_ok=True)

# ============================================================
# 1. PLAYWRIGHT SCREENSHOTS
# ============================================================
def take_screenshots():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={'width': 1400, 'height': 900})
        page = context.new_page()

        # Login page
        page.goto('http://localhost:5173/login')
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(IMG_DIR, 'login.png'))
        print('[OK] login.png')

        # Login
        page.fill('input[type="email"]', 'demo@smarthome.uz')
        page.fill('input[type="password"]', 'demo123')
        page.click('button[type="submit"]')
        page.wait_for_timeout(3000)

        # Dashboard
        page.screenshot(path=os.path.join(IMG_DIR, 'dashboard.png'))
        print('[OK] dashboard.png')

        # Rooms
        page.goto('http://localhost:5173/rooms')
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(IMG_DIR, 'rooms.png'))
        print('[OK] rooms.png')

        # Room detail
        page.goto('http://localhost:5173/rooms/1')
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(IMG_DIR, 'room_detail.png'))
        print('[OK] room_detail.png')

        # Devices
        page.goto('http://localhost:5173/devices')
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(IMG_DIR, 'devices.png'))
        print('[OK] devices.png')

        # Analytics
        page.goto('http://localhost:5173/analytics')
        page.wait_for_timeout(3000)
        page.screenshot(path=os.path.join(IMG_DIR, 'analytics.png'))
        print('[OK] analytics.png')

        # Automations
        page.goto('http://localhost:5173/automations')
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(IMG_DIR, 'automations.png'))
        print('[OK] automations.png')

        # Notifications
        page.goto('http://localhost:5173/notifications')
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(IMG_DIR, 'notifications.png'))
        print('[OK] notifications.png')

        # Settings
        page.goto('http://localhost:5173/settings')
        page.wait_for_timeout(2000)
        page.screenshot(path=os.path.join(IMG_DIR, 'settings.png'))
        print('[OK] settings.png')

        browser.close()
    print(f'\nScreenshots saved to {IMG_DIR}')


# ============================================================
# 2. ARCHITECTURE DIAGRAM
# ============================================================
def create_architecture_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(14, 9))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9)
    ax.axis('off')
    ax.set_facecolor('#fafbfc')
    fig.patch.set_facecolor('#fafbfc')

    def box(x, y, w, h, text, color='#e3f2fd', ec='#1976d2', fs=10, bold=False):
        rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15",
                              facecolor=color, edgecolor=ec, linewidth=1.5)
        ax.add_patch(rect)
        weight = 'bold' if bold else 'normal'
        ax.text(x + w/2, y + h/2, text, ha='center', va='center',
                fontsize=fs, fontweight=weight, color='#1a1a2e')

    def arrow(x1, y1, x2, y2, label='', color='#455a64'):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=color, lw=1.5))
        if label:
            mx, my = (x1+x2)/2, (y1+y2)/2
            ax.text(mx, my + 0.15, label, ha='center', va='bottom', fontsize=7, color='#666', style='italic')

    # Title
    ax.text(7, 8.6, 'Smart Home tizimi arxitekturasi', ha='center', fontsize=14, fontweight='bold', color='#1a1a2e')

    # Frontend layer
    box(0.5, 6.5, 5.5, 1.5, '', '#e8f5e9', '#388e3c')
    ax.text(3.25, 7.7, 'FRONTEND (Vue.js 3 + Vuetify 3)', ha='center', fontsize=10, fontweight='bold', color='#2e7d32')
    ax.text(1.3, 7.0, 'Pages', fontsize=8, color='#555')
    ax.text(2.7, 7.0, 'Pinia', fontsize=8, color='#555')
    ax.text(3.9, 7.0, 'Router', fontsize=8, color='#555')
    ax.text(5.1, 7.0, 'Socket.io', fontsize=8, color='#555')

    # Backend layer
    box(0.5, 3.5, 5.5, 2.3, '', '#e3f2fd', '#1976d2')
    ax.text(3.25, 5.5, 'BACKEND (Node.js + Express.js)', ha='center', fontsize=10, fontweight='bold', color='#1565c0')
    box(0.8, 4.5, 2.2, 0.6, 'REST API', '#bbdefb', '#1976d2', 8)
    box(3.3, 4.5, 2.4, 0.6, 'Socket.io Server', '#bbdefb', '#1976d2', 8)
    box(0.8, 3.7, 1.5, 0.6, 'Auth (JWT)', '#bbdefb', '#1976d2', 8)
    box(2.5, 3.7, 1.6, 0.6, 'Controllers', '#bbdefb', '#1976d2', 8)
    box(4.3, 3.7, 1.5, 0.6, 'Middleware', '#bbdefb', '#1976d2', 8)

    # Database
    box(0.5, 1.5, 2.5, 1.3, '', '#fff3e0', '#ef6c00')
    ax.text(1.75, 2.5, 'PostgreSQL', ha='center', fontsize=10, fontweight='bold', color='#e65100')
    ax.text(1.75, 2.0, 'Prisma ORM', ha='center', fontsize=8, color='#666')

    # Simulator
    box(3.5, 1.5, 2.5, 1.3, '', '#fce4ec', '#c62828')
    ax.text(4.75, 2.5, 'Sensor Simulator', ha='center', fontsize=10, fontweight='bold', color='#b71c1c')
    ax.text(4.75, 2.0, 'DHT22 | BH1750\nHC-SR501 | Relay', ha='center', fontsize=7, color='#666')

    # Right side - Services
    box(7.5, 6.5, 6, 1.5, '', '#f3e5f5', '#7b1fa2')
    ax.text(10.5, 7.7, 'XIZMATLAR (Services)', ha='center', fontsize=10, fontweight='bold', color='#6a1b9a')
    box(7.8, 6.7, 2.5, 0.7, 'Automation Engine', '#e1bee7', '#7b1fa2', 8)
    box(10.5, 6.7, 2.7, 0.7, 'Notification Service', '#e1bee7', '#7b1fa2', 8)

    # Data flow
    box(7.5, 4.0, 6, 2.0, '', '#e0f7fa', '#00838f')
    ax.text(10.5, 5.7, "MA'LUMOTLAR OQIMI", ha='center', fontsize=10, fontweight='bold', color='#006064')
    ax.text(8.2, 5.1, '1. Sensor -> Server (3s interval)', fontsize=8, color='#333', ha='left')
    ax.text(8.2, 4.7, '2. Server -> PostgreSQL (saqlash)', fontsize=8, color='#333', ha='left')
    ax.text(8.2, 4.3, '3. Server -> Client (WebSocket broadcast)', fontsize=8, color='#333', ha='left')

    # Security
    box(7.5, 1.5, 6, 2.0, '', '#efebe9', '#5d4037')
    ax.text(10.5, 3.2, 'XAVFSIZLIK', ha='center', fontsize=10, fontweight='bold', color='#4e342e')
    ax.text(8.2, 2.7, 'JWT autentifikatsiya', fontsize=8, color='#333', ha='left')
    ax.text(8.2, 2.3, 'bcrypt parol heshlash', fontsize=8, color='#333', ha='left')
    ax.text(8.2, 1.9, 'Rate Limiting + Helmet + CORS', fontsize=8, color='#333', ha='left')

    # Arrows
    arrow(3.25, 6.5, 3.25, 5.8, 'HTTP / WSS')
    arrow(1.75, 3.5, 1.75, 2.8, 'Prisma')
    arrow(4.75, 3.5, 4.75, 2.8, 'GPIO sim')
    arrow(6.0, 4.5, 7.5, 4.5, '')
    arrow(6.0, 7.0, 7.5, 7.0, '')

    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, 'architecture.png'), dpi=180, bbox_inches='tight', facecolor='#fafbfc')
    plt.close()
    print('[OK] architecture.png')


# ============================================================
# 3. ER DIAGRAM
# ============================================================
def create_er_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(14, 8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor('#fafbfc')

    def table_box(x, y, w, h, title, fields, color='#1976d2'):
        rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08",
                              facecolor='white', edgecolor=color, linewidth=2)
        ax.add_patch(rect)
        # Title bar
        title_rect = FancyBboxPatch((x, y+h-0.5), w, 0.5, boxstyle="round,pad=0.08",
                                     facecolor=color, edgecolor=color, linewidth=2)
        ax.add_patch(title_rect)
        ax.text(x+w/2, y+h-0.25, title, ha='center', va='center',
                fontsize=10, fontweight='bold', color='white')
        for i, (fname, ftype) in enumerate(fields):
            fy = y + h - 0.8 - i * 0.3
            if fy < y + 0.1:
                break
            prefix = 'PK ' if i == 0 else 'FK ' if 'Id' in fname and fname != 'id' else '   '
            ax.text(x + 0.15, fy, f'{prefix}{fname}', fontsize=7, color='#333',
                    fontweight='bold' if i == 0 else 'normal')
            ax.text(x + w - 0.15, fy, ftype, fontsize=7, color='#888', ha='right')

    def rel_arrow(x1, y1, x2, y2, label=''):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color='#555', lw=1.2,
                                    connectionstyle='arc3,rad=0.1'))
        if label:
            mx, my = (x1+x2)/2, (y1+y2)/2
            ax.text(mx, my+0.15, label, fontsize=6, ha='center', color='#777', style='italic')

    ax.text(7, 7.7, "Smart Home - Ma'lumotlar bazasi ER diagrammasi", ha='center',
            fontsize=13, fontweight='bold', color='#1a1a2e')

    # Users
    table_box(0.3, 4.8, 2.8, 2.5, 'Users', [
        ('id', 'SERIAL PK'), ('name', 'VARCHAR'), ('email', 'VARCHAR UNIQUE'),
        ('password', 'VARCHAR'), ('role', 'ENUM'), ('theme', 'VARCHAR'),
        ('createdAt', 'TIMESTAMP'),
    ], '#1976d2')

    # Rooms
    table_box(4.0, 5.3, 2.8, 2.0, 'Rooms', [
        ('id', 'SERIAL PK'), ('name', 'VARCHAR'), ('icon', 'VARCHAR'),
        ('floor', 'INTEGER'), ('userId', 'FK -> Users'),
    ], '#388e3c')

    # Devices
    table_box(7.8, 4.5, 3.0, 2.8, 'Devices', [
        ('id', 'SERIAL PK'), ('name', 'VARCHAR'), ('type', 'ENUM'),
        ('category', 'ENUM'), ('status', 'ENUM'), ('value', 'FLOAT'),
        ('roomId', 'FK -> Rooms'), ('userId', 'FK -> Users'),
    ], '#ef6c00')

    # SensorData
    table_box(7.8, 1.5, 3.0, 2.2, 'SensorData', [
        ('id', 'SERIAL PK'), ('deviceId', 'FK -> Devices'),
        ('value', 'FLOAT'), ('timestamp', 'TIMESTAMP'),
    ], '#c62828')

    # Automations
    table_box(0.3, 1.0, 3.2, 2.8, 'Automations', [
        ('id', 'SERIAL PK'), ('name', 'VARCHAR'), ('triggerType', 'ENUM'),
        ('triggerDeviceId', 'FK -> Devices'), ('condition', 'ENUM'),
        ('actionDeviceId', 'FK -> Devices'), ('actionCommand', 'VARCHAR'),
        ('userId', 'FK -> Users'),
    ], '#7b1fa2')

    # Notifications
    table_box(4.0, 1.0, 3.0, 2.8, 'Notifications', [
        ('id', 'SERIAL PK'), ('userId', 'FK -> Users'),
        ('title', 'VARCHAR'), ('message', 'TEXT'),
        ('type', 'ENUM'), ('deviceId', 'FK -> Devices'),
        ('isRead', 'BOOLEAN'), ('createdAt', 'TIMESTAMP'),
    ], '#00838f')

    # Relations
    rel_arrow(3.1, 6.0, 4.0, 6.3, '1:N')
    rel_arrow(6.8, 6.0, 7.8, 6.0, '1:N')
    rel_arrow(9.3, 4.5, 9.3, 3.7, '1:N')
    rel_arrow(3.1, 5.5, 7.8, 5.5, '1:N')
    rel_arrow(1.9, 4.8, 1.9, 3.8, '1:N')
    rel_arrow(5.5, 5.3, 5.5, 3.8, '1:N')

    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, 'er_diagram.png'), dpi=180, bbox_inches='tight', facecolor='#fafbfc')
    plt.close()
    print('[OK] er_diagram.png')


# ============================================================
# 4. DATA FLOW DIAGRAM
# ============================================================
def create_dataflow_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(13, 7))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 7)
    ax.axis('off')
    fig.patch.set_facecolor('#fafbfc')

    def proc(x, y, r, text, color='#1976d2'):
        circle = plt.Circle((x, y), r, facecolor=color+'20', edgecolor=color, linewidth=2)
        ax.add_patch(circle)
        ax.text(x, y, text, ha='center', va='center', fontsize=8, fontweight='bold', color=color)

    def store(x, y, w, h, text, color='#ef6c00'):
        ax.plot([x, x+w], [y+h, y+h], color=color, linewidth=2)
        ax.plot([x, x+w], [y, y], color=color, linewidth=2)
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=8, color=color)

    def ext(x, y, w, h, text, color='#388e3c'):
        rect = plt.Rectangle((x, y), w, h, facecolor=color+'15', edgecolor=color, linewidth=2)
        ax.add_patch(rect)
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=9, fontweight='bold', color=color)

    def arrow(x1, y1, x2, y2, label=''):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color='#455a64', lw=1.5))
        mx, my = (x1+x2)/2, (y1+y2)/2
        if label:
            ax.text(mx, my+0.2, label, ha='center', fontsize=7, color='#666', style='italic')

    ax.text(6.5, 6.7, "Smart Home - Ma'lumotlar oqimi diagrammasi", ha='center',
            fontsize=13, fontweight='bold', color='#1a1a2e')

    # External entities
    ext(0.2, 4.5, 2.0, 1.0, 'Foydalanuvchi', '#388e3c')
    ext(0.2, 1.5, 2.0, 1.0, 'Sensorlar\n(Simulyator)', '#c62828')

    # Processes
    proc(4.5, 5.0, 0.7, 'Auth\nTizimi', '#1976d2')
    proc(4.5, 2.0, 0.7, 'Sensor\nData\nCollector', '#c62828')
    proc(7.5, 5.0, 0.7, 'Dashboard\n&\nUI', '#388e3c')
    proc(7.5, 2.0, 0.7, 'Automation\nEngine', '#7b1fa2')
    proc(10.5, 3.5, 0.7, 'WebSocket\nServer', '#ef6c00')

    # Data stores
    store(5.8, 3.3, 2.0, 0.5, 'D1: Users', '#1976d2')
    store(5.8, 0.3, 2.0, 0.5, 'D2: SensorData', '#c62828')
    store(9.0, 0.3, 2.5, 0.5, 'D3: Automations', '#7b1fa2')

    # Arrows
    arrow(2.2, 5.0, 3.8, 5.0, 'Login/Register')
    arrow(5.2, 5.0, 6.8, 5.0, 'JWT Token')
    arrow(2.2, 2.0, 3.8, 2.0, 'Sensor qiymatlari')
    arrow(5.2, 2.0, 6.8, 2.0, 'Tekshirish')
    arrow(4.5, 4.3, 6.0, 3.8, 'Saqlash')
    arrow(4.5, 1.3, 6.0, 0.8, 'Saqlash')
    arrow(8.2, 2.0, 9.0, 0.8, "O'qish")
    arrow(8.2, 5.0, 10.0, 4.2, "Real vaqt data")
    arrow(10.5, 4.2, 8.0, 5.0, '')
    arrow(7.5, 4.3, 7.5, 2.7, 'Trigger')

    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, 'dataflow.png'), dpi=180, bbox_inches='tight', facecolor='#fafbfc')
    plt.close()
    print('[OK] dataflow.png')


# ============================================================
# 5. COMPONENT HIERARCHY
# ============================================================
def create_component_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(14, 8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor('#fafbfc')

    def cbox(x, y, w, h, text, color='#1976d2', fs=8):
        from matplotlib.colors import to_rgba
        fc = to_rgba(color, alpha=0.1)
        rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1",
                              facecolor=fc, edgecolor=color, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=fs, color=color, fontweight='bold')

    def line(x1, y1, x2, y2, color='#888'):
        ax.plot([x1, x2], [y1, y2], color=color, linewidth=1.2)

    ax.text(7, 7.6, 'Vue.js komponentlar iyerarxiyasi', ha='center',
            fontsize=13, fontweight='bold', color='#1a1a2e')

    # App
    cbox(5.5, 6.8, 3, 0.6, 'App.vue', '#333', 10)

    # Layouts
    cbox(2, 5.8, 3.5, 0.6, 'DefaultLayout.vue', '#1976d2', 9)
    cbox(8.5, 5.8, 3.5, 0.6, 'AuthLayout.vue', '#7b1fa2', 9)

    line(7, 6.8, 3.75, 6.4)
    line(7, 6.8, 10.25, 6.4)

    # Pages from DefaultLayout
    pages = ['Dashboard', 'Rooms', 'Devices', 'Analytics', 'Automations', 'Notifications', 'Settings']
    for i, name in enumerate(pages):
        x = 0.3 + i * 1.9
        cbox(x, 4.5, 1.7, 0.6, f'{name}\nPage', '#388e3c', 7)
        line(3.75, 5.8, x+0.85, 5.1)

    # Auth pages
    cbox(8.5, 4.5, 1.5, 0.6, 'Login\nPage', '#c62828', 7)
    cbox(10.5, 4.5, 1.5, 0.6, 'Register\nPage', '#c62828', 7)
    line(10.25, 5.8, 9.25, 5.1)
    line(10.25, 5.8, 11.25, 5.1)

    # Stores (Pinia)
    ax.text(2, 3.5, 'Pinia Stores:', fontsize=9, fontweight='bold', color='#ef6c00')
    stores = ['auth', 'rooms', 'devices', 'dashboard', 'notifications']
    for i, s in enumerate(stores):
        cbox(0.3 + i * 2.5, 2.8, 2.2, 0.5, f'use{s.capitalize()}Store', '#ef6c00', 7)

    # Services
    ax.text(2, 2.0, 'API Services:', fontsize=9, fontweight='bold', color='#00838f')
    services = ['authService', 'roomService', 'deviceService', 'sensorService', 'automationService']
    for i, s in enumerate(services):
        cbox(0.3 + i * 2.5, 1.3, 2.2, 0.5, s, '#00838f', 7)

    # Backend
    cbox(4.5, 0.2, 5, 0.6, 'Backend API (Express.js + Socket.io)', '#333', 9)

    # Arrows
    ax.annotate('', xy=(7, 0.8), xytext=(7, 1.3),
                arrowprops=dict(arrowstyle='<->', color='#c62828', lw=2))
    ax.text(7.5, 1.0, 'HTTP / WebSocket', fontsize=7, color='#c62828')

    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, 'components.png'), dpi=180, bbox_inches='tight', facecolor='#fafbfc')
    plt.close()
    print('[OK] components.png')


if __name__ == '__main__':
    print('=== Diagrammalar yaratilmoqda ===')
    create_architecture_diagram()
    create_er_diagram()
    create_dataflow_diagram()
    create_component_diagram()

    print('\n=== Screenshotlar olinmoqda ===')
    try:
        take_screenshots()
    except Exception as e:
        print(f'Screenshot xatosi: {e}')

    print('\nBarcha rasmlar tayyor!')
