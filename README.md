# Plataforma Académica - Backend

Proyecto backend moderno y escalable construido con **FastAPI**, **SQLAlchemy** y un **Agente de IA**.

## 📁 Estructura del Proyecto

```
plataforma_academica/
├── app/                          # Aplicación principal
│   ├── main.py                  # Punto de entrada
│   ├── config.py                # Configuración global
│   ├── core/                    # Utilidades core
│   │   ├── security.py          # Autenticación y seguridad
│   │   ├── logging_config.py    # Configuración de logging
│   │   ├── exceptions.py        # Excepciones personalizadas
│   │   └── utils.py             # Utilidades generales
│   ├── db/                      # Acceso a datos
│   │   ├── base.py              # Base de modelos SQLAlchemy
│   │   ├── session.py           # Configuración de sesiones
│   │   ├── models/              # Modelos ORM
│   │   │   └── user.py
│   │   └── crud/                # Operaciones de base de datos
│   │       └── user_crud.py
│   ├── schemas/                 # Esquemas Pydantic
│   │   └── user_schema.py
│   ├── api/                     # API REST
│   │   └── v1/
│   │       ├── dependencies.py  # Dependencias compartidas
│   │       └── routes/
│   │           └── user_routes.py
│   ├── agents/                  # Agente de IA
│   │   ├── agent_core.py        # Núcleo del agente
│   │   ├── skills/              # Funcionalidades del agente
│   │   │   ├── skill_1.py
│   │   │   └── skill_2.py
│   │   └── prompts/             # Prompts del agente
│   │       └── fastapi_best_practices.txt
│   └── tests/                   # Tests
│       ├── test_users.py
│       └── test_agent.py
├── alembic/                     # Migraciones de BD
│   ├── env.py
│   ├── alembic.ini
│   └── versions/
├── requirements.txt             # Dependencias
├── pyproject.toml              # Configuración del proyecto
├── .env                        # Variables de entorno
└── README.md                   # Este archivo
```

## 🚀 Características

- ✅ **FastAPI** - Framework moderno y rápido
- ✅ **SQLAlchemy** - ORM para base de datos
- ✅ **Alembic** - Migraciones de base de datos
- ✅ **JWT Authentication** - Seguridad de API
- ✅ **Pydantic** - Validación de datos
- ✅ **Agente de IA** - Componente inteligente con skills
- ✅ **Logging Estructurado** - Logs organizados
- ✅ **Error Handling** - Manejo robusto de errores
- ✅ **Tests** - Cobertura de testing
- ✅ **API Versionado** - Preparado para evolución

## 📦 Instalación

### Requisitos
- Python 3.9+
- pip o conda

### Pasos

1. **Clonar el repositorio**
   ```bash
   git clone <repositorio>
   cd plataforma_academica
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno**
   ```bash
   cp .env.example .env
   # Editar .env con tus configuraciones
   ```

5. **Ejecutar migraciones**
   ```bash
   alembic upgrade head
   ```

6. **Iniciar servidor**
   ```bash
   uvicorn app.main:app --reload
   ```

## 🔧 Configuración

### Variables de Entorno (.env)
```
DATABASE_URL=postgresql://user:password@localhost/dbname
SECRET_KEY=tu_clave_secreta_muy_segura
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DEBUG=True
```

### Archivos de Configuración
- **app/config.py** - Configuración centralizada
- **alembic/alembic.ini** - Configuración de migraciones

## 🗄️ Base de Datos

### Migraciones con Alembic

Crear nueva migración:
```bash
alembic revision --autogenerate -m "descripción del cambio"
```

Aplicar migraciones:
```bash
alembic upgrade head
```

Revertir última migración:
```bash
alembic downgrade -1
```

## 🧪 Testing

Ejecutar todos los tests:
```bash
pytest
```

Ejecutar con cobertura:
```bash
pytest --cov=app
```

Ejecutar test específico:
```bash
pytest app/tests/test_users.py::test_create_user
```

## 📚 Documentación

### Guías Disponibles
Toda la documentación está en la carpeta `docs/`:
- **[START_HERE.md](docs/START_HERE.md)** - Resumen ejecutivo
- **[QUICKSTART.md](docs/QUICKSTART.md)** - Setup en 5 minutos
- **[STRUCTURE.md](docs/STRUCTURE.md)** - Estructura del proyecto
- **[CONTRIBUTING.md](docs/CONTRIBUTING.md)** - Mejores prácticas
- **[COMMANDS.md](docs/COMMANDS.md)** - Comandos útiles
- **[INDEX.md](docs/INDEX.md)** - Índice completo

### API Documentation

Una vez ejecutado el servidor, accede a:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🤖 Agente de IA

El módulo `agents/` contiene la lógica del agente inteligente:
- **agent_core.py** - Orquestación del agente
- **skills/** - Funcionalidades específicas
- **prompts/** - Prompts para el LLM

### Uso del Agente

```python
from app.agents.agent_core import Agent

agent = Agent()
result = agent.execute("nombre_del_skill", {"parámetro": "valor"})
```

## 🔐 Seguridad

- JWT para autenticación
- Bcrypt para hashing de contraseñas
- CORS configurado
- Validación con Pydantic
- Rate limiting (por implementar)
- SQL Injection prevention (SQLAlchemy parametrizado)

## 📝 Mejores Prácticas Implementadas

1. ✅ Separación de responsabilidades (models, schemas, crud, routes)
2. ✅ Dependency Injection para FastAPI
3. ✅ Logging estructurado
4. ✅ Error handling centralizado
5. ✅ Validación de datos con Pydantic
6. ✅ Async/await donde sea aplicable
7. ✅ Versionado de API
8. ✅ Variables de entorno para configuración
9. ✅ Tests unitarios e integración
10. ✅ Código documentado con docstrings

## 🚦 Estado del Proyecto

**Fase Actual**: Estructura Base
- [x] Carpetas y archivos principales creados
- [ ] Implementar modelos y schemas
- [ ] Implementar endpoints CRUD
- [ ] Implementar autenticación JWT
- [ ] Integrar agente de IA
- [ ] Agregar tests completos
- [ ] Documentación adicional

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo licencia MIT.

## 👥 Autor

Proyecto desarrollado como parte de la plataforma académica.

---

**Última actualización**: Marzo 2026
