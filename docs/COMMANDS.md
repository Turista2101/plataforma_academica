# 🔧 COMANDOS ÚTILES - Referencia Rápida

## 📦 Gestión de Entorno

### Crear entorno virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Instalar dependencias
```bash
pip install -r requirements.txt
# Con dev dependencies
pip install -r requirements.txt[dev]
```

### Actualizar dependencias
```bash
pip install --upgrade pip
pip install -r requirements.txt --upgrade
```

---

## 🚀 Ejecutar Servidor

### Desarrollo (con recarga automática)
```bash
uvicorn app.main:app --reload
# En puerto específico
uvicorn app.main:app --reload --port 8080
# Escuchar en todas las interfaces
uvicorn app.main:app --reload --host 0.0.0.0
```

### Producción
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app.main:app
# Con uvicorn workers
uvicorn app.main:app --workers 4
```

---

## 🗄️ Base de Datos & Migraciones

### Inicializar Alembic
```bash
alembic init alembic
```

### Crear migración (automática)
```bash
alembic revision --autogenerate -m "Descripción del cambio"
```

### Crear migración (manual)
```bash
alembic revision -m "Descripción del cambio"
```

### Aplicar migraciones
```bash
# Última versión
alembic upgrade head
# Versión específica
alembic upgrade 1a2b3c
# N pasos hacia adelante
alembic upgrade +2
```

### Revertir migraciones
```bash
# Última migración
alembic downgrade -1
# A versión específica
alembic downgrade 1a2b3c
# N pasos hacia atrás
alembic downgrade -2
# Ir a inicio
alembic downgrade base
```

### Estado de migraciones
```bash
# Versión actual
alembic current
# Histórico completo
alembic history
# Ramas de migraciones
alembic branches
# Ver script de migración
alembic show <revision>
```

---

## 🧪 Testing

### Ejecutar todos los tests
```bash
pytest
```

### Tests con cobertura
```bash
pytest --cov=app
pytest --cov=app --cov-report=html
```

### Test específico
```bash
# Archivo completo
pytest app/tests/test_users.py
# Función específica
pytest app/tests/test_users.py::test_create_user
# Por patrón
pytest -k "test_create"
```

### Opciones útiles
```bash
# Modo verbose
pytest -v
# Mostrar print()
pytest -s
# Parar en primer error
pytest -x
# Parar después de N errores
pytest --maxfail=3
# Último error detallado
pytest --lf
# Último pasado detallado
pytest --ff
```

### Crear tests
```bash
# Ejecutar en modo watch
ptw  # requiere pytest-watch
```

---

## 🎨 Código Quality

### Formatear con Black
```bash
black app/
# Verificar sin cambiar
black --check app/
# Solo mostrar diff
black --diff app/
```

### Ordenar imports con isort
```bash
isort app/
# Verificar sin cambiar
isort --check-only app/
# Mostrar diff
isort --diff app/
```

### Linting con flake8
```bash
flake8 app/
# Ignorar ciertas reglas
flake8 app/ --ignore=E501,W503
```

### Type checking con mypy
```bash
mypy app/
# Ignorar errores no resueltos
mypy app/ --ignore-missing-imports
```

### Ejecutar todos
```bash
black app/ && isort app/ && flake8 app/ && mypy app/
```

---

## 📊 Git & Control de Versiones

### Configurar git
```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu@email.com"
```

### Crear rama
```bash
git checkout -b feature/nombre
git checkout -b bugfix/nombre
git checkout -b docs/nombre
```

### Ver cambios
```bash
git status
git diff
git log
git log --oneline
```

### Hacer commit
```bash
git add .
git commit -m "feat: descripción del cambio"
# Tipos: feat, fix, docs, style, refactor, test, chore
# Ejemplo: "feat: agregar autenticación JWT"
```

### Subir cambios
```bash
git push origin feature/nombre
git push origin main
```

### Pull requests
```bash
# Crear rama
git checkout -b feature/nombre
# Hacer cambios
git add .
git commit -m "feat: cambios"
git push origin feature/nombre
# Abrir PR en GitHub/GitLab
```

### Actualizar rama
```bash
git pull origin main
git rebase main
git merge main
```

---

## 📝 Logging

### Usar logger en código
```python
import logging
logger = logging.getLogger(__name__)

logger.debug("Información de debug")
logger.info("Información general")
logger.warning("Advertencia")
logger.error("Error")
logger.critical("Error crítico")
```

### Ver logs en tiempo real
```bash
tail -f logs/app.log
# Últimas 50 líneas
tail -50 logs/app.log
# Buscar patrón
grep "ERROR" logs/app.log
```

---

## 🔐 Seguridad

### Generar clave secreta
```bash
# Opción 1: Python
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Opción 2: OpenSSL
openssl rand -hex 32

# Opción 3: Linux
head -c 32 /dev/urandom | base64
```

### Validar variables de entorno
```bash
# Verificar que .env existe
ls -la .env

# No commitear .env
git status | grep .env
```

---

## 🐳 Docker (si usas)

### Construir imagen
```bash
docker build -t plataforma-academica .
```

### Ejecutar contenedor
```bash
docker run -p 8000:8000 plataforma-academica
```

### Docker Compose
```bash
docker-compose up
docker-compose down
docker-compose logs -f
```

---

## 🌐 API Endpoints

### Ver documentación
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

### Requests de ejemplo
```bash
# GET - Listar usuarios
curl http://localhost:8000/api/v1/users/

# POST - Crear usuario
curl -X POST http://localhost:8000/api/v1/users/ \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"pass123"}'

# GET - Usuario específico
curl http://localhost:8000/api/v1/users/1

# PUT - Actualizar usuario
curl -X PUT http://localhost:8000/api/v1/users/1 \
  -H "Content-Type: application/json" \
  -d '{"email":"new@example.com"}'

# DELETE - Eliminar usuario
curl -X DELETE http://localhost:8000/api/v1/users/1
```

---

## 📱 Variables de Entorno

### Cargar .env
```bash
# Bash
export $(cat .env | xargs)

# Powershell
Get-Content .env | ForEach-Object {
    $name, $value = $_ -split '=', 2
    [Environment]::SetEnvironmentVariable($name, $value)
}
```

### Ver variables configuradas
```bash
env | grep DATABASE
env | grep SECRET
```

---

## 🔍 Debugging

### Python debugger (pdb)
```python
import pdb; pdb.set_trace()

# Continue execution
c

# Step into
s

# Step over
n

# Print variable
p variable_name
```

### VS Code debugger
```json
// .vscode/launch.json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: FastAPI",
            "type": "python",
            "request": "launch",
            "module": "uvicorn",
            "args": ["app.main:app", "--reload"],
            "jinja": true
        }
    ]
}
```

### Logs detallados
```bash
uvicorn app.main:app --reload --log-level debug
```

---

## 🧹 Limpiar Proyecto

### Remover archivos temporales
```bash
# Python
find . -type d -name __pycache__ -exec rm -r {} +
find . -type f -name "*.pyc" -delete
find . -type d -name ".pytest_cache" -exec rm -r {} +

# Archivos de tests
rm -rf .coverage htmlcov/

# Logs viejos
rm logs/*.log
```

### Remover entorno virtual
```bash
rm -rf venv/
# o
rmdir /s venv  # Windows
```

---

## 📚 Documentación

### Generar documentación
```bash
# Con pdoc
pip install pdoc
pdoc app/ -o docs/

# Con sphinx (más avanzado)
sphinx-quickstart docs/
sphinx-build -b html docs/ docs/_build/
```

### Ver documentación local
```bash
# Abrir archivo HTML
open docs/_build/html/index.html  # Mac
start docs/_build/html/index.html  # Windows
firefox docs/_build/html/index.html  # Linux
```

---

## ⚡ Atajos Útiles

### Agregar archivo a git y commitear
```bash
git add . && git commit -m "feat: cambios"
```

### Formatear código y ejecutar tests
```bash
black app/ && isort app/ && pytest
```

### Crear migración, aplicarla y ejecutar tests
```bash
alembic revision --autogenerate -m "cambio" && \
alembic upgrade head && \
pytest
```

### Limpiar y reinstalar
```bash
curl git clean -fd && pip install -r requirements.txt --force-reinstall
```

---

## 🆘 Troubleshooting Rápido

```bash
# Dependencias faltantes
pip install -r requirements.txt

# Venv corrupto
rm -rf venv && python -m venv venv

# Puerto 8000 en uso
lsof -i :8000  # Ver qué usa el puerto
kill -9 <PID>  # Matar proceso

# Database locked
# Reintentar comando alembic

# Import error
# Verificar que estés en raíz del proyecto y venv activado
```

---

**Última actualización**: Marzo 2026
