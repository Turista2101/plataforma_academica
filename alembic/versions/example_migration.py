"""
Ejemplo de migración de base de datos.
Para crear una nueva migración:

    alembic revision --autogenerate -m "Descripción del cambio"

Este archivo es una plantilla de cómo lucen las migraciones Alembic.
"""

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
# revision = 'identificador_revision'
# down_revision = 'identificador_anterior' o None
# branch_labels = None
# depends_on = None


def upgrade() -> None:
    """
    Cambios a aplicar en la base de datos hacia adelante.
    
    Ejemplo:
        - Crear tabla
        - Agregar columna
        - Crear índice
        - Modificar constraint
    """
    # TODO: Agregar operaciones de upgrade
    pass


def downgrade() -> None:
    """
    Cambios para revertir la migración.
    
    Debe ser la operación inversa de upgrade.
    """
    # TODO: Agregar operaciones de downgrade
    pass
