"""
Script 03: Carga contenido en páginas que tenían placeholder vacío.

- Propuesta de Gobernanza → gobernanza
- Home (dashboard) → home
- Fase 0 → fase_0
- Stubs para las 8 áreas pendientes
"""

from importlib import import_module
from utils.helpers import logger, rate_limited, retry_on_failure, registry
from utils.notion_client import notion
from config.settings import TEMPLATES_DIR, AREAS_SUBPAGES
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Import del parser del script 02
sys.path.insert(0, str(Path(__file__).resolve().parent))
script_02 = import_module("02_load_markdown")
markdown_to_blocks = script_02.markdown_to_blocks
append_blocks_batch = script_02.append_blocks_batch


def page_has_content(page_id: str) -> bool:
    """Retorna True si la página ya tiene bloques de contenido."""
    response = notion.blocks.children.list(block_id=page_id, page_size=1)
    return len(response.get("results", [])) > 0


def load_template_to_page(template_file: str, page_slug: str):
    page_id = registry.get_page_id(page_slug)
    if not page_id:
        logger.error(f"No existe página '{page_slug}'")
        return

    if page_has_content(page_id):
        logger.info(f"  ⏭️  '{page_slug}' ya tiene contenido — skip")
        return

    template_path = TEMPLA
