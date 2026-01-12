# FastAPI Backend Demo

Una demostración profesional de API backend construida con **FastAPI** y **PostgreSQL**, diseñada para mostrar arquitectura limpia y mejores prácticas para portafolios de desarrolladores backend/full-stack junior.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-blue)
![Docker](https://img.shields.io/badge/Docker-enabled-blue)

---

## 🎯 Descripción del Proyecto

Este proyecto demuestra una API backend lista para producción con:
- **Diseño de API RESTful** siguiendo las mejores prácticas
- **Autenticación basada en JWT** para acceso seguro
- **Base de datos PostgreSQL** con ORM SQLAlchemy
- **Arquitectura limpia** con separación de responsabilidades (modelos, esquemas, servicios, routers)
- **Entorno dockerizado** para fácil despliegue
- **Documentación API auto-generada** mediante Swagger/OpenAPI

Este es un proyecto de portafolio inspirado en sistemas backend del mundo real, mostrando habilidades esenciales para roles de desarrollo backend y full-stack.

---

## 🛠 Stack Tecnológico

| Tecnología | Propósito |
|------------|---------|
| **Python 3.11** | Lenguaje de programación |
| **FastAPI** | Framework web moderno y rápido |
| **SQLAlchemy** | Toolkit SQL y ORM |
| **PostgreSQL** | Base de datos relacional |
| **JWT (python-jose)** | Autenticación basada en tokens |
| **Passlib (bcrypt)** | Hash de contraseñas |
| **Docker & Docker Compose** | Contenedorización |
| **Uvicorn** | Servidor ASGI |

---

## 📁 Estructura del Proyecto

```
fastapi-backend-demo/
│
├── app/
│   ├── main.py                 # Punto de entrada de la aplicación FastAPI
│   ├── database.py             # Configuración de base de datos y sesión
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py             # Modelo de base de datos de usuario
│   │   └── task.py             # Modelo de base de datos de tareas
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py             # Esquemas Pydantic para validación
│   │   └── task.py             # Esquemas Pydantic para tareas
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py             # Endpoints de autenticación
│   │   ├── users.py            # Endpoints de usuario
│   │   └── tasks.py            # Endpoints de gestión de tareas
│   ├── services/
│   │   ├── auth_service.py     # Lógica de negocio de autenticación
│   │   ├── user_service.py     # Lógica de negocio de usuario
│   │   └── task_service.py     # Lógica de negocio de tareas
│   └── core/
│       ├── config.py           # Gestión de configuración
│       └── security.py         # Utilidades JWT y contraseñas
│
├── requirements.txt            # Dependencias de Python
├── Dockerfile                  # Configuración de imagen Docker
├── docker-compose.yml          # Configuración multi-contenedor
├── .env.example                # Plantilla de variables de entorno
├── .gitignore                  # Reglas de Git ignore
└── README.md                   # Documentación del proyecto
```

---

## ✨ Características

### 🔐 Autenticación
- **Registro de Usuario** (`POST /auth/register`)
  - Validación de email
  - Hash de contraseñas con bcrypt
  - Prevención de emails duplicados

- **Login de Usuario** (`POST /auth/login`)
  - Generación de tokens JWT
  - Manejo de expiración de tokens (por defecto: 30 minutos)
  - Compatible con flujo de contraseña OAuth2

### 👤 Gestión de Usuarios
- **Obtener Usuario Actual** (`GET /users/me`)
  - Endpoint protegido que requiere autenticación
  - Retorna el perfil del usuario autenticado

### ✅ Gestión de Tareas (Tasks)
- **Crear Tarea** (`POST /tasks`)
  **Modelo de Usuario** con:
  - `id` (Clave Primaria)
  - `email` (Único, Indexado)
  - `hashed_password`
  - `is_active` (Booleano)
  - `created_at` (Marca de tiempo)
  - Relación: Un usuario tiene muchas tareas

- **Modelo de Tarea** con:
  - `id` (Clave Primaria)
  - `title` (String, requerido)
  - `description` (Text, opcional)
  - `completed` (Boolean, default: false)
  - `user_id` (Clave Foránea → users.id)
  - `created_at` y `updated_at` (Marcas de tiempo)
  - Relación: Una tarea pertenece a un usuario
  - Cascade delete: Eliminar usuario elimina sus tareasimit`)
  - Filtrado por estado de completitud (`completed=true/false`)

- **Obtener Tarea** (`GET /tasks/{task_id}`)
  - Retorna una tarea específica
  - Valida ownership (403 si no es del usuario, 404 si no existe)

- **Actualizar Tarea** (`PUT /tasks/{task_id}`)
  - Actualiza título, descripción o estado de completitud
  - Actualización parcial (campos opcionales)
  - Solo el propietario puede actualizar

- **Eliminar Tarea** (`DELETE /tasks/{task_id}`)
  - Elimina una tarea
  - Solo el propietario puede eliminar

- **Estadísticas** (`GET /tasks/stats`)
  - Total de tareas, completadas, pendientes
  - Porcentaje de completitud

### 📊 Base de Datos
- PostgreSQL con ORM SQLAlchemy
- Modelo de Usuario con:
  - `id` (Clave Primaria)
  - `email` (Único, Indexado)
  - `hashed_password`
  - `is_active` (Booleano)
  - `created_at` (Marca de tiempo)

---

## 🚀 Comenzando

### Prerequisitos
- **Docker** y **Docker Compose** instalados
- ¡No se necesitan otras dependencias! 🎉

### Instalación y Ejecución

1. **Clonar el repositorio**
   ```bash
   git clone <repository-url>
   cd fastapi-backend-demo
   ```

2. **Crear archivo de entorno (opcional)**
   ```bash
   cp .env.example .env
   ```
   Edita `.env` para personalizar la configuración (credenciales de base de datos, clave secreta, etc.)

3. **Construir y ejecutar con Docker Compose**
   ```bash
   docker-compose up --build
   ```

4. **Acceder a la aplicación**
   - **API**: http://localhost:8000
   - **Documentación Interactiva (Swagger)**: http://localhost:8000/docs
   - **Documentación Alternativa (ReDoc)**: http://localhost:8000/redoc

La aplicación automáticamente:
- Iniciará la base de datos PostgreSQL
- Creará las tablas de la base de datos
- Lanzará el servidor FastAPI con recarga automática

---

## 📚 Documentación de la API

### Endpoints de Autenticación

#### Registrar Usuario
```http
POST /auth/register
Content-Type: application/json

{
  "email": "usuario@ejemplo.com",
  "password": "contraseñasegura123"
}
```

**Respuesta (201 Created):**
```json
{
  "id": 1,
  "email": "usuario@ejemplo.com",
  "is_active": true,
  "created_at": "2026-01-12T10:30:00.000Z"
}
```

#### Login
```http
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=usuario@ejemplo.com&password=contraseñasegura123
```

**Respuesta (200 OK):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

### Endpoints de Usuario

#### Obtener Usuario Actual
```http
GET /users/me
Authorization: Bearer <access_token>
```
Endpoints de Tareas

#### Crear Tarea
```http
POST /tasks
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "title": "Completar documentación",
  "description": "Escribir la documentación del proyecto"
}
```

**Respuesta (201 Created):**
```json
{
  "id": 1,
  "title": "Completar documentación",
  "description": "Escribir la documentación del proyecto",
  "completed": false,
  "created_at": "2026-01-12T20:00:00.000Z",
  "updated_at": "2026-01-12T20:00:00.000Z"
}
```

#### Listar Tareas del Usuario
```http
GET /tasks?completed=false&skip=0&limit=10
Authorization: Bearer <access_token>
```

**Respuesta (200 OK):**
```json
[
  {
    "id": 1,
    "title": "Completar documentación",
    "description": "Escribir la documentación del proyecto",
    "completed": false,
    "created_at": "2026-01-12T20:00:00.000Z",
    "updated_at": "2026-01-12T20:00:00.000Z"
  }
]
```

#### Actualizar Tarea
```http
PUT /tasks/1
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "completed": true
}
```

#### Eliminar Tarea
```http
DELETE /tasks/1
Authorization: Bearer <access_token>
```

**Respuesta (204 No Content)**

#### Obtener Estadísticas
```http
GET /tasks/stats
Authorization: Bearer <access_token>
```

**Respuesta (200 OK):**
```json
{
  "total": 10,
  "completed": 7,
  "pending": 3,
  "completion_rate": 70.0
}
```

### 
**Respuesta (200 OK):**
```json
{
  "id": 1,
  "email": "usuario@ejemplo.com",
  "is_active": true,
  "created_at": "2026-01-12T10:30:00.000Z"
}
```

### Documentación Interactiva
Visita http://localhost:8000/docs para explorar y probar todos los endpoints interactivamente usando Swagger UI.

---

## 🧪 Probando la API

### Usando cURL

**Registrar un usuario:**
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"email":"prueba@ejemplo.com","password":"prueba123456"}'
```

**Login:**
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=prueba@ejemplo.com&password=prueba123456"
```

**Obtener usuario actual (reemplazar TOKEN):**
```bash
curl -X GET "http://localhost:8000/users/me" \
  -H "Authorization: Bearer <TOKEN>"
```

### Usando Swagger UI
1. Ve a http://localhost:8000/docs y relaciones
- ✅ Autenticación y autorización JWT
- ✅ Seguridad multiusuario (aislamiento de datos)
- ✅ CRUD completo con validación de ownershipze" (arriba a la derecha)
3. Registra un usuario mediante `/auth/register`
4. Inicia sesión mediante `/auth/login` y copia el token
5. Pega el token en el diálogo de autorización
6. Prueba los endpoints protegidos como `/users/me`

---

## 🔧 Configuración

La configuración se gestiona mediante variables de entorno. Consulta [.env.example](.env.example) para todas las opciones.

### Variables de Entorno Clave

| Variable | Descripción | Por Defecto |
|----------|-------------|-------------|
| `DATABASE_URL` | Cadena de conexión PostgreSQL | `postgresql://postgres:postgres@db:5432/fastapi_demo` |
| `SECRET_KEY` | Clave de firma JWT (¡cambiar en producción!) | `your-super-secret-key...` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Tiempo de expiración del token | `30` |
| `DEBUG` | Habilitar modo debug | `False` |

**🚨 Nota de Seguridad:** ¡Siempre cambia `SECRET_KEY` en producción! Generar con:
```bash
openssl rand -hex 32
```

---

## 🐳 Servicios Docker

### Servicio API
- Construido desde `Dockerfile`
- Expone puerto `8000`
- Recarga automática en cambios de código (modo desarrollo)

### Servicio de Base de Datos
- PostgreSQL 15 Alpine
- Almacenamiento persistente mediante volumen Docker
- Health checks habilitados

### Comandos

```bash
# Iniciar servicios
docker-compose up

# Iniciar en segundo plano
docker-compose up -d

# Reconstruir contenedores
docker-compose up --build

# Detener servicios
docker-compose down

# Ver logs
docker-compose logs -f api

# Acceder a la base de datos
docker-compose exec db psql -U postgres -d fastapi_demo
```

---

## 📖 Recursos de Aprendizaje

Este proyecto demuestra conceptos de:
- [Documentación de FastAPI](https://fastapi.tiangolo.com/)
- [Tutorial de SQLAlchemy ORM](https://docs.sqlalchemy.org/en/20/tutorial/)
- [Mejores Prácticas de Autenticación JWT](https://jwt.io/introduction)
- [Guías de Diseño de API REST](https://restfulapi.net/)

---

## 🎓 Notas del Portafolio

**Este es un proyecto de demostración** creado para mostrar habilidades de desarrollo backend, incluyendo:
- ✅ Arquitectura de código limpio
- ✅ Separación de responsabilidades (patrón similar a MVC)
- ✅ Diseño de API RESTful
- ✅ Modelado de base de datos con ORMs
- ✅ Autenticación y autorización
- ✅ Contenedorización Docker
- ✅ Documentación profesional

El proyecto está inspirado en sistemas backend del mundo real pero simplificado para propósitos de portafolio. En sistemas de producción, adicionalmente implementarías:
- Manejo exhaustivo de errores y logging
- Validación y sanitización de entradas
- Rate limiting y throttling
- Migraciones de base de datos (Alembic)
- Pruebas unitarias e de integración
- Pipelines CI/CD
- Configuraciones específicas por entorno
- Monitoreo y observabilidad

---

## 📝 Licencia

Este proyecto es open source y está disponible para propósitos educativos y de portafolio.

---

## 🤝 Contribuciones

Este es un proyecto de portafolio, ¡pero sugerencias y mejoras son bienvenidas! No dudes en abrir issues o enviar pull requests.

---

## 👤 Autor

Matias Jofré Rojas.

---

## 🙏 Agradecimientos

Construido con inspiración de la documentación oficial de FastAPI y patrones modernos de arquitectura backend.


