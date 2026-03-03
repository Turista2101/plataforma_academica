# ⚡ QUICK START - Comienza en 5 minutos

## 1️⃣ Requisitos
- Python 3.9+
- pip o conda
- PostgreSQL (o SQLite para desarrollo)

## 2️⃣ Instalación

### Windows (PowerShell/CMD)
```bash
# Crear entorno virtual
python -m venv venv
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar entorno
copy .env.example .env
# Editar .env con tus valores

# Ejecutar servidor
uvicorn app.main:app --reload
```

### macOS/Linux
```bash
# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar entorno
cp .env.example .env
# Editar .env con tus valores

# Ejecutar servidor
uvicorn app.main:app --reload
```

## 3️⃣ Acceso a la API

Una vez ejecutado el servidor:

- 📖 **Documentación Swagger**: http://localhost:8000/docs
- 📚 **Documentación ReDoc**: http://localhost:8000/redoc
- 🔗 **API**: http://localhost:8000/api/v1/

## 4️⃣ Primeros comandos

### Crear base de datos
```bash
# Inicializar alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### Ejecutar tests
```bash
pytest
pytest --cov=app  # con cobertura
```

### Formatear código
```bash
black app/
isort app/
flake8 app/
```

## 5️⃣ Crear tu primer endpoint

### 1. Crear modelo en `app/db/models/post.py`
```python
from sqlalchemy import Column, Integer, String, DateTime
from app.db.base import Base
from datetime import datetime

class Post(Base):
    __tablename__ = "posts"
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    content = Column(String(5000))
    created_at = Column(DateTime, default=datetime.utcnow)
```

### 2. Crear schema en `app/schemas/post_schema.py`
```python
from pydantic import BaseModel

class PostCreate(BaseModel):
    title: str
    content: str

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    
    class Config:
        from_attributes = True
```

### 3. Crear CRUD en `app/db/crud/post_crud.py`
```python
from sqlalchemy.orm import Session
from app.db.models.post import Post
from app.schemas.post_schema import PostCreate

def create_post(db: Session, post: PostCreate) -> Post:
    db_post = Post(**post.dict())
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

def get_posts(db: Session, skip: int = 0, limit: int = 10) -> list[Post]:
    return db.query(Post).offset(skip).limit(limit).all()
```

### 4. Crear rutas en `app/api/v1/routes/post_routes.py`
```python
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.v1.dependencies import get_db
from app.db.crud import post_crud
from app.schemas.post_schema import PostCreate, PostResponse

router = APIRouter(prefix="/posts", tags=["posts"])

@router.post("/", response_model=PostResponse)
def create_post(post: PostCreate, db: Session = Depends(get_db)):
    """Crear nuevo post"""
    return post_crud.create_post(db, post)

@router.get("/", response_model=list[PostResponse])
def list_posts(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """Listar posts con paginación"""
    return post_crud.get_posts(db, skip, limit)
```

### 5. Registrar ruta en `app/main.py`
```python
from fastapi import FastAPI
from app.api.v1.routes import post_routes

app = FastAPI()
app.include_router(post_routes.router, prefix="/api/v1")
```

### 6. Crear migración
```bash
alembic revision --autogenerate -m "Add posts table"
alembic upgrade head
```

## 6️⃣ Variables de entorno importantes

```bash
# Base de datos
DATABASE_URL=postgresql://user:password@localhost/plataforma_academica

# Seguridad
SECRET_KEY=tu_clave_segura_aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# API
DEBUG=True
LOG_LEVEL=INFO
```

## 7️⃣ Estructura típica de un módulo

```
nueva_caracteristica/
├── models/
│   └── nueva_caracteristica.py     # Modelo ORM
├── schemas/
│   └── nueva_caracteristica_schema.py  # Validación Pydantic
├── crud/
│   └── nueva_caracteristica_crud.py    # Operaciones BD
├── api/v1/routes/
│   └── nueva_caracteristica_routes.py  # Endpoints
└── tests/
    └── test_nuevas_caracteristicas.py # Tests
```

## 8️⃣ Estructura de un request CRUD típico

```
POST /api/v1/users/
{
  "email": "user@example.com",
  "password": "securepass123",
  "full_name": "John Doe"
}

Response:
{
  "id": 1,
  "email": "user@example.com",
  "full_name": "John Doe",
  "created_at": "2024-03-01T10:30:00"
}
```

## 9️⃣ Comandos Git útiles

```bash
# Crear rama nueva
git checkout -b feature/mi-nueva-feature

# Ver cambios
git status
git diff

# Hacer commit
git add .
git commit -m "feat: añadir nueva característica"

# Subir cambios
git push origin feature/mi-nueva-feature
```

## 🔟 Troubleshooting

### Error: "No module named 'app'"
```bash
# Asegúrate que estás en la raíz del proyecto
cd plataforma_academica
# Y que el entorno virtual está activado
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate  # Windows
```

### Error: "psycopg2: no module named psycopg2"
```bash
pip install psycopg2-binary
# o usa SQLite en desarrollo
DATABASE_URL=sqlite:///./test.db
```

### Error de migración
```bash
# Revertir última migración
alembic downgrade -1

# Ver estado de migraciones
alembic current
alembic branches
```

### Tests fallando
```bash
# Ejecutar con más verbosidad
pytest -v -s

# Saltarse un test
@pytest.mark.skip(reason="razón aquí")
def test_algo():
    pass
```

---

## 📞 Soporte

- 📖 Documentación: Ver [README.md](README.md)
- 📋 Estructura: Ver [STRUCTURE.md](STRUCTURE.md)
- 🤝 Contribucion: Ver [CONTRIBUTING.md](CONTRIBUTING.md)
- 🐛 Issues: Abrir en GitHub/GitLab

---

¡Listo! 🚀 Tu backend FastAPI está listo para desarrollar.
