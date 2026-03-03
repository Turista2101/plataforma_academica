# COPILOT_INSTRUCTIONS - Plataforma Académica Backend

## 1. Propósito del Documento

Este archivo define las reglas obligatorias que Copilot debe seguir al generar código para el backend de la Plataforma Académica. Todas las sugerencias, completaciones y generaciones de código deben adherirse estrictamente a estos estándares. El no cumplimiento resultará en rechazo del código en revisión.

---

## 2. Arquitectura del Proyecto

### Principio General: Clean Architecture

El proyecto implementa **Clean Architecture** con separación clara de responsabilidades en capas independientes.

### Capas de la Arquitectura

#### **Capa de Presentación (routers)**
- **Ubicación**: `app/api/v1/routes/`
- **Responsabilidad**: Recibir solicitudes HTTP, validar entrada, delegar a servicios
- **Prohibición**: Acceso directo a base de datos o lógica de negocio
- **Composición**: Solo validación básica y routing

#### **Capa de Servicios (services)**
- **Responsabilidad**: Lógica de negocio, orquestación, validaciones complejas
- **Interacción**: Comunica con repositories y otros servicios
- **Regla**: SIN acceso directo a base de datos

#### **Capa de Repositorio (repositories)**
- **Responsabilidad**: Abstracción de datos, operaciones CRUD, consultas
- **Ubicación**: `app/db/crud/`
- **Regla**: Única capa que accede a la base de datos
- **Patrón**: Repository Pattern para desacoplamiento

#### **Capa de Modelos (models)**
- **Ubicación**: `app/db/models/`
- **Responsabilidad**: Representación ORM de tablas, con los atributos y relaciones
- **Regla**: Sin lógica de negocio, solo definición de estructura

#### **Capa de Esquemas (schemas)**
- **Ubicación**: `app/schemas/`
- **Responsabilidad**: Validación y serialización de datos con Pydantic
- **Tipos**: Request, Response, para entrada/salida de API
- **Regla**: Tipado explícito y validaciones de Pydantic

#### **Capa de Configuración (core & config)**
- **Ubicación**: `app/core/` y `app/config.py`
- **Responsabilidad**: Variables de entorno, constantes, configuración global
- **Contenido**: `security.py`, `exceptions.py`, `logging_config.py`, `utils.py`

### Flujo Obligatorio de Datos

```
Solicitud HTTP → Router → Service → Repository → BD
Respuesta: BD → Repository → Service → Router → HTTP Response
```

### Reglas de Acceso

| Capa | Puede acceder a | Prohibido |
|------|--------|-----------|
| Router | Services, Schemas | BD, Models directos |
| Service | Repositories, Services, Schemas, Config | BD directa |
| Repository | Models, BD, Config | Lógica de negocio |
| Model | Base de datos | Lógica aplicativa |

---

## 3. Estándares de Código

### 3.1 Tipado Explícito (Obligatorio)

Toda variable, parámetro y retorno debe tener tipo explícito:

```python
# ✓ Correcto
async def get_user(user_id: int) -> User:
    pass

def calculate_total(items: list[Item]) -> float:
    total: float = sum(item.price for item in items)
    return total

# ✗ Incorrecto
async def get_user(user_id):
    pass
```

### 3.2 Async/Await (Obligatorio)

Todas las operaciones de I/O deben usar async/await:

```python
# ✓ Correcto
@router.get("/users/{user_id}")
async def get_user(user_id: int, db: Session = Depends(get_db)) -> UserResponse:
    user = await user_service.get_user(user_id)
    return user

# ✗ Incorrecto
@router.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = user_service.get_user(user_id)
    return user
```

### 3.3 Validación con Pydantic

Usar modelos Pydantic para toda validación de entrada/salida:

```python
# ✓ Correcto
class UserCreateRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")
    age: int = Field(..., ge=0, le=150)

# ✗ Incorrecto
@router.post("/users")
async def create_user(name: str, email: str, age: int):
    if not name:
        raise ValueError("Name required")
    pass
```

### 3.4 Principios SOLID

- **S**ingle Responsibility: Una clase/función, una razón para cambiar
- **O**pen/Closed: Abierto para extensión, cerrado para modificación
- **L**iskov: Subclases deben sustituir superclases sin romper el flujo
- **I**nterface Segregation: Interfaces específicas, no genéricas
- **D**ependency Inversion: Inyección de dependencias, no hardcoding

### 3.5 Código Limpio y Legible

- Máximo 80 caracteres por línea
- Funciones ≤ 20 líneas
- Nombres descriptivos
- Comentarios solo para "por qué", no "qué"
- No duplicación de código

### 3.6 Responsabilidad Única

```python
# ✓ Correcto
async def validate_email(email: str) -> bool:
    """Valida formato de email."""
    return "@" in email and "." in email

async def send_welcome_email(email: str) -> None:
    """Envía correo de bienvenida."""
    if not validate_email(email):
        raise ValueError(f"Email inválido: {email}")
    await email_service.send(email, "Welcome", template="welcome")

# ✗ Incorrecto
async def process_user(name: str, email: str) -> None:
    """Valida email, registra usuario y envía correo."""
    if "@" not in email:
        raise ValueError("Invalid email")
    user = await db.create_user(name, email)
    await send_email(email)
    await log_event(f"User {name} created")
    return user
```

---

## 4. Convenciones de Nombres

### Variables y Archivos: snake_case

```python
# ✓ Correcto
user_id: int = 1
total_amount: float = 100.50
file_name: str = "report.pdf"

# ✗ Incorrecto
userId: int = 1
totalAmount: float = 100.50
fileName: str = "report.pdf"
```

### Clases: PascalCase

```python
# ✓ Correcto
class UserRepository:
    pass

class UserCreateRequest(BaseModel):
    pass

# ✗ Incorrecto
class user_repository:
    pass

class userCreateRequest(BaseModel):
    pass
```

### Nombres Descriptivos en Inglés

```python
# ✓ Correcto
async def get_active_users() -> list[User]:
    pass

def calculate_monthly_revenue(month: int) -> float:
    pass

# ✗ Incorrecto
async def get_users() -> list[User]:  # Ambiguo: ¿todos o solo activos?
    pass

def calc_m_rev(m: int) -> float:  # Abreviaciones confusas
    pass
```

### Prohibición de Abreviaciones Ambiguas

```python
# ✗ Prohibido
def proc_data(d: dict) -> dict:
    pass

# ✓ Correcto
def process_user_data(user_data: dict) -> dict:
    pass
```

---

## 5. Manejo de Errores

### 5.1 HTTPException Controlada

```python
# ✓ Correcto
from fastapi import HTTPException, status

@router.get("/users/{user_id}")
async def get_user(user_id: int, service: UserService = Depends()) -> UserResponse:
    user = await service.get_user(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    return user

# ✗ Incorrecto
@router.get("/users/{user_id}")
async def get_user(user_id: int, service: UserService = Depends()):
    user = await service.get_user(user_id)
    if not user:
        raise Exception("User not found")  # Exception de bajo nivel
    return user
```

### 5.2 Manejadores Globales de Excepciones

```python
# En app/main.py
from fastapi.exception_handlers import RequestValidationError
from fastapi.responses import JSONResponse
from app.core.exceptions import AppException

@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
    logger.error(f"AppException: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message}
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": exc.errors()}
    )
```

### 5.3 No Exponer Errores Internos

```python
# ✓ Correcto
try:
    await database.execute(query)
except DatabaseError as e:
    logger.error(f"Database error: {str(e)}")
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Error procesando la solicitud"
    )

# ✗ Incorrecto
try:
    await database.execute(query)
except Exception as e:
    raise HTTPException(
        status_code=500,
        detail=f"Database connection failed: {str(e)}"  # Expone detalles internos
    )
```

### 5.4 Registrar Errores Críticos

```python
import logging

logger = logging.getLogger(__name__)

try:
    await critical_operation()
except Exception as e:
    logger.error(f"Critical operation failed: {str(e)}", exc_info=True)
    raise
```

---

## 6. Seguridad (Producción)

### 6.1 Autenticación: OAuth2 + JWT

```python
# En app/core/security.py
from datetime import datetime, timedelta
from jose import JWTError, jwt
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def create_access_token(data: dict, expires_delta: timedelta = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(hours=1))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm="HS256")

async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        user_id: str = payload.get("sub")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
    return await user_service.get_user(int(user_id))
```

### 6.2 Variables de Entorno (Obligatorio)

```python
# ✓ Correcto - En app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()

# ✗ Incorrecto
SECRET_KEY = "my-secret-key-123"  # Hardcoded
DATABASE_URL = "postgresql://user:pass@localhost/db"  # Hardcoded
```

### 6.3 Nunca Hardcodear Secretos

```python
# ✗ Prohibido
password = "admin123"
api_key = "sk_live_abc123xyz"
db_password = "root1234"

# ✓ Correcto
from app.config import settings
password = settings.DEFAULT_PASSWORD  # Desde .env
api_key = settings.EXTERNAL_API_KEY  # Desde .env
db_password = settings.DB_PASSWORD  # Desde .env
```

### 6.4 Validación de Roles y Permisos

```python
from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    TEACHER = "teacher"
    STUDENT = "student"

async def require_role(*roles: UserRole):
    async def verify_role(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in roles:
            raise HTTPException(status_code=403, detail="Insufficient permissions")
        return current_user
    return verify_role

# Uso en router
@router.delete("/users/{user_id}")
async def delete_user(
    user_id: int,
    current_user: User = Depends(require_role(UserRole.ADMIN))
) -> None:
    await user_service.delete_user(user_id)
```

### 6.5 CORS Seguro

```python
# En app/main.py
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,  # ✓ Desde config, no "*"
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# ✗ Incorrecto
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Peligroso en producción
)
```

---

## 7. Base de Datos

### 7.1 Patrón Repository

Toda operación de BD debe estar en un repository:

```python
# ✓ Correcto - En app/db/crud/user_crud.py
class UserRepository:
    def __init__(self, db: Session):
        self.db = db
    
    async def get_by_id(self, user_id: int) -> User | None:
        return self.db.query(User).filter(User.id == user_id).first()
    
    async def create(self, user_data: UserCreate) -> User:
        user = User(**user_data.dict())
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

# ✗ Incorrecto - En router
@router.get("/users/{user_id}")
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()  # BD en router
    return user
```

### 7.2 Transacciones Controladas

```python
# ✓ Correcto
async def transfer_funds(from_user_id: int, to_user_id: int, amount: float) -> None:
    try:
        await user_repository.deduct_balance(from_user_id, amount)
        await user_repository.add_balance(to_user_id, amount)
        db.commit()
    except Exception as e:
        db.rollback()
        logger.error(f"Transfer failed: {str(e)}")
        raise

# ✗ Incorrecto
async def transfer_funds(from_user_id: int, to_user_id: int, amount: float):
    await user_repository.deduct_balance(from_user_id, amount)
    # Si esto falla, la primera operación se quedó sin reversión
    await user_repository.add_balance(to_user_id, amount)
```

### 7.3 Sessions Correctas

```python
# ✓ Correcto - En app/db/session.py
from sqlalchemy.orm import Session

async def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Uso en router
@router.get("/users/{user_id}")
async def get_user(user_id: int, db: Session = Depends(get_db)) -> UserResponse:
    user = await user_repository.get_by_id(user_id)
    return user
```

---

## 8. Logging y Observabilidad

### 8.1 Logging Estructurado

```python
# En app/core/logging_config.py
import logging
import json
from pythonjsonlogger import jsonlogger

logger = logging.getLogger(__name__)

class StructuredFormatter(jsonlogger.JsonFormatter):
    def add_fields(self, log_record, record, message_dict):
        super().add_fields(log_record, record, message_dict)
        log_record['timestamp'] = datetime.utcnow().isoformat()
        log_record['level'] = record.levelname
        log_record['module'] = record.name

handler = logging.StreamHandler()
handler.setFormatter(StructuredFormatter())
logger.addHandler(handler)
```

### 8.2 Niveles de Logging

```python
# ✓ Correcto
logger.debug("Querying users with filter: active=true")  # DEBUG
logger.info("User created successfully: user_id=123")    # INFO
logger.warning("Database connection slow: 2.5s")         # WARNING
logger.error("Failed to create user", exc_info=True)     # ERROR
logger.critical("Database is down")                       # CRITICAL

# ✗ Incorrecto
logger.info(f"User password is: {password}")  # Datos sensibles
logger.debug("Everything working fine")        # DEBUG innecesario
logger.error("An error occurred")              # Mensaje vago
```

### 8.3 Sin Registrar Datos Sensibles

```python
# ✓ Correcto
logger.info(f"User login attempt for email: {user_email}")

# ✗ Incorrecto
logger.info(f"User login: email={email}, password={password}")
logger.debug(f"Credit card: {card_number}")
logger.info(f"JWT token: {token}")
```

### 8.4 Preparado para Monitoreo

```python
# Sean preparados para sistemas como DataDog, New Relic, etc.
import time
from functools import wraps

def track_performance(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start = time.time()
        try:
            result = await func(*args, **kwargs)
            duration = time.time() - start
            logger.info(f"Function {func.__name__} completed in {duration:.2f}s")
            return result
        except Exception as e:
            duration = time.time() - start
            logger.error(f"Function {func.__name__} failed after {duration:.2f}s: {str(e)}")
            raise
    return wrapper
```

---

## 9. Testing

### 9.1 Uso de Pytest

```python
# En pyproject.toml o pytest.ini
[tool.pytest.ini_options]
testpaths = ["app/tests"]
python_files = "test_*.py"
python_classes = "Test*"
python_functions = "test_*"
```

### 9.2 Tests Unitarios para Services

```python
# En app/tests/test_users.py
import pytest
from unittest.mock import AsyncMock, patch
from app.services.user_service import UserService
from app.db.crud.user_crud import UserRepository

@pytest.fixture
def mock_repository():
    return AsyncMock(spec=UserRepository)

@pytest.fixture
def service(mock_repository):
    return UserService(repository=mock_repository)

@pytest.mark.asyncio
async def test_get_user_success(service, mock_repository):
    user_data = {"id": 1, "name": "John", "email": "john@example.com"}
    mock_repository.get_by_id.return_value = user_data
    
    result = await service.get_user(1)
    
    assert result["id"] == 1
    assert result["name"] == "John"
    mock_repository.get_by_id.assert_called_once_with(1)

@pytest.mark.asyncio
async def test_get_user_not_found(service, mock_repository):
    mock_repository.get_by_id.return_value = None
    
    with pytest.raises(ValueError, match="User not found"):
        await service.get_user(999)
```

### 9.3 Mock de Repositories

```python
# ✓ Correcto - Mock del repository
@pytest.fixture
def mock_user_repo():
    repo = AsyncMock(spec=UserRepository)
    repo.get_by_id.return_value = User(id=1, name="Test", email="test@example.com")
    return repo

# ✗ Incorrecto - Conectar a BD real en tests
@pytest.fixture
def user_repo():
    db = SessionLocal()  # Usa BD real
    return UserRepository(db)
```

### 9.4 Cobertura Mínima: 80%

```bash
# Ejecutar tests con cobertura
pytest --cov=app --cov-report=html --cov-fail-under=80

# No aceptar commits con cobertura < 80%
```

---

## 10. Buenas Prácticas en Endpoints

### 10.1 Respuestas Tipadas

```python
# ✓ Correcto
from typing import List

class UserResponse(BaseModel):
    id: int
    name: str
    email: str

@router.get("/users/{user_id}")
async def get_user(user_id: int, service: UserService = Depends()) -> UserResponse:
    user = await service.get_user(user_id)
    return user

@router.get("/users")
async def list_users(service: UserService = Depends()) -> List[UserResponse]:
    users = await service.list_users()
    return users

# ✗ Incorrecto
@router.get("/users/{user_id}")
async def get_user(user_id: int, service: UserService = Depends()):
    return await service.get_user(user_id)
```

### 10.2 Códigos HTTP Correctos

```python
# ✓ Correcto
@router.post("/users")
async def create_user(
    user_data: UserCreateRequest,
    service: UserService = Depends()
) -> UserResponse:
    user = await service.create_user(user_data)
    return user  # 201 Created implícito

@router.get("/users/{user_id}")
async def get_user(user_id: int, service: UserService = Depends()) -> UserResponse:
    user = await service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user  # 200 OK implícito

@router.delete("/users/{user_id}")
async def delete_user(user_id: int, service: UserService = Depends()) -> None:
    await service.delete_user(user_id)
    # 204 No Content implícito
```

### 10.3 Documentación Automática Clara

```python
# ✓ Correcto
@router.get(
    "/users/{user_id}",
    response_model=UserResponse,
    status_code=200,
    summary="Obtener usuario por ID",
    description="Recupera los detalles de un usuario específico"
)
async def get_user(
    user_id: int = Path(..., gt=0, description="ID único del usuario"),
    service: UserService = Depends()
) -> UserResponse:
    """Obtiene un usuario por su ID.
    
    - **user_id**: ID del usuario a recuperar
    - **Retorna**: Objeto UserResponse con detalles del usuario
    """
    user = await service.get_user(user_id)
    return user
```

### 10.4 NO Lógica de Negocio en Routers

```python
# ✗ Incorrecto - Lógica en router
@router.post("/users")
async def create_user(user_data: UserCreateRequest, db: Session = Depends(get_db)):
    # Validación compleja en router
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Cálculo en router
    if user_data.age < 18:
        user_data.is_restricted = True
    
    # Creación en router
    user = User(**user_data.dict())
    db.add(user)
    db.commit()
    return user

# ✓ Correcto - Todo en service
@router.post("/users")
async def create_user(
    user_data: UserCreateRequest,
    service: UserService = Depends()
) -> UserResponse:
    user = await service.create_user(user_data)
    return user
```

---

## 11. Ejemplo de Flujo Correcto

### Caso de Uso: Crear Usuario

#### 1. **Request (Schema)**
```python
# app/schemas/user_schema.py
from pydantic import BaseModel, Field, EmailStr

class UserCreateRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=8)
    age: int = Field(..., ge=18, le=150)

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    created_at: datetime
    
    class Config:
        from_attributes = True
```

#### 2. **Router (Presentación)**
```python
# app/api/v1/routes/user_routes.py
from fastapi import APIRouter, Depends, status
from app.schemas.user_schema import UserCreateRequest, UserResponse
from app.services.user_service import UserService
from app.core.logging_config import logger

router = APIRouter(prefix="/users", tags=["users"])

@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear nuevo usuario"
)
async def create_user(
    user_data: UserCreateRequest,
    service: UserService = Depends()
) -> UserResponse:
    """Crea un nuevo usuario en el sistema."""
    logger.info(f"Creating user with email: {user_data.email}")
    user = await service.create_user(user_data)
    return user
```

#### 3. **Service (Lógica de Negocio)**
```python
# app/services/user_service.py
from app.db.crud.user_crud import UserRepository
from app.schemas.user_schema import UserCreateRequest, UserResponse
from app.core.exceptions import UserAlreadyExistsError
from app.core.security import hash_password
from app.core.logging_config import logger

class UserService:
    def __init__(self, repository: UserRepository = Depends()):
        self.repository = repository
    
    async def create_user(self, user_data: UserCreateRequest) -> UserResponse:
        # Validar que el usuario no exista
        existing_user = await self.repository.get_by_email(user_data.email)
        if existing_user:
            logger.warning(f"Attempt to create user with existing email: {user_data.email}")
            raise UserAlreadyExistsError(f"Email {user_data.email} already registered")
        
        # Aplicar lógica de negocio
        hashed_password = hash_password(user_data.password)
        user_dict = user_data.dict()
        user_dict["password"] = hashed_password
        
        # Delegar creación al repository
        user = await self.repository.create(user_dict)
        logger.info(f"User created successfully: user_id={user.id}")
        return UserResponse.from_orm(user)
```

#### 4. **Repository (Acceso a Datos)**
```python
# app/db/crud/user_crud.py
from sqlalchemy.orm import Session
from app.db.models.user import User
from sqlalchemy.exc import IntegrityError
from app.core.logging_config import logger

class UserRepository:
    def __init__(self, db: Session):
        self.db = db
    
    async def get_by_email(self, email: str) -> User | None:
        return self.db.query(User).filter(User.email == email).first()
    
    async def create(self, user_data: dict) -> User:
        try:
            user = User(**user_data)
            self.db.add(user)
            self.db.commit()
            self.db.refresh(user)
            return user
        except IntegrityError as e:
            self.db.rollback()
            logger.error(f"Integrity error creating user: {str(e)}")
            raise
        except Exception as e:
            self.db.rollback()
            logger.error(f"Error creating user: {str(e)}")
            raise
```

#### 5. **Model (ORM)**
```python
# app/db/models/user.py
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
```

#### 6. **Flujo Completo**
```
POST /users
  ↓
[UserCreateRequest] Validación Pydantic
  ↓
router.create_user() → Recibe request validada
  ↓
service.create_user() → Valida lógica de negocio (duplicados, permisos, etc.)
  ↓
repository.create() → Accede a BD, persiste datos
  ↓
User (Model) → ORM ejecuta INSERT en BD
  ↓
repository.create() retorna User
  ↓
service.create_user() retorna UserResponse
  ↓
router retorna UserResponse
  ↓
[UserResponse] Serialización Pydantic
  ↓
201 Created + JSON al cliente
```

---

## Resumen de Reglas Obligatorias

| Regla | Cumplimiento |
|-------|----------|
| Tipado explícito | 100% - Obligatorio |
| Async/Await | 100% - Obligatorio |
| Validación Pydantic | 100% - Obligatorio |
| Repository Pattern | 100% - Obligatorio |
| Sin lógica en routers | 100% - Obligatorio |
| Seguridad (OAuth2+JWT) | 100% - Obligatorio |
| Variables de entorno | 100% - Obligatorio |
| Logging estructurado | 100% - Obligatorio |
| Tests 80% cobertura | 80% mínimo |
| Códigos HTTP correctos | 100% - Obligatorio |

---

## Referencias y Evolución

Este documento es **vinculante** para todo el desarrollo del proyecto. Cambios requieren aprobación del lead técnico. Última actualización: Marzo 2026.

