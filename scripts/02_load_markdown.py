"""
Script 02: Carga los 5 archivos .md existentes en sus páginas Notion.
Convierte Markdown a bloques nativos de Notion.
"""

from utils.helpers import logger, rate_limited, retry_on_failure, registry
from utils.notion_client import notion
from config.settings import MARKDOWN_DIR, MARKDOWN_TO_PAGE
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


MAX_BLOCK_TEXT = 2000  # Notion limita texto por bloque a 2000 chars


def chunk_text(text: str, size: int = MAX_BLOCK_TEXT) -> list:
    """Divide texto largo en chunks que respetan el límite de Notion."""
    return [text[i:i + size] for i in range(0, len(text), size)]


def text_to_rich_text(text: str) -> list:
    """Convierte texto plano en rich_text blocks para Notion."""
    chunks = chunk_text(text)
    return [{"type": "text", "text": {"content": chunk}} for chunk in chunks]


def parse_markdown_line(line: str) -> dict:
    """
    Convierte una línea de markdown en un bloque de Notion.
    Soporta: H1, H2, H3, bullets, numbered, quote, divider, code fence, y parágrafos.
    """
    stripped = line.rstrip()

    if not stripped:
        return None  # Línea vacía, se skipea

    # Divider
    if stripped in ("---", "***", "___"):
        return {"object": "block", "type": "divider", "divider": {}}

    # Headings
    if stripped.startswith("### "):
        return {
            "object": "block",
            "type": "heading_3",
            "heading_3": {"rich_text": text_to_rich_text(stripped[4:])},
        }
    if stripped.startswith("## "):
        return {
            "object": "block",
            "type": "heading_2",
            "heading_2": {"rich_text": text_to_rich_text(stripped[3:])},
        }
    if stripped.startswith("# "):
        return {
            "object": "block",
            "type": "heading_1",
            "heading_1": {"rich_text": text_to_rich_text(stripped[2:])},
        }

    # Quote
    if stripped.startswith("> "):
        return {
            "object": "block",
            "type": "quote",
            "quote": {"rich_text": text_to_rich_text(stripped[2:])},
        }

    # Bullet list
    if stripped.startswith(("- ", "* ", "+ ")):
        return {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": text_to_rich_text(stripped[2:])},
        }

    # Numbered list
    import re
    m = re.match(r"^\d+\.\s(.+)$", stripped)
    if m:
        return {
            "object": "block",
            "type": "numbered_list_item",
            "numbered_list_item": {"rich_text": text_to_rich_text(m.group(1))},
        }

    # Checkbox
    if stripped.startswith("- [ ] "):
        return {
            "object": "block",
            "type": "to_do",
            "to_do": {"rich_text": text_to_rich_text(stripped[6:]), "checked": False},
        }
    if stripped.startswith("- [x] ") or stripped.startswith("- [X] "):
        return {
            "object": "block",
            "type": "to_do",
            "to_do": {"rich_text": text_to_rich_text(stripped[6:]), "checked": True},
        }

    # Paragraph por defecto
    return {
        "object": "block",
        "type": "paragraph",
        "paragraph": {"rich_text": text_to_rich_text(stripped)},
    }


def markdown_to_blocks(md_content: str) -> list:
    """Convierte contenido markdown completo a lista de bloques Notion."""
    blocks = []
    in_code_block = False
    code_lines = []
    code_lang = "plain text"

    for line in md_content.split("\n"):
        # Code fence
        if line.strip().startswith("```"):
            if in_code_block:
                # Cerrar bloque de código
                blocks.append({
                    "object": "block",
                    "type": "code",
                    "code": {
                        "rich_text": text_to_rich_text("\n".join(code_lines)),
                        "language": code_lang,
                    },
                })
                code_lines = []
                in_code_block = False
            else:
                in_code_block = True
                code_lang = line.strip()[3:].strip() or "plain text"
            continue

        if in_code_block:
            code_lines.append(line)
            continue

        # Tabla markdown: se convierte a paragraph (Notion tables via API son complejas)
        block = parse_markdown_line(line)
        if block:
            blocks.append(block)

    return blocks


@rate_limited
@retry_on_failure
def append_blocks_batch(page_id: str, blocks: list):
    """Agrega bloques a una página. Notion limita a 100 bloques por request."""
    BATCH_SIZE = 100
    for i in range(0, len(blocks), BATCH_SIZE):
        batch = blocks[i:i + BATCH_SIZE]
        notion.blocks.children.append(block_id=page_id, children=batch)


def load_markdown_to_page(md_file: str, page_slug: str):
    """Lee un .md y lo carga en la página correspondiente."""
    page_id = registry.get_page_id(page_slug)
    if not page_id:
        logger.error(f"No existe página con slug '{page_slug}'")
        return

    md_path = MARKDOWN_DIR / md_file
    if not md_path.exists():
        logger.error(f"No existe archivo: {md_path}")
        return

    content = md_path.read_text(encoding="utf-8")
    blocks = markdown_to_blocks(content)

    logger.info(
        f"  📄 {md_file} → página '{page_slug}' ({len(blocks)} bloques)")
    append_blocks_batch(page_id, blocks)
    logger.info(f"  ✅ Cargado")


def main():
    logger.info("=" * 60)
    logger.info("SCRIPT 02 - CARGAR MARKDOWN EXISTENTE")
    logger.info("=" * 60)

    for md_file, page_slug in MARKDOWN_TO_PAGE.items():
        load_markdown_to_page(md_file, page_slug)

    logger.info("=" * 60)
    logger.info("✅ CARGA DE MARKDOWN COMPLETADA")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
