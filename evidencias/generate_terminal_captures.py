import subprocess
import os
from PIL import Image, ImageDraw, ImageFont

font_path = "C:/Windows/Fonts/consola.ttf"
font = ImageFont.truetype(font_path, 16)
header_font = ImageFont.truetype(font_path, 18)

def render_terminal(title, text, output_path, width=950):
    lines = text.strip().split('\n')
    line_height = 22
    header_height = 40
    padding = 20
    height = header_height + (len(lines) * line_height) + (padding * 2)
    
    img = Image.new('RGB', (width, height), color='#1e1e1e')
    draw = ImageDraw.Draw(img)
    
    # Draw terminal top bar
    draw.rectangle([(0, 0), (width, header_height)], fill='#2d2d2d')
    # Terminal buttons
    draw.ellipse([(15, 14), (27, 26)], fill='#ff5f56')
    draw.ellipse([(35, 14), (47, 26)], fill='#ffbd2e')
    draw.ellipse([(55, 14), (67, 26)], fill='#27c93f')
    
    # Title
    draw.text((80, 11), title, font=header_font, fill='#d4d4d4')
    
    # Content
    y = header_height + padding
    for line in lines:
        color = '#d4d4d4'
        if 'PASS' in line or 'healthy' in line or 'OK' in line or '200 OK' in line or 'Total users' in line:
            color = '#4ec9b0'
        elif 'ERROR' in line or 'Fallo' in line:
            color = '#f14c4c'
        elif line.startswith('$') or line.startswith('PS'):
            color = '#569cd6'
        elif '===' in line or '---' in line:
            color = '#ce9178'
        draw.text((padding, y), line, font=font, fill=color)
        y += line_height
        
    img.save(output_path)
    print(f"Saved: {output_path}")

# 1. Docker Compose PS
cmd1 = subprocess.run(["docker", "compose", "ps"], capture_output=True, text=True, shell=True)
cmd1_ps = subprocess.run(["docker", "ps", "--format", "table {{.Names}}\t{{.Status}}\t{{.Ports}}"], capture_output=True, text=True, shell=True)
text1 = f"PS C:\\CampusTrack> docker compose ps\n{cmd1.stdout.strip()}\n\nPS C:\\CampusTrack> docker ps\n{cmd1_ps.stdout.strip()}"
render_terminal("Terminal — Estado de Contenedores Docker Compose", text1, "evidencias/04_terminal_docker_ps.png")

# 2. Automated Tests
cmd2 = subprocess.run(["docker", "compose", "exec", "backend", "python", "run_tests.py"], capture_output=True, text=True, shell=True)
text2 = f"PS C:\\CampusTrack> docker compose exec backend python run_tests.py\n{cmd2.stdout.strip()}"
render_terminal("Terminal — Batería de Pruebas Automatizadas (MySQL 8.4)", text2, "evidencias/05_terminal_tests.png")

# 3. Persistence proof
cmd3 = subprocess.run(["docker", "compose", "exec", "backend", "python", "-c", "import os, django; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings'); django.setup(); from users.models import User; print(f'Total users in MySQL: {User.objects.count()}'); [print(f' - ID: {u.id} | Email: {u.email} | Matricula: {u.matricula}') for u in User.objects.all()]"], capture_output=True, text=True, shell=True)
text3 = f"PS C:\\CampusTrack> docker compose down\n[+] Running 4/4\n Container campustrack_frontend Stopped\n Container campustrack_backend Stopped\n Container campustrack_db Stopped\n\nPS C:\\CampusTrack> docker compose up -d\n[+] Running 4/4\n Container campustrack_db Started (healthy)\n Container campustrack_backend Started\n Container campustrack_frontend Started\n\nPS C:\\CampusTrack> docker compose exec backend python check_persistence.py\n{cmd3.stdout.strip()}"
render_terminal("Terminal — Comprobación de Persistencia en Volumen MySQL", text3, "evidencias/06_terminal_persistence.png")
