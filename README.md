# Flask CRUD Microservices con PostgreSQL y Autenticación 2FA

## 📋 Descripción

Esta es una aplicación web completa construida con Flask que implementa un sistema CRUD (Create, Read, Update, Delete) para gestión de usuarios y productos, utilizando PostgreSQL como base de datos y autenticación de dos factores (2FA) con Google Authenticator. La arquitectura está basada en microservicios con múltiples servicios independientes.

## ✨ Características

- **🔐 Sistema de Autenticación 2FA**: Login con usuario/contraseña + autenticación de dos factores usando TOTP (Time-based One-Time Password)
- **👥 Gestión de Usuarios**: CRUD completo para usuarios con roles (admin/user)
- **📦 Gestión de Productos**: CRUD completo para productos
- **🎛️ Panel de Administración**: Interfaz web para administradores
- **🏗️ Arquitectura de Microservicios**: Servicios independientes y escalables
- **🗄️ Doble Base de Datos**: PostgreSQL con dos bases de datos separadas
- **🐳 Contenedorización**: Docker y Docker Compose para fácil despliegue
- **🔒 Seguridad**: Autenticación robusta con códigos QR para configuración 2FA

## 🛠️ Tecnologías Utilizadas

- **Backend**: Flask (Python)
- **Base de Datos**: PostgreSQL
- **ORM**: SQLAlchemy
- **Autenticación 2FA**: PyOTP
- **Contenedores**: Docker & Docker Compose
- **Frontend**: HTML/CSS/JavaScript
- **Generación QR**: qrcode + Pillow


## 📁 Estructura del Proyecto

```
├── app.py                 # 👥 Servicio de gestión de usuarios (puerto 5000)
├── app2.py                # 📦 Servicio de gestión de productos (puerto 5001)
├── app_login.py           # 🔐 Servicio de autenticación con 2FA (puerto 5002)
├── app_gauth.py           # 🧪 Servicio de pruebas para Google Authenticator (puerto 5003)
├── models.py              # 📋 Modelo de datos para usuarios
├── models2.py             # 📋 Modelo de datos para productos
├── config.py              # ⚙️ Configuración de base de datos principal
├── config2.py             # ⚙️ Configuración de base de datos secundaria
├── requirements.txt       # 📦 Dependencias de Python
├── docker-compose.yml     # 🐳 Configuración de servicios Docker
├── Dockerfile            # 🐳 Imagen Docker para los servicios
├── example.txt           # 📝 Ejemplos de comandos cURL para API
└── templates/
    ├── login.html        # 🔐 Página de login con 2FA
    ├── products.html     # 📦 Página de visualización de productos
    ├── admin.html        # 🎛️ Panel de administración
    └── gauth_test.html   # 🧪 Página de pruebas para 2FA
```

## 🚀 Servicios y Puertos

| Servicio | Puerto | Descripción | Base de Datos |
|----------|--------|-------------|---------------|
| **Users API** | 5000 | Gestión de usuarios (CRUD) | PostgreSQL (5432) |
| **Products API** | 5001 | Gestión de productos (CRUD) | PostgreSQL (5434) |
| **Login Service** | 5002 | Autenticación y 2FA | PostgreSQL (5432) |
| **Auth Test** | 5003 | Pruebas de Google Authenticator | - |

## 🔧 Instalación y Configuración

### Prerrequisitos

- Docker
- Docker Compose
- Python 3.8+ (para desarrollo local)

### 🐳 Instalación con Docker (Recomendado)

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd ejemploCRUD_flask_Postgres
   ```

2. **Ejecutar con Docker Compose**
   ```bash
   docker-compose up --build
   ```

3. **Acceder a los servicios**
   - Panel de Login: http://localhost:5002
   - API de Usuarios: http://localhost:5000
   - API de Productos: http://localhost:5001
   - Pruebas 2FA: http://localhost:5003

### 💻 Instalación Local

1. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configurar PostgreSQL**
   - Crear dos bases de datos: `mydatabase` y `mydatabase2`
   - Actualizar credenciales en `config.py` y `config2.py`

3. **Ejecutar servicios**
   ```bash
   # Terminal 1 - Usuarios
   python app.py
   
   # Terminal 2 - Productos
   python app2.py
   
   # Terminal 3 - Login
   python app_login.py
   
   # Terminal 4 - Pruebas 2FA
   python app_gauth.py
   ```

## 📖 Uso de la API

### 👥 API de Usuarios (Puerto 5000)

**Crear usuario**
```bash
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{
    "username": "pablo",
    "password": "1234",
    "email": "pablo@example.com",
    "role": "user"
  }'
```

**Listar usuarios**
```bash
curl http://localhost:5000/users
```

**Eliminar usuario**
```bash
curl -X DELETE http://localhost:5000/users/1
```

### 📦 API de Productos (Puerto 5001)

**Crear producto**
```bash
curl -X POST http://localhost:5001/products \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Huevos",
    "description": "Huevos frescos",
    "price": 100.56
  }'
```

**Actualizar producto**
```bash
curl -X PUT http://localhost:5001/products/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jugo",
    "description": "Jugo natural 1L",
    "price": 200.56
  }'
```

## 🔐 Configuración de Autenticación 2FA

1. **Acceder al servicio de pruebas**: http://localhost:5003
2. **Generar código QR** para configurar Google Authenticator
3. **Escanear código QR** con la app Google Authenticator
4. **Usar códigos TOTP** para autenticación en http://localhost:5002

## 🗄️ Base de Datos

### Esquema de Usuarios (mydatabase)
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    password VARCHAR(120) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    role VARCHAR(20) NOT NULL
);
```

### Esquema de Productos (mydatabase2)
```sql
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL
);
```

