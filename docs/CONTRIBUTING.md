# CONTRIBUIR - Guía de Desarrollo

## Estructura de Desarrollo

### 1. Configuración Inicial

```bash
# Clonar repositorio
git clone <url-repositorio>
cd plataforma_academica

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tus valores
```

### 2. Estructura de Carpetas

```
app/
├── main.py              # Punto de entrada
├── config.py            # Configuración
├── core/                # Utilidades core
├── db/                  # Acceso a datos
├── schemas/             # Validación (Pydantic)
├── api/v1/              # Rutas de API
├── agents/              # Lógica de IA
└── tests/               # Tests
```

## Mejores Prácticas

### Modelos y ORM

- Definir modelos en `app/db/models/`
- Hereda de `Base` desde `app/db/base.py`
- Siempre incluir timestamps: `created_at`, `updated_at`
- Usar tipos adecuados: `String`, `Integer`, `DateTime`, `Boolean`

```python
from sqlalchemy import Column, String, DateTime
from app.db.base import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

### Esquemas Pydantic

- Validar en `app/schemas/`
- Separar: `Create`, `Update`, `Response`
- Usar `field_validator` para lógica compleja

```python
from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8)

class UserResponse(BaseModel):
    id: int
    email: str
    
    class Config:
        from_attributes = True
```

### CRUD Operations

- Implementar en `app/db/crud/`
- Usar dependencias de FastAPI
- Retornar modelos Pydantic

```python
from sqlalchemy.orm import Session
from app.db.models.user import User
from app.schemas.user_schema import UserCreate

def create_user(db: Session, user: UserCreate) -> User:
    db_user = User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
```

### Rutas de API

- Organizadas por versión: `app/api/v1/routes/`
- Usar `APIRouter`
- Documentación automática con docstrings

```python
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.v1.dependencies import get_db

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserResponse)
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    """Crear nuevo usuario."""
    return crud.create_user(db, user)
```

### Testing

- Tests en `app/tests/`
- Usar pytest y pytest-asyncio
- Fixtures compartidas en `conftest.py`

```python
def test_create_user(client, db_session):
    """Test crear usuario."""
    response = client.post("/api/v1/users/", json={
        "email": "test@example.com",
        "password": "securepass123"
    })
    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"
```

## Flujo de Git

### Crear Rama

```bash
git checkout -b feature/nombre-descriptivo
# o
git checkout -b bugfix/descripcion-del-bug
```

### Hacer Commit

```bash
git add .
git commit -m "feat: descripción del cambio"
# Tipos: feat, fix, docs, style, refactor, test, chore
```

### Enviar Pull Request

```bash
git push origin feature/nombre-descriptivo
```

En GitHub/GitLab crear Pull Request con:
- Descripción clara
- Referencias #issues
- Screenshots si es UI
- Tests incluidos

## Comandos Útiles

### Ejecutar Servidor

```bash
uvicorn app.main:app --reload
# Acceso: http://localhost:8000
# Docs: http://localhost:8000/docs
```

### Ejecutar Tests

```bash
# Todos los tests
pytest

# Con cobertura
pytest --cov=app

# Test específico
pytest app/tests/test_users.py::test_create_user

# Modo verbose
pytest -v
```

### Migraciones de BD

```bash
# Crear migración
alembic revision --autogenerate -m "Descripción"

# Aplicar migraciones
alembic upgrade head

# Revertir última
alembic downgrade -1

# Ver estado
alembic current
```

### Linting y Formatting

```bash
# Format código
black app/

# Ordenar imports
isort app/

# Linting
flake8 app/

# Type checking
mypy app/
```

## Estándares de Código

### Nombres

- **Módulos**: `snake_case` (user_crud.py)
- **Clases**: `PascalCase` (UserCrud)
- **Funciones/variables**: `snake_case` (create_user)
- **Constantes**: `UPPER_CASE` (DATABASE_URL)

### Documentación

- Docstrings en todas las funciones públicas
- Comentarios para lógica compleja
- Type hints donde sea posible

```python
def create_user(db: Session, user: UserCreate) -> User:
    """
    Crear nuevo usuario en la base de datos.
    
    Args:
        db: Sesión de base de datos
        user: Datos del usuario a crear
        
    Returns:
        Usuario creado
        
    Raises:
        HTTPException: Si el email ya existe
    """
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email ya registrado")
    
    db_user = User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
```

## Seguridad

- ✅ Usar parameterized queries (SQLAlchemy)
- ✅ Hash contraseñas con bcrypt
- ✅ JWT para autenticación
- ✅ Validar input con Pydantic
- ✅ CORS configurado correctamente
- ✅ Rate limiting por implementar
- ✅ Variables sensibles en .env

## Performance

- Usar async/await donde sea posible
- Indexar campos de búsqueda frecuente
- Pagination en listados
- Cacheo de datos estáticos
- N+1 queries: usar relationships con eager loading

## Debugging

```python
import logging
logger = logging.getLogger(__name__)

logger.debug("Valor:", user_id)
logger.info("Usuario creado")
logger.warning("Advertencia aquí")
logger.error("Error en operación")
```

## Checklist Pre-Commit

- [ ] Código pasa tests
- [ ] Codigo formateado con black
- [ ] Imports organizados con isort
- [ ] Type hints agregados
- [ ] Docstrings actualizados
- [ ] Sin print() en código (usar logging)
- [ ] Variables sensibles en .env
- [ ] Tests nuevos para funcionalidad nueva
- [ ] Migraciones creadas si cambió schema

---

¡Gracias por contribuir! 🎉
