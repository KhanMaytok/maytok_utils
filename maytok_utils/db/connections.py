from django.core.exceptions import ImproperlyConfigured
from django.db import connection


def check_postgresql_18():
    """
    Verifica que la base de datos sea PostgreSQL 18 o superior.
    Lanza ImproperlyConfigured si no se cumple.
    """
    # Primero verifica que sea PostgreSQL
    if connection.vendor != 'postgresql':
        raise ImproperlyConfigured(
            f"Este paquete requiere PostgreSQL. "
            f"Actualmente estás usando {connection.display_name}."
        )

    # Obtiene la versión
    version = connection.cursor().connection.server_version

    # Para PostgreSQL 10+: version = major * 10000
    if version < 180000:
        major = version // 10000
        raise ImproperlyConfigured(
            f"UUIDv7 requiere PostgreSQL 18 o superior. "
            f"Tu versión es {major}. Actualiza PostgreSQL o usa la generación en Python."
        )
