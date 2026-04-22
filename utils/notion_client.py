"""
Cliente de Notion inicializado y funciones base de comunicación con la API.
"""

from notion_client import Client
from notion_client.errors import APIResponseError
from config.settings import NOTION_TOKEN, NOTION_API_VERSION


def get_client() -> Client:
    """Retorna un cliente de Notion autenticado."""
    if not NOTION_TOKEN:
        raise ValueError(
            "NOTION_TOKEN no está definido. Revisa tu archivo .env"
        )
    return Client(auth=NOTION_TOKEN, notion_version=NOTION_API_VERSION)


# Cliente global reutilizable
notion = get_client()


def verify_connection() -> bool:
    """
    Verifica que el token es válido y la integración tiene permisos.
    Retorna True si todo está OK, False si hay problema.
    """
    try:
        user = notion.users.me()
        print(
            f"✅ Conectado como: {user.get('name', 'Integration')} ({user.get('type')})")
        return True
    except APIResponseError as e:
        print(f"❌ Error de conexión: {e}")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False
