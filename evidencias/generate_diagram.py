from PIL import Image, ImageDraw, ImageFont

font_title = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 22)
font_box_title = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 18)
font_box_body = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 14)
font_badge = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 12)

width = 1000
height = 540
img = Image.new('RGB', (width, height), color='#f8fafc')
draw = ImageDraw.Draw(img)

# Outer container: Docker Compose Bridge Network
draw.rounded_rectangle([(40, 70), (960, 480)], radius=12, fill='#ffffff', outline='#cbd5e1', width=2)
draw.text((60, 85), "Red Interna Docker Compose (practica4backendcondjangoyjwtlocal_default)", font=font_box_title, fill='#334155')

# Box 1: Frontend Container
draw.rounded_rectangle([(70, 130), (330, 360)], radius=10, fill='#f0fdf4', outline='#22c55e', width=2)
draw.text((90, 145), "campustrack_frontend", font=font_box_title, fill='#15803d')
draw.text((90, 175), "React 18.3 + Vite 8.3", font=font_badge, fill='#166534')
frontend_text = (
    "• Contenedor: Node.js 22 Slim\n"
    "• Puerto Interno: 5173\n"
    "• Puerto Host: 5173\n"
    "• UI: Semantic UI React\n"
    "• Consumo API: /api/v1/\n"
    "• Depende de: backend"
)
draw.text((90, 205), frontend_text, font=font_box_body, fill='#334155', spacing=6)

# Box 2: Backend Container
draw.rounded_rectangle([(370, 130), (640, 360)], radius=10, fill='#eff6ff', outline='#3b82f6', width=2)
draw.text((390, 145), "campustrack_backend", font=font_box_title, fill='#1d4ed8')
draw.text((390, 175), "Django 6.1 + DRF 3.18", font=font_badge, fill='#1e40af')
backend_text = (
    "• Contenedor: Python 3.13 Slim\n"
    "• Puerto Interno: 8000\n"
    "• Puerto Host: 8000\n"
    "• Auth: SimpleJWT\n"
    "• Docs: drf-yasg (Swagger)\n"
    "• Migraciones automáticas\n"
    "• Depende de: db (healthy)"
)
draw.text((390, 205), backend_text, font=font_box_body, fill='#334155', spacing=6)

# Box 3: DB Container
draw.rounded_rectangle([(680, 130), (930, 360)], radius=10, fill='#fefce8', outline='#eab308', width=2)
draw.text((700, 145), "campustrack_db", font=font_box_title, fill='#a16207')
draw.text((700, 175), "MySQL 8.4 LTS Oficial", font=font_badge, fill='#854d0e')
db_text = (
    "• Imagen: mysql:8.4\n"
    "• Puerto Interno: 3306\n"
    "• Puerto Host: 3306\n"
    "• Healthcheck: mysqladmin\n"
    "• Base: campustrack_db\n"
    "• Usuario: campustrack_user"
)
draw.text((700, 205), db_text, font=font_box_body, fill='#334155', spacing=6)

# Volume Box (Persistent)
draw.rounded_rectangle([(680, 390), (930, 460)], radius=8, fill='#f1f5f9', outline='#64748b', width=2)
draw.text((700, 400), "Volumen: mysql_data", font=font_box_title, fill='#0f172a')
draw.text((700, 428), "Montado en /var/lib/mysql (Persistente)", font=font_box_body, fill='#475569')

# Arrow DB to Volume
draw.line([(805, 360), (805, 390)], fill='#64748b', width=3)

# Arrow Backend to DB
draw.line([(640, 245), (680, 245)], fill='#3b82f6', width=3)
draw.polygon([(675, 240), (685, 245), (675, 250)], fill='#3b82f6')
draw.text((645, 225), "TCP 3306", font=font_badge, fill='#1d4ed8')

# Host Access Box
draw.text((40, 25), "ARQUITECTURA DE CONTENEDORES — DOCKER COMPOSE", font=font_title, fill='#0f172a')

# Arrows to Host
draw.line([(200, 70), (200, 40)], fill='#22c55e', width=2)
draw.text((150, 45), "http://localhost:5173", font=font_badge, fill='#15803d')

draw.line([(505, 70), (505, 40)], fill='#3b82f6', width=2)
draw.text((455, 45), "http://localhost:8000", font=font_badge, fill='#1d4ed8')

draw.line([(805, 70), (805, 40)], fill='#eab308', width=2)
draw.text((765, 45), "localhost:3306", font=font_badge, fill='#a16207')

# Client browser communication
draw.rounded_rectangle([(70, 390), (640, 460)], radius=8, fill='#f8fafc', outline='#94a3b8', width=1)
draw.text((85, 400), "Flujo de Comunicación del Cliente (Navegador):", font=font_box_title, fill='#1e293b')
draw.text((85, 428), "El navegador del usuario carga el bundle React desde :5173 y realiza peticiones HTTP/REST a http://localhost:8000", font=font_box_body, fill='#475569')

img.save('evidencias/00_architecture_diagram.png')
print("Architecture diagram generated successfully!")
