# 📁 ESTRUCTURA DEL PROYECTO - Plataforma Académica Backend

## Visualización Completa

```
plataforma_academica/
│
├── 📄 README.md                    # Documentación principal del proyecto
├── 📄 CONTRIBUTING.md              # Guía de contribución y desarrollo
├── 📄 requirements.txt              # Dependencias de Python (pip)
├── 📄 pyproject.toml               # Configuración del proyecto (setuptools, tools)
├── 📄 .gitignore                   # Archivos a ignorar en Git
├── 📄 .env                         # Variables de entorno (NO commitear)
├── 📄 .env.example                 # Ejemplo de variables de entorno
│
├── 📂 app/                         # Aplicación principal
│   ├── 📄 __init__.py              # Paquete Python
│   ├── 📄 main.py                  # Punto de entrada de FastAPI
│   ├── 📄 config.py                # Configuración global centralizada
│   │
│   ├── 📂 core/                    # 🔧 Utilidades y módulos core
│   │   ├── 📄 __init__.py
│   │   ├── 📄 security.py          # 🔐 Autenticación, JWT, hashing
│   │   ├── 📄 logging_config.py    # 📋 Configuración de logging
│   │   ├── 📄 exceptions.py        # ⚠️ Excepciones personalizadas
│   │   └── 📄 utils.py             # 🛠️ Funciones helper y utilidades
│   │
│   ├── 📂 db/                      # 📊 Base de Datos
│   │   ├── 📄 __init__.py
│   │   ├── 📄 base.py              # 🏗️ Base para modelos SQLAlchemy
│   │   ├── 📄 session.py           # 🔌 Configuración de sesiones DB
│   │   │
│   │   ├── 📂 models/              # 🔷 Modelos ORM
│   │   │   ├── 📄 __init__.py      # Registro de modelos
│   │   │   └── 📄 user.py          # Modelo User (ejemplo)
│   │   │
│   │   └── 📂 crud/                # 🔄 Operaciones CRUD
│   │       ├── 📄 __init__.py      # Registro de CRUDs
│   │       └── 📄 user_crud.py     # CRUD de usuarios
│   │
│   ├── 📂 schemas/                 # ✅ Validación con Pydantic
│   │   ├── 📄 __init__.py          # Registro de esquemas
│   │   └── 📄 user_schema.py       # Esquemas de usuario
│   │
│   ├── 📂 api/                     # 🌐 API REST
│   │   ├── 📄 __init__.py
│   │   │
│   │   └── 📂 v1/                  # API Versión 1
│   │       ├── 📄 __init__.py      # Registro de routers v1
│   │       ├── 📄 dependencies.py  # 📦 Dependencias compartidas
│   │       │
│   │       └── 📂 routes/          # 🛣️ Endpoints
│   │           ├── 📄 __init__.py
│   │           └── 📄 user_routes.py # Endpoints de usuarios
│   │
│   ├── 📂 agents/                  # 🤖 Agente de IA
│   │   ├── 📄 __init__.py
│   │   ├── 📄 agent_core.py        # 🧠 Núcleo del agente
│   │   │
│   │   ├── 📂 skills/              # 🎯 Funcionalidades del agente
│   │   │   ├── 📄 __init__.py
│   │   │   ├── 📄 skill_1.py       # Skill de ejemplo 1
│   │   │   └── 📄 skill_2.py       # Skill de ejemplo 2
│   │   │
│   │   └── 📂 prompts/             # 💬 Prompts para IA
│   │       └── 📄 fastapi_best_practices.txt
│   │
│   └── 📂 tests/                   # 🧪 Tests y testing
│       ├── 📄 __init__.py
│       ├── 📄 conftest.py          # Configuración de pytest
│       ├── 📄 test_users.py        # Tests de usuarios
│       └── 📄 test_agent.py        # Tests del agente
│
├── 📂 alembic/                     # 🔀 Migraciones BD
│   ├── 📄 env.py                   # Configuración de Alembic
│   ├── 📄 alembic.ini              # Archivo de config de Alembic
│   └── 📂 versions/                # 📜 Scripts de migración
│       ├── 📄 .gitkeep             # Mantiene carpeta en git
│       └── 📄 example_migration.py # Ejemplo de migración
│
└── 📂 logs/                        # 📋 Logs de la aplicación
    └── (creado en runtime)
```

---

## 📋 Descripción de Carpetas Principales

### `app/`
**Aplicación principal** - Contiene toda la lógica de negocio

- **main.py**: Punto de entrada, inicializa FastAPI
- **config.py**: Configuración centralizada (variables de entorno)

### `app/core/`
**Utilidades transversales** - Módulos usados en toda la aplicación

- **security.py**: JWT, hashing, autenticación
- **logging_config.py**: Logs estructurados
- **exceptions.py**: Excepciones custom
- **utils.py**: Funciones helper generales

### `app/db/`
**Acceso a datos** - Configuración y modelos ORM

- **base.py**: Base para todos los modelos
- **session.py**: Gestión de sesiones
- **models/**: Modelos SQLAlchemy (User, etc.)
- **crud/**: Operaciones CRUD (Create, Read, Update, Delete)

### `app/schemas/`
**Validación de datos** - Esquemas Pydantic

- Separa: Create, Update, Response
- Validación automática

### `app/api/v1/`
**Rutas de API** - Endpoints REST organizados por versión

- **dependencies.py**: Inyección de dependencias (auth, db)
- **routes/**: Endpoints agrupados por recurso

### `app/agents/`
**Agente de IA** - Lógica inteligente

- **agent_core.py**: Orquestación del agente
- **skills/**: Funcionalidades específicas
- **prompts/**: Prompts para LLM

### `app/tests/`
**Tests** - Testing con pytest

- **conftest.py**: Configuración y fixtures
- **test_*.py**: Tests de módulos específicos

### `alembic/`
**Migraciones de BD** - Control de versiones de esquema

- Usar `alembic revision` para crear migraciones
- `alembic upgrade/downgrade` para aplicar

---

## 🗂️ Flujo de Datos Típico

```
Request HTTP
    ↓
routes/user_routes.py (endpoint)
    ↓
dependencies.py (inyectar db, usuario actual)
    ↓
schemas/user_schema.py (validar request)
    ↓
db/crud/user_crud.py (operación BD)
    ↓
db/models/user.py (modelo SQLAlchemy)
    ↓
database
    ↓
(regresa)
schemas/user_schema.py (serializar response)
    ↓
Response HTTP 200
```

---

## 📌 Convenciones

| Elemento | Ubicación | Patrón |
|----------|-----------|--------|
| Modelos | `db/models/` | `{recurso}.py` - ej: `user.py` |
| Esquemas | `schemas/` | `{recurso}_schema.py` - ej: `user_schema.py` |
| CRUD | `db/crud/` | `{recurso}_crud.py` - ej: `user_crud.py` |
| Rutas | `api/v1/routes/` | `{recurso}_routes.py` - ej: `user_routes.py` |
| Tests | `tests/` | `test_{recurso}.py` - ej: `test_users.py` |
| Skills IA | `agents/skills/` | `{skill_name}.py` - ej: `skill_1.py` |
| Config | Raíz | `.env`, `config.py` |

---

## ✅ Checklist Estructura

- [x] Carpetas app/core, app/db, app/schemas, app/api creadas
- [x] Carpeta alembic con versiones
- [x] Archivos Python con __init__.py
- [x] Comentarios iniciales en módulos
- [x] Archivos de configuración (.env, .env.example)
- [x] Archivo requirements.txt organizado
- [x] Documentación README.md completa
- [x] Guía de contribución CONTRIBUTING.md
- [x] Configuración pytest conftest.py
- [x] Ejemplo de migración Alembic
- [x] .gitignore configurado
- [x] pyproject.toml con metadatos

---

## 🚀 Próximos Pasos

1. **Implementar modelos** en `app/db/models/`
2. **Crear esquemas Pydantic** en `app/schemas/`
3. **Implementar CRUD** en `app/db/crud/`
4. **Crear rutas/endpoints** en `app/api/v1/routes/`
5. **Implementar seguridad** en `app/core/security.py`
6. **Agregar tests** en `app/tests/`
7. **Configurar agente IA** en `app/agents/`

---

**Última actualización**: Marzo 2026
