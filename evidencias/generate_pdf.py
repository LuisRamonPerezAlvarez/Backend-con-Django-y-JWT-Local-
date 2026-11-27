import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_decorations(self, page_count):
        if self._pageNumber == 1:
            # No header/footer on cover page
            return
        
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748b"))
        
        # Header
        self.drawString(54, 750, "Universidad Tecnológica de San Luis Río Colorado | IDGS — Despliegue Docker Compose")
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(54, 742, 558, 742)
        
        # Footer
        self.line(54, 45, 558, 45)
        self.drawString(54, 32, "Resultado de Aprendizaje Unidad 4 — TSU. Luís Ramón Pérez Álvarez")
        self.drawRightString(558, 32, f"Página {self._pageNumber} de {page_count}")
        self.restoreState()


def build_pdf():
    pdf_path = "evidencias/Resultado_Aprendizaje_Unidad_4.pdf"
    os.makedirs("evidencias", exist_ok=True)
    
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    primary_color = colors.HexColor("#0f172a") # Slate 900
    accent_color = colors.HexColor("#0369a1")  # Sky 700
    text_color = colors.HexColor("#334155")    # Slate 700
    bg_light = colors.HexColor("#f8fafc")      # Slate 50
    
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=30,
        textColor=primary_color,
        alignment=1, # Center
        spaceAfter=12
    )
    
    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=14,
        leading=18,
        textColor=accent_color,
        alignment=1,
        spaceAfter=30
    )
    
    institution_style = ParagraphStyle(
        'CoverInstitution',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=20,
        textColor=primary_color,
        alignment=1,
        spaceAfter=8
    )
    
    degree_style = ParagraphStyle(
        'CoverDegree',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=text_color,
        alignment=1,
        spaceAfter=40
    )
    
    cover_meta = ParagraphStyle(
        'CoverMeta',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=16,
        textColor=text_color,
        alignment=1
    )
    
    h1 = ParagraphStyle(
        'CustomH1',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=16,
        leading=20,
        textColor=primary_color,
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True
    )
    
    h2 = ParagraphStyle(
        'CustomH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=accent_color,
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True
    )
    
    body = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=14,
        textColor=text_color,
        spaceAfter=8,
        alignment=4 # Justify
    )
    
    caption_style = ParagraphStyle(
        'Caption',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor("#64748b"),
        alignment=1,
        spaceBefore=4,
        spaceAfter=12
    )
    
    code_snippet = ParagraphStyle(
        'CodeSnippet',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#0f172a"),
        backColor=colors.HexColor("#f1f5f9"),
        borderPadding=6,
        spaceBefore=4,
        spaceAfter=8
    )
    
    story = []
    
    # ---------------------------------------------------------
    # PORTADA
    # ---------------------------------------------------------
    story.append(Spacer(1, 40))
    story.append(Paragraph("UNIVERSIDAD TECNOLÓGICA DE SAN LUIS RÍO COLORADO", institution_style))
    story.append(Paragraph("Dirección de Tecnologías de la Información y Comunicación<br/><b>Ingeniería en Desarrollo y Gestión de Software</b>", degree_style))
    
    story.append(HRFlowable(width="60%", thickness=1.5, color=accent_color, spaceAfter=40))
    
    story.append(Paragraph("RESULTADO DE APRENDIZAJE UNIDAD 4", title_style))
    story.append(Paragraph("Despliegue Profesional con Docker Compose<br/><b>Orquestación Multicontenedor: Django REST Framework, React (Vite) y MySQL 8.4</b>", subtitle_style))
    
    story.append(Spacer(1, 100))
    
    meta_text = (
        "<b>Estudiante:</b> TSU. Luís Ramón Pérez Álvarez<br/>"
        "<b>Materia:</b> Desarrollo Web Integral / Despliegue de Aplicaciones<br/>"
        "<b>Fecha de entrega:</b> 27 de noviembre de 2026<br/>"
        "<b>Repositorio GitHub:</b> https://github.com/LuisRamonPerezAlvarez/Backend-con-Django-y-JWT-Local-.git"
    )
    story.append(Paragraph(meta_text, cover_meta))
    story.append(PageBreak())
    
    # ---------------------------------------------------------
    # 1. INTRODUCCIÓN
    # ---------------------------------------------------------
    story.append(Paragraph("1. Introducción", h1))
    intro_p1 = (
        "El presente informe documenta la implementación y validación técnica del <b>Resultado de Aprendizaje de la Unidad 4</b>, "
        "enfocado en el diseño y despliegue profesional de arquitecturas multicontenedor mediante <b>Docker Compose</b>. "
        "El proyecto adaptado corresponde a <b>CampusTrack</b>, una aplicación web full stack orientada a la gestión de perfiles "
        "estudiantiles que integra una API RESTful desarrollada en <b>Django REST Framework</b> con autenticación basada en tokens JWT "
        "(SimpleJWT), una interfaz de usuario interactiva construida en <b>React con Vite</b>, y un motor de base de datos relacional <b>MySQL 8.4</b>."
    )
    intro_p2 = (
        "El propósito central de esta práctica radica en migrar el entorno de ejecución monolítico/local basado en SQLite a una solución desacoplada "
        "en tres contenedores independientes que garanticen reproducibilidad, aislamiento de dependencias, automatización del ciclo de vida "
        "y persistencia confiable de los datos. El sistema completo fue orquestado para inicializarse con un único comando unificado "
        "(<code>docker compose up -d --build</code>), cumpliendo rigurosamente los estándares de la industria en prácticas DevOps."
    )
    story.append(Paragraph(intro_p1, body))
    story.append(Paragraph(intro_p2, body))
    story.append(Spacer(1, 6))
    
    # ---------------------------------------------------------
    # 2. TECNOLOGÍAS UTILIZADAS
    # ---------------------------------------------------------
    story.append(Paragraph("2. Tecnologías Utilizadas", h1))
    story.append(Paragraph("A continuación se detallan las herramientas y plataformas que conforman el ecosistema de la solución:", body))
    
    tech_data = [
        [Paragraph("<b>Componente / Rol</b>", body), Paragraph("<b>Tecnología</b>", body), Paragraph("<b>Versión / Especificación</b>", body), Paragraph("<b>Función en la Arquitectura</b>", body)],
        [Paragraph("Plataforma de Contenedores", body), Paragraph("Docker Desktop", body), Paragraph("v29.9.3", body), Paragraph("Motor de virtualización a nivel de SO y gestión del Docker Daemon.", body)],
        [Paragraph("Orquestador Multicontenedor", body), Paragraph("Docker Compose", body), Paragraph("v5.7.0 (Compose Spec)", body), Paragraph("Definición declarativa de servicios, redes, volúmenes y healthchecks.", body)],
        [Paragraph("Backend Framework", body), Paragraph("Django / DRF", body), Paragraph("Django 6.1.3 / DRF 3.18.3", body), Paragraph("Lógica de negocio, CRUD de usuarios y endpoints protegidos.", body)],
        [Paragraph("Autenticación y Tokens", body), Paragraph("djangorestframework-simplejwt", body), Paragraph("v5.5.1", body), Paragraph("Generación, validación y rotación de tokens Access/Refresh.", body)],
        [Paragraph("Documentación API", body), Paragraph("drf-yasg (Swagger/ReDoc)", body), Paragraph("v1.21.18", body), Paragraph("Esquema OpenAPI interactivo en <code>/swagger/</code> y <code>/redoc/</code>.", body)],
        [Paragraph("Frontend Library & Build", body), Paragraph("React + Vite", body), Paragraph("React 18.3.1 / Vite 8.3.6", body), Paragraph("Interfaz de usuario SPA y servidor de desarrollo con HMR.", body)],
        [Paragraph("Motor de Base de Datos", body), Paragraph("MySQL Server (LTS)", body), Paragraph("8.4 Oficial", body), Paragraph("Almacenamiento relacional compatible con el soporte estricto de Django 6.1.", body)],
        [Paragraph("Entornos de Ejecución", body), Paragraph("Python & Node.js", body), Paragraph("Python 3.13 / Node.js 22", body), Paragraph("Runtimes base de los contenedores backend y frontend.", body)],
    ]
    
    t_tech = Table(tech_data, colWidths=[120, 100, 120, 164])
    t_tech.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#e2e8f0")),
        ('TEXTCOLOR', (0, 0), (-1, 0), primary_color),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t_tech)
    story.append(Spacer(1, 10))
    
    # ---------------------------------------------------------
    # 3. ARQUITECTURA DEL SISTEMA
    # ---------------------------------------------------------
    story.append(Paragraph("3. Arquitectura del Sistema", h1))
    arch_p1 = (
        "El sistema opera bajo un modelo multicapa basado en tres microservicios desacoplados vinculados a través de una red virtual tipo puente "
        "(<code>bridge</code>) gestionada por Docker Compose. Cada contenedor tiene una responsabilidad técnica claramente definida:"
    )
    story.append(Paragraph(arch_p1, body))
    
    arch_p2 = (
        "<b>1. Servicio Frontend (<code>campustrack_frontend</code>):</b> Construido a partir de <code>node:22-slim</code>. Ejecuta la aplicación React "
        "con Vite exponiendo el puerto <code>5173</code> hacia el host. Crucialmente, las llamadas HTTP realizadas por el navegador del usuario se dirigen a "
        "<code>http://localhost:8000</code>, ya que el código JavaScript se ejecuta en el navegador cliente de la máquina física y no dentro de la red interna de Docker.<br/>"
        "<b>2. Servicio Backend (<code>campustrack_backend</code>):</b> Basado en <code>python:3.13-slim</code>. Compila e instala <code>mysqlclient==2.2.7</code> "
        "utilizando las bibliotecas nativas de C. Implementa un comando de arranque que ejecuta las migraciones de Django de forma secuencial y automatizada antes de "
        "iniciar el servidor WSGI en <code>0.0.0.0:8000</code>.<br/>"
        "<b>3. Servicio Base de Datos (<code>campustrack_db</code>):</b> Imagen oficial <code>mysql:8.4</code> (MySQL 8 LTS). Implementa un mecanismo de verificación de salud "
        "(<code>healthcheck</code>) con <code>mysqladmin ping</code>. El servicio backend mantiene una regla <code>depends_on: { condition: service_healthy }</code>, "
        "evitando fallos de conexión por condiciones de carrera.<br/>"
        "<b>4. Persistencia mediante Volumen Named (<code>mysql_data</code>):</b> Montado en <code>/var/lib/mysql</code>, asegura que la información de usuarios, "
        "matrículas y metadatos no sea volátil y sobreviva a reinicios o detenciones programadas del contenedor."
    )
    story.append(Paragraph(arch_p2, body))
    story.append(Spacer(1, 6))
    
    if os.path.exists('evidencias/00_architecture_diagram.png'):
        story.append(Image('evidencias/00_architecture_diagram.png', width=500, height=270))
        story.append(Paragraph("Figura 1: Diagrama de Arquitectura Multicontenedor y Flujos de Comunicación de CampusTrack.", caption_style))
    
    story.append(PageBreak())
    
    # ---------------------------------------------------------
    # 4. ESTRUCTURA DEL PROYECTO
    # ---------------------------------------------------------
    story.append(Paragraph("4. Estructura del Proyecto", h1))
    story.append(Paragraph("La organización modular de los directorios y archivos clave del proyecto se presenta a continuación:", body))
    
    tree_text = (
        "CampusTrack/<br/>"
        "├── <b>docker-compose.yml</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Orquestación central de los 3 servicios (db, backend, frontend)<br/>"
        "├── <b>.env.example</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Plantilla de variables de entorno de referencia (versionable)<br/>"
        "├── <b>.env</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Variables de entorno locales con credenciales reales (ignorado en git)<br/>"
        "├── <b>.dockerignore</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Exclusiones globales de build (venv, node_modules, sqlite, dist)<br/>"
        "├── <b>.gitignore</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Reglas Git con excepción explícita !.env.example<br/>"
        "├── <b>README.md</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Documentación integral de puesta en marcha y mantenimiento<br/>"
        "├── <b>requirements.txt</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Dependencias del backend raíz (incluye mysqlclient==2.2.7)<br/>"
        "├── <b>backend/</b><br/>"
        "│&nbsp;&nbsp;&nbsp;├── <b>Dockerfile</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Definición de construcción del backend en Python 3.13<br/>"
        "│&nbsp;&nbsp;&nbsp;├── <b>.dockerignore</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Exclusiones específicas del backend<br/>"
        "│&nbsp;&nbsp;&nbsp;├── <b>requirements.txt</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Dependencias de producción del backend<br/>"
        "│&nbsp;&nbsp;&nbsp;├── <b>manage.py</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; # Administrador CLI de Django<br/>"
        "│&nbsp;&nbsp;&nbsp;├── <b>run_tests.py</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Batería de 8 pruebas automatizadas de seguridad y JWT<br/>"
        "│&nbsp;&nbsp;&nbsp;├── <b>config/</b><br/>"
        "│&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;├── <b>settings.py</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Configuración dinámica MySQL con fallback a SQLite local<br/>"
        "│&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;└── <b>urls.py</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Rutas centrales (admin, api/v1, swagger, redoc)<br/>"
        "│&nbsp;&nbsp;&nbsp;└── <b>users/</b><br/>"
        "│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── <b>models.py</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Modelo personalizado User con email y matrícula universitaria<br/>"
        "│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└── <b>migrations/</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Historial de migraciones del esquema de usuarios<br/>"
        "├── <b>frontend/</b><br/>"
        "│&nbsp;&nbsp;&nbsp;├── <b>Dockerfile</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Definición de construcción del frontend en Node.js 22 Slim<br/>"
        "│&nbsp;&nbsp;&nbsp;├── <b>.dockerignore</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Exclusiones específicas del frontend<br/>"
        "│&nbsp;&nbsp;&nbsp;├── <b>package.json</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Dependencias React, Semantic UI y scripts Vite<br/>"
        "│&nbsp;&nbsp;&nbsp;├── <b>vite.config.js</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Configuración del servidor de desarrollo (host 0.0.0.0, port 5173)<br/>"
        "│&nbsp;&nbsp;&nbsp;└── <b>src/</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Código fuente SPA React (componentes, rutas, contexto auth)<br/>"
        "└── <b>evidencias/</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;└── <b>Resultado_Aprendizaje_Unidad_4.pdf</b> # Documento oficial de entrega y evidencias"
    )
    story.append(Paragraph(tree_text, code_snippet))
    story.append(Spacer(1, 8))
    
    # ---------------------------------------------------------
    # 5. CONFIGURACIÓN Y DESPLIEGUE
    # ---------------------------------------------------------
    story.append(Paragraph("5. Configuración y Despliegue", h1))
    story.append(Paragraph("A continuación se explican los comandos fundamentales que rigen el ciclo de vida de la infraestructura:", body))
    
    cmd_data = [
        [Paragraph("<b>Comando CLI</b>", body), Paragraph("<b>Propósito y Comportamiento Técnico</b>", body)],
        [Paragraph("<code>docker compose config</code>", body), Paragraph("Valida exhaustivamente la sintaxis del archivo <code>docker-compose.yml</code>, resuelve las variables de entorno interpoladas desde <code>.env</code> y muestra la configuración final generada.", body)],
        [Paragraph("<code>docker compose up -d --build</code>", body), Paragraph("Construye las imágenes personalizadas si no existen o hubo cambios en el código, descarga la imagen oficial de MySQL 8.4, crea la red virtual interna, inicializa los volúmenes e inicia los tres contenedores en modo detached (segundo plano).", body)],
        [Paragraph("<code>docker compose ps</code>", body), Paragraph("Muestra el listado de servicios orquestados en el stack actual, reportando el nombre del contenedor, servicio asociado, comando de arranque, estado de salud y mapeo de puertos hacia el host.", body)],
        [Paragraph("<code>docker ps</code>", body), Paragraph("Inspecciona a nivel general del Docker Daemon todos los contenedores en ejecución en la máquina anfitriona, confirmando sus IDs, estado de actividad y uptime.", body)],
        [Paragraph("<code>docker compose down</code>", body), Paragraph("Detiene de manera controlada y elimina los contenedores y la red virtual del stack, pero <b>PRESERVA ÍNTEGRAMENTE</b> los volúmenes persistentes y los datos de MySQL.", body)],
        [Paragraph("<code>docker compose logs -f [service]</code>", body), Paragraph("Transmite en tiempo real los registros de consola emitidos por los contenedores, facilitando labores de depuración y monitoreo de peticiones.", body)],
    ]
    
    t_cmd = Table(cmd_data, colWidths=[180, 324])
    t_cmd.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#e2e8f0")),
        ('TEXTCOLOR', (0, 0), (-1, 0), primary_color),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t_cmd)
    story.append(PageBreak())
    
    # ---------------------------------------------------------
    # 6. RESULTADOS Y PRUEBAS (EVIDENCIAS REALES)
    # ---------------------------------------------------------
    story.append(Paragraph("6. Resultados y Pruebas del Despliegue", h1))
    story.append(Paragraph(
        "Todas las pruebas presentadas a continuación fueron ejecutadas de forma real en la máquina de desarrollo sobre los tres contenedores "
        "en ejecución activa, registrando capturas auténticas de las interfaces web y terminales de consola.", body
    ))
    story.append(Spacer(1, 4))
    
    # Evidencia 1: Terminal Docker Compose PS
    story.append(Paragraph("6.1 Estado de los Tres Contenedores Activos", h2))
    story.append(Paragraph(
        "Ejecución de <code>docker compose ps</code> y <code>docker ps</code> demostrando que <code>campustrack_db</code> se encuentra saludable "
        "(<code>healthy</code>), y que tanto <code>campustrack_backend</code> como <code>campustrack_frontend</code> operan con sus puertos mapeados con éxito.", body
    ))
    if os.path.exists('evidencias/04_terminal_docker_ps.png'):
        story.append(Image('evidencias/04_terminal_docker_ps.png', width=500, height=135))
        story.append(Paragraph("Figura 2: Salida de terminal con los tres contenedores en estado Up y MySQL healthy.", caption_style))
    
    story.append(Spacer(1, 6))
    
    # Evidencia 2: Frontend Funcionando
    story.append(Paragraph("6.2 Frontend en Ejecución (React + Vite en localhost:5173)", h2))
    story.append(Paragraph(
        "Visualización de la aplicación React de CampusTrack sirviendo la interfaz de inicio y la vista de inicio de sesión "
        "conectándose de manera reactiva hacia el backend en el puerto 8000.", body
    ))
    if os.path.exists('evidencias/01_frontend_home.png'):
        story.append(Image('evidencias/01_frontend_home.png', width=500, height=220))
        story.append(Paragraph("Figura 3: Página principal de CampusTrack servida desde el contenedor Vite (http://localhost:5173).", caption_style))
    
    story.append(PageBreak())
    
    if os.path.exists('evidencias/02_frontend_login.png'):
        story.append(Image('evidencias/02_frontend_login.png', width=500, height=210))
        story.append(Paragraph("Figura 4: Módulo de autenticación de CampusTrack con Formik y Semantic UI.", caption_style))
    
    story.append(Spacer(1, 6))
    
    # Evidencia 3: Swagger UI
    story.append(Paragraph("6.3 Documentación Interactiva Swagger UI (localhost:8000/swagger/)", h2))
    story.append(Paragraph(
        "Esquema OpenAPI generado automáticamente mediante <code>drf-yasg</code> que expone todos los endpoints de autenticación, JWT y el CRUD de usuarios con el modelo personalizado:", body
    ))
    if os.path.exists('evidencias/03_swagger_ui.png'):
        story.append(Image('evidencias/03_swagger_ui.png', width=500, height=210))
        story.append(Paragraph("Figura 5: Documentación interactiva de la API en Swagger UI (http://localhost:8000/swagger/).", caption_style))
    
    story.append(Spacer(1, 6))
    
    # Evidencia 4: Pruebas automatizadas dentro del contenedor
    story.append(Paragraph("6.4 Batería de Pruebas Automatizadas de Seguridad y JWT", h2))
    story.append(Paragraph(
        "Ejecución de la suite <code>run_tests.py</code> dentro del contenedor backend conectado a MySQL 8.4. "
        "Se validó la creación de usuarios, la no exposición de contraseñas, la emisión de tokens JWT, la consulta a <code>/auth/me/</code> "
        "y la inmutabilidad de la contraseña original tras peticiones PATCH parciales. Las 8 pruebas concluyeron con estado <b>PASS</b>:", body
    ))
    if os.path.exists('evidencias/05_terminal_tests.png'):
        story.append(Image('evidencias/05_terminal_tests.png', width=500, height=180))
        story.append(Paragraph("Figura 6: Ejecución exitosa de la batería completa de pruebas (1 a 8) contra MySQL 8.4.", caption_style))
    
    story.append(PageBreak())
    
    # ---------------------------------------------------------
    # 7. PERSISTENCIA DE DATOS
    # ---------------------------------------------------------
    story.append(Paragraph("7. Persistencia de Datos y Gestión de Volúmenes", h1))
    pers_intro = (
        "Uno de los requisitos más críticos en el despliegue de bases de datos contenerizadas es garantizar que la información "
        "almacenada no se pierda al reiniciar o actualizar los servicios. En Docker Compose, esto se administra mediante <b>volúmenes gestionados</b>."
    )
    story.append(Paragraph(pers_intro, body))
    
    story.append(Paragraph("7.1 Diferencia Fundamental: docker compose down vs docker compose down -v", h2))
    
    diff_data = [
        [Paragraph("<b>Comando</b>", body), Paragraph("<b>Efecto en Contenedores y Redes</b>", body), Paragraph("<b>Efecto en Volúmenes (mysql_data)</b>", body), Paragraph("<b>Consecuencia sobre los Datos</b>", body)],
        [
            Paragraph("<code>docker compose down</code>", body),
            Paragraph("Detiene y remueve los contenedores y la red virtual.", body),
            Paragraph("<b>PRESERVA</b> el volumen sin modificar su contenido.", body),
            Paragraph("<b>Seguro:</b> Al levantar de nuevo con <code>up -d</code>, los datos, usuarios y tablas se mantienen intactos.", body)
        ],
        [
            Paragraph("<code>docker compose down -v</code>", body),
            Paragraph("Detiene y remueve los contenedores y la red virtual.", body),
            Paragraph("<b>ELIMINA</b> irrevocablemente los volúmenes asociados.", body),
            Paragraph("<b>Destructivo:</b> Provoca pérdida total de la base de datos MySQL; el volumen se recrea en blanco en el próximo arranque.", body)
        ],
    ]
    t_diff = Table(diff_data, colWidths=[110, 130, 130, 134])
    t_diff.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#e2e8f0")),
        ('TEXTCOLOR', (0, 0), (-1, 0), primary_color),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t_diff)
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("7.2 Procedimiento de Comprobación de Persistencia Real", h2))
    story.append(Paragraph(
        "Para validar experimentalmente la persistencia de los datos en MySQL se siguió el siguiente protocolo técnico respaldado por evidencias:<br/>"
        "1. Con los contenedores activos, se crearon los usuarios iniciales (incluyendo el administrador y el estudiante de prueba).<br/>"
        "2. Se ejecutó el comando estándar de detención: <code>docker compose down</code>.<br/>"
        "3. Se reiniciaron los servicios desde cero mediante: <code>docker compose up -d</code>.<br/>"
        "4. Se consultó directamente la base de datos mediante el ORM de Django dentro del contenedor backend. "
        "El resultado demostró que los <b>2 usuarios</b> (<code>admin@campustrack.edu</code> y <code>juan.perez@campustrack.edu</code>) continuaban registrados íntegramente en el motor MySQL.", body
    ))
    story.append(Spacer(1, 4))
    
    if os.path.exists('evidencias/06_terminal_persistence.png'):
        story.append(Image('evidencias/06_terminal_persistence.png', width=500, height=195))
        story.append(Paragraph("Figura 7: Evidencia de persistencia: ciclo down / up -d comprobando la conservación de los registros en MySQL.", caption_style))
    
    story.append(PageBreak())
    
    # ---------------------------------------------------------
    # 8. CONCLUSIÓN
    # ---------------------------------------------------------
    story.append(Paragraph("8. Conclusión", h1))
    conc_text_1 = (
        "El desarrollo de esta práctica representó una consolidación fundamental en mis competencias técnicas como futuro Ingeniero en Desarrollo "
        "y Gestión de Software, permitiéndome llevar un proyecto full stack desde un esquema de desarrollo puramente local hacia un entorno "
        "profesional desacoplado, estandarizado y orquestado mediante Docker Compose."
    )
    conc_text_2 = (
        "Durante el proceso logré comprender y aplicar la importancia de la separación de responsabilidades entre servicios independientes "
        "(React/Vite para la presentación, Django REST Framework para la lógica y MySQL 8.4 para la persistencia). La resolución de desafíos reales, "
        "tales como la compilación de bibliotecas nativas de C (<code>mysqlclient</code>) en imágenes Linux Slim, el cumplimiento estricto de los requisitos "
        "de motor de Django 6.1 (que exige MySQL 8.4 LTS) y la correcta configuración de redes puente y puertos para que el navegador del usuario consuma la API "
        "desde <code>localhost:8000</code>, evidenciaron que la contenedorización elimina por completo el paradigma de <i>'en mi máquina sí funciona'</i>."
    )
    conc_text_3 = (
        "Asimismo, la implementación de healthchecks y la gestión adecuada de volúmenes con nombre (<code>mysql_data</code>) me permitieron constatar que "
        "la persistencia de la información es enteramente viable y confiable en entornos contenerizados siempre que se apliquen las directivas correctas "
        "del ciclo de vida, evitando comandos destructivos accidentales como <code>docker compose down -v</code>. "
        "En síntesis, este resultado de aprendizaje me brindó una visión integral y madura sobre las prácticas DevOps modernas aplicadas al desarrollo de software empresarial."
    )
    story.append(Paragraph(conc_text_1, body))
    story.append(Paragraph(conc_text_2, body))
    story.append(Paragraph(conc_text_3, body))
    
    story.append(Spacer(1, 30))
    story.append(HRFlowable(width="40%", thickness=1, color=colors.HexColor("#94a3b8"), spaceAfter=10))
    story.append(Paragraph("<b>TSU. Luís Ramón Pérez Álvarez</b><br/>Estudiante de Ingeniería en Desarrollo y Gestión de Software", cover_meta))
    
    # Construcción final del documento
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully built at: {pdf_path}")

if __name__ == '__main__':
    build_pdf()
