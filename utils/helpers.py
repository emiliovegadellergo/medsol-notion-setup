"""
Funciones de utilidad: rate limiting, logging, normalización de IDs, etc.
"""

import time
import logging
import re
import json
from functools import wraps
from pathlib import Path
from datetime import datetime
from rich.console import Console
from rich.logging import RichHandler
from config.settings import RATE_LIMIT_DELAY, MAX_RETRIES, RETRY_BACKOFF, LOGS_DIR, LOG_LEVEL

console = Console()


# ============================================================
# LOGGING
# ============================================================
def setup_logger(name: str = "medsol") -> logging.Logger:
    """Configura un logger con salida a archivo y consola."""
    logger = logging.getLogger(name)
    logger.setLevel(LOG_LEVEL)

    if logger.handlers:  # Ya configurado
        return logger

    # Handler para consola (con rich)
    console_handler = RichHandler(console=console, rich_tracebacks=True)
    console_handler.setLevel(LOG_LEVEL)

    # Handler para archivo
    log_file = LOGS_DIR / f"execution_{datetime.now().strftime('%Y%m%d')}.log"
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )
    file_handler.setFormatter(file_formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger


logger = setup_logger()


# ============================================================
# PAGE ID HELPERS
# ============================================================
def normalize_page_id(page_id: str) -> str:
    """
    Convierte cualquier formato de Page ID al formato con guiones.
    Acepta: '349bc7541eea80d2b2b2f9b1f4a38c23'
    Retorna: '349bc754-1eea-80d2-b2b2-f9b1f4a38c23'
    """
    clean_id = page_id.replace("-", "").strip()

    if len(clean_id) != 32:
        raise ValueError(
            f"Page ID inválido: '{page_id}' (debe tener 32 caracteres hex)"
        )

    if not re.match(r"^[0-9a-f]{32}$", clean_id.lower()):
        raise ValueError(
            f"Page ID contiene caracteres inválidos: '{page_id}'"
        )

    return f"{clean_id[0:8]}-{clean_id[8:12]}-{clean_id[12:16]}-{clean_id[16:20]}-{clean_id[20:32]}"


def extract_page_id_from_url(url: str) -> str:
    """Extrae el Page ID de una URL de Notion."""
    match = re.search(r"([a-f0-9]{32})", url.replace("-", ""))
    if not match:
        raise ValueError(f"No se encontró Page ID en URL: {url}")
    return normalize_page_id(match.group(1))


# ============================================================
# RATE LIMITING
# ============================================================
def rate_limited(func):
    """Decorador que aplica delay entre llamadas a API."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        time.sleep(RATE_LIMIT_DELAY)
        return result
    return wrapper


def retry_on_failure(func):
    """Decorador que reintenta en caso de fallo transitorio."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        last_exception = None
        for attempt in range(MAX_RETRIES):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                last_exception = e
                wait_time = RETRY_BACKOFF ** attempt
                logger.warning(
                    f"Intento {attempt + 1}/{MAX_RETRIES} falló: {e}. "
                    f"Reintentando en {wait_time}s..."
                )
                time.sleep(wait_time)
        logger.error(f"Todos los intentos fallaron: {last_exception}")
        raise last_exception
    return wrapper


# ============================================================
# REGISTRO DE OBJETOS CREADOS
# ============================================================
class CreationRegistry:
    """
    Mantiene un registro persistente de los objetos creados,
    permitiendo referenciarlos por slug entre scripts.
    """

    def __init__(self, registry_file: Path = LOGS_DIR / "registry.json"):
        self.registry_file = registry_file
        self.data = self._load()

    def _load(self) -> dict:
        if self.registry_file.exists():
            with open(self.registry_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return {"pages": {}, "databases": {}}

    def save(self):
        with open(self.registry_file, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)

    def register_page(self, slug: str, page_id: str, title: str):
        self.data["pages"][slug] = {
            "id": page_id,
            "title": title,
            "created_at": datetime.now().isoformat(),
        }
        self.save()

    def register_database(self, slug: str, db_id: str, title: str):
        self.data["databases"][slug] = {
            "id": db_id,
            "title": title,
            "created_at": datetime.now().isoformat(),
        }
        self.save()

    def get_page_id(self, slug: str):
        entry = self.data["pages"].get(slug)
        return entry["id"] if entry else None

    def get_database_id(self, slug: str):
        entry = self.data["databases"].get(slug)
        return entry["id"] if entry else None


registry = CreationRegistry()
