"""
Configuración central de pytest.
Define fixtures compartidas, configuración de base de datos de prueba y setup/teardown.
"""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# TODO: Importar app, models y schemas
# TODO: Crear engine de prueba
# TODO: Crear fixtures para:
#   - db_session
#   - client (TestClient de FastAPI)
#   - user_fixture
#   - admin_user_fixture
# TODO: Configurar setup y teardown de base de datos de prueba
