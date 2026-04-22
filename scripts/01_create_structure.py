"""
Script 01: Crea la estructura jerárquica de páginas en Notion.

Orden de creación:
1. 15 páginas principales bajo NOTION_ROOT_PAGE_ID
2. 6 sub-páginas en Fundamentos
3. 9 sub-páginas en Mapa de Áreas
4. 4 sub-páginas en Roadmap

Total: 34 páginas
"""

from utils.helpers import logger, rate_limited, retry_on_failure, registry, normalize_page_id
from utils.notion_client import notion
from config.settings import (
    NOTION_ROOT_PAGE_ID,
    MAIN_PAGES,
    FUNDAMENTOS_SUBPAGES,
    AREAS_SUBPAGES,
    ROADMAP_SUBPAGES,
)
import sys
from pathlib import Path

# Agregar raíz del proyecto al path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


@rate_limited
@retry_on_failure
def create_page(parent_id: str, emoji: str, title: str) -> str:
    """Crea una página hija bajo parent_id. Retorna el ID de la página creada."""
    response = notion.pages.create(
        parent={"type": "page_id", "page_id": parent_id},
        icon={"type": "emoji", "emoji": emoji},
        properties={
            "title": {
                "title": [{"type": "text", "text": {"content": title}}]
            }
        },
    )
    return response["id"]


def create_main_structure(root_id: str) -> dict:
    """Crea las 15 páginas principales. Retorna dict slug -> page_id."""
    logger.info("Creando páginas principales...")
    page_ids = {}

    for page in MAIN_PAGES:
        slug = page["slug"]

        # Skip si ya existe
        if registry.get_page_id(slug):
            logger.info(f"  ⏭  Skip: {page['title']} (ya existe)")
            page_ids[slug] = registry.get_page_id(slug)
            continue

        page_id = create_page(root_id, page["emoji"], page["title"])
        registry.register_page(slug, page_id, page["title"])
        page_ids[slug] = page_id
        logger.info(f"  ✅ Creada: {page['title']}")

    return page_ids


def create_subpages(parent_slug: str, subpages: list) -> None:
    """Crea sub-páginas bajo un parent referenciado por slug."""
    parent_id = registry.get_page_id(parent_slug)
    if not parent_id:
        logger.error(f"No se encontró parent: {parent_slug}")
        return

    logger.info(f"Creando sub-páginas de '{parent_slug}'...")

    for page in subpages:
        slug = page["slug"]

        if registry.get_page_id(slug):
            logger.info(f"  ⏭  Skip: {page['title']} (ya existe)")
            continue

        page_id = create_page(parent_id, page["emoji"], page["title"])
        registry.register_page(slug, page_id, page["title"])
        logger.info(f"  ✅ Creada: {page['title']}")


def main():
    logger.info("=" * 60)
    logger.info("SCRIPT 01 - CREAR ESTRUCTURA DE PÁGINAS")
    logger.info("=" * 60)

    root_id = normalize_page_id(NOTION_ROOT_PAGE_ID)
    logger.info(f"Root page: {root_id}")

    # 1. Páginas principales
    create_main_structure(root_id)

    # 2. Sub-páginas
    create_subpages("fundamentos", FUNDAMENTOS_SUBPAGES)
    create_subpages("mapa_areas", AREAS_SUBPAGES)
    create_subpages("roadmap", ROADMAP_SUBPAGES)

    logger.info("=" * 60)
    logger.info(f"✅ TOTAL PÁGINAS REGISTRADAS: {len(registry.data['pages'])}")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
