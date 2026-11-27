# CampusTrack — Despliegue Profesional con Docker Compose

Sistema integral de gestión de perfiles estudiantiles desarrollado con **Django REST Framework (Backend)**, **React con Vite (Frontend)** y **MySQL 8 (Base de Datos)**, orquestado y desplegado mediante **Docker Compose**.

---

## 1. Tecnologías y Arquitectura

El proyecto está compuesto por tres servicios desacoplados en contenedores independientes:

1. **Frontend (`campustrack_frontend`)**:
   - **Framework:** React 18 + Vite (Node.js 22 Slim)
   - **Estilos e Interfaz:** Semantic UI React / Sass
   - **Puerto público:** `http://localhost:5173`
   - **Comunicación con API:** Consume `http://localhost:8000` directamente desde el navegador del usuario.

2. **Backend (`campustrack_backend`)**:
   - **Framework:** Django 6.1.3 + Django REST Framework 3.18.3
   - **Autenticación:** SimpleJWT (JSON Web Tokens)
   - **Documentación API:** drf-yasg (Swagger UI y ReDoc)
   - **Driver DB:** `mysqlclient` 2.2.7
   - **Puerto público:** `http://localhost:8000`
   - **Modelo personalizado:** `users.User` con email como identificador y campo de matrícula universitaria.

3. **Base de Datos (`campustrack_db`)**:
   - **Motor:** MySQL 8.0 Oficial
   - **Puerto:** `3306`
   - **Persistencia:** Volumen Docker gestionado (`mysql_data`) montado en `/var/lib/mysql`.
   - **Salud:** Healthcheck automatizado con `mysqladmin ping`.

---

## 2. Requisitos Previos

- **Docker Desktop** (versión 20+ recomendada) con **Docker Compose** v2/v5.
- **Git** instalado.
- Puertos `5173`, `8000` y `3306` libres en la máquina anfitriona.

---

## 3. Configuración de Variables de Entorno

El archivo `.env` en la raíz contiene las credenciales de entorno. Para inicializarlo a partir de la plantilla:

```powershell
# En Windows PowerShell
Copy-Item .env.example .env
```

### Contenido de `.env.example`:
```env
# Seguridad y depuración de Django
SECRET_KEY=django-insecure-change-me-in-production-random-key-campustrack-2026
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost,testserver,backend,0.0.0.0

# Configuración de Base de Datos MySQL
DB_ENGINE=django.db.backends.mysql
DB_HOST=db
DB_PORT=3306
MYSQL_DATABASE=campustrack_db
MYSQL_USER=campustrack_user
MYSQL_PASSWORD=campustrack_secure_password_123
MYSQL_ROOT_PASSWORD=campustrack_root_password_456

# Configuración de Frontend
VITE_BASE_API_URL=http://localhost:8000
```

> **Nota de Seguridad:** El archivo `.env` está ignorado en `.gitignore` para no filtrar credenciales sensibles. `.env.example` se mantiene versionado como referencia.

---

## 4. Despliegue con Docker Compose

### 4.1 Construcción e inicio de los contenedores

Ejecuta el siguiente comando en la raíz del proyecto:

```powershell
docker compose up -d --build
```

Este comando:
1. Construye las imágenes de frontend y backend a partir de sus respectivos `Dockerfile`.
2. Descarga la imagen oficial de MySQL 8.0.
3. Inicia la base de datos `db` y espera a que el healthcheck reporte que está lista (`healthy`).
4. Inicia el backend, ejecuta automáticamente las migraciones (`python manage.py migrate`) y levanta el servidor de Django en `0.0.0.0:8000`.
5. Inicia el frontend de Vite en `0.0.0.0:5173`.

---

## 5. Verificación y Diagnóstico

### 5.1 Comprobar el estado de los contenedores

```powershell
docker ps
```
O con compose:
```powershell
docker compose ps
```

Deberás observar los tres contenedores con estado `Up` (y `db` con estado `Up (healthy)`):
- `campustrack_db` (0.0.0.0:3306->3306/tcp)
- `campustrack_backend` (0.0.0.0:8000->8000/tcp)
- `campustrack_frontend` (0.0.0.0:5173->5173/tcp)

### 5.2 Consultar los logs en tiempo real

```powershell
# Logs de todos los servicios
docker compose logs -f

# Logs específicos de un servicio
docker compose logs -f backend
docker compose logs -f db
docker compose logs -f frontend
```

---

## 6. URLs y Acceso a la Aplicación

- **Frontend (Aplicación Web React):**
  [http://localhost:5173](http://localhost:5173)
- **Backend API (Django):**
  [http://localhost:8000](http://localhost:8000)
- **Documentación Swagger UI:**
  [http://localhost:8000/swagger/](http://localhost:8000/swagger/)
- **Documentación ReDoc:**
  [http://localhost:8000/redoc/](http://localhost:8000/redoc/)
- **Panel de Administración de Django:**
  [http://localhost:8000/admin/](http://localhost:8000/admin/)

---

## 7. Comandos de Gestión y Mantenimiento

### 7.1 Crear superusuario administrador en el contenedor

Para acceder al Django Admin o gestionar usuarios con privilegios:

```powershell
docker compose exec backend python manage.py createsuperuser
```
O de manera automatizada:
```powershell
docker compose exec backend python -c "import os, django; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings'); django.setup(); from users.models import User; User.objects.create_superuser('admin', 'admin@campustrack.edu', 'AdminPassword123!', matricula='ADMIN001', first_name='Administrador', last_name='General') if not User.objects.filter(email='admin@campustrack.edu').exists() else print('Superusuario ya existe')"
```

### 7.2 Ejecutar migraciones manualmente

Aunque el contenedor backend ejecuta automáticamente `python manage.py migrate` al arrancar, se puede ejecutar en cualquier momento:

```powershell
docker compose exec backend python manage.py migrate
```

### 7.3 Ejecución de pruebas automatizadas

```powershell
docker compose exec backend python run_tests.py
```

---

## 8. Persistencia de Datos y Detención de Servicios

### 8.1 Detener servicios CONSERVANDO los datos (Uso habitual)

Para detener los contenedores sin perder la información almacenada en MySQL:

```powershell
docker compose down
```

O para detenerlos temporalmente:
```powershell
docker compose stop
```

Al volver a ejecutar `docker compose up -d`, los datos (usuarios, matrículas, registros) continuarán intactos porque residen en el volumen nombrado `mysql_data`.

### 8.2 Diferencia CRÍTICA: `docker compose down` vs `docker compose down -v`

| Comando | Acción sobre Contenedores | Acción sobre Redes | Acción sobre Volúmenes de Datos (`mysql_data`) |
|---|---|---|---|
| `docker compose down` | Detiene y elimina contenedores | Elimina la red virtual | **CONSERVA** los datos íntegros del volumen de MySQL |
| `docker compose down -v` | Detiene y elimina contenedores | Elimina la red virtual | **DESTRUYE** de forma irrevocable el volumen y toda la base de datos |

> **IMPORTANTE:** Nunca utilices `docker compose down -v` en un flujo regular de desarrollo o entrega, a menos que el objetivo explícito sea reiniciar completamente la base de datos desde cero borrando toda la información.

### 8.3 Comprobación de persistencia de MySQL

1. Con los contenedores activos, crea un usuario o superusuario.
2. Detén los servicios normalmente:
   ```powershell
   docker compose down
   ```
3. Vuelve a levantarlos:
   ```powershell
   docker compose up -d
   ```
4. Inicia sesión en el frontend o consulta la base de datos: el usuario continuará existiendo exitosamente.

---

## 9. Modo Local Alternativo (Sin Docker)

El proyecto mantiene retrocompatibilidad total para ejecutarse directamente en Visual Studio Code sin contenedores utilizando SQLite:

```powershell
# Backend (si no se configuran variables de entorno MySQL, usa SQLite por defecto)
.\venv\Scripts\Activate.ps1
cd backend
python manage.py migrate
python manage.py runserver 127.0.0.1:8000

# Frontend
cd frontend
npm install
npm run dev
```
