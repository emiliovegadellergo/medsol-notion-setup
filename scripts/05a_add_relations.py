"""
Script 05A: Agrega propiedades de tipo 'relation' a las databases existentes
y vincula las filas ya creadas entre sí usando los IDs del registry.

Relaciones que se crean:
    Proyectos  → Fase        (db_fases)
    Tareas     → Proyecto    (db_proyectos)
    Tareas     → Área        (db_areas)
    Riesgos    → Fase        (db_fases)
    Riesgos    → Área        (db_areas)
    Procesos   → Área        (db_areas)
    Sistemas   → Área        (db_areas)
    Reuniones  → Proyecto    (db_proyectos)
    Decisiones → Proyecto    (db_proyectos)

Estrategia:
    1. databases.update()  — agrega la propiedad relation a la database
    2. databases.query()   — obtiene todas las filas existentes
    3. pages.update()      — vincula cada fila con su relación correcta
"""

from utils.notion_client import notion
from utils.helpers import logger, registry
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


RATE_DELAY = 0.4


def sleep():
    time.sleep(RATE_DELAY)


# ============================================================
# HELPERS
# ============================================================

def add_relation_property(db_id: str, prop_name: str, target_db_id: str):
    """Agrega una propiedad relation a una database existente."""
    sleep()
    try:
        notion.databases.update(
            database_id=db_id,
            properties={
                prop_name: {
                    "relation": {
                        "database_id": target_db_id,
                        "single_property": {}
                    }
                }
            }
        )
        logger.info(f"    🔗 Propiedad '{prop_name}' agregada")
    except Exception as e:
        logger.error(f"    ❌ Error agregando '{prop_name}': {e}")


def get_all_rows(db_id: str) -> list:
    """Obtiene todas las filas de una database."""
    sleep()
    rows = []
    cursor = None
    while True:
        params = {"database_id": db_id, "page_size": 100}
        if cursor:
            params["start_cursor"] = cursor
        response = notion.databases.query(**params)
        rows.extend(response.get("results", []))
        if not response.get("has_more"):
            break
        cursor = response.get("next_cursor")
    return rows


def get_page_title(page: dict) -> str:
    """Extrae el título de una página/fila de Notion."""
    props = page.get("properties", {})
    for prop in props.values():
        if prop.get("type") == "title":
            items = prop.get("title", [])
            if items:
                return items[0].get("text", {}).get("content", "")
    return ""


def link_row(page_id: str, prop_name: str, target_page_ids: list):
    """Vincula una fila con una o más filas de otra database."""
    sleep()
    try:
        notion.pages.update(
            page_id=page_id,
            properties={
                prop_name: {
                    "relation": [{"id": tid} for tid in target_page_ids]
                }
            }
        )
    except Exception as e:
        logger.error(f"    ❌ Error vinculando {page_id}: {e}")


def build_title_index(db_id: str) -> dict:
    """Retorna dict {título_normalizado: page_id} para una database."""
    rows = get_all_rows(db_id)
    index = {}
    for row in rows:
        title = get_page_title(row).strip()
        if title and not title.startswith("[EJEMPLO]"):
            index[title] = row["id"]
    return index


# ============================================================
# RELACIONES POR DATABASE
# ============================================================

def setup_proyectos_relations(db_proyectos: str, db_fases: str):
    """Proyectos → Fase"""
    logger.info("  Agregando relation Proyectos → Fase...")
    add_relation_property(db_proyectos, "↗ Fase", db_fases)

    fases_index = build_title_index(db_fases)
    proyectos_rows = get_all_rows(db_proyectos)

    # Mapa: fragmento del nombre del proyecto → título exacto de la fase
    proyecto_fase_map = {
        "Levantamiento de 9 Áreas":         "Fase 0 · Cimientos",
        "Inventario Digital":               "Fase 2 · Automatización de Procesos",
        "Rediseño Portal":                  "Fase 2 · Automatización de Procesos",
        "Sistema de Punto de Reorden":      "Fase 2 · Automatización de Procesos",
        "CRM para Gestión":                 "Fase 2 · Automatización de Procesos",
        "Dashboards de Rentabilidad":       "Fase 3 · Inteligencia y Crecimiento",
    }

    linked = 0
    for row in proyectos_rows:
        title = get_page_title(row)
        if title.startswith("[EJEMPLO]"):
            continue
        for fragment, fase_title in proyecto_fase_map.items():
            if fragment in title:
                fase_id = fases_index.get(fase_title)
                if fase_id:
                    link_row(row["id"], "↗ Fase", [fase_id])
                    logger.info(f"    ✅ '{title[:45]}' → {fase_title}")
                    linked += 1
                break
    logger.info(f"  Total vinculados: {linked}")


def setup_tareas_relations(db_tareas: str, db_proyectos: str, db_areas: str):
    """Tareas → Proyecto y Tareas → Área"""
    logger.info("  Agregando relations Tareas → Proyecto y Tareas → Área...")
    add_relation_property(db_tareas, "↗ Proyecto", db_proyectos)
    add_relation_property(db_tareas, "↗ Área", db_areas)

    proyectos_index = build_title_index(db_proyectos)
    areas_index = build_title_index(db_areas)
    tareas_rows = get_all_rows(db_tareas)

    # Todas las tareas actuales pertenecen al proyecto de levantamiento
    proyecto_id = proyectos_index.get("Levantamiento de 9 Áreas — Fase 0")

    # Mapa fragmento de tarea → área
    tarea_area_map = {
        "Operaciones":          "Operaciones - Cirugías",
        "CEDIS":                "CEDIS / Almacén",
        "Compras":              "Compras",
        "Ventas":               "Ventas / Comercial",
        "Facturación":          "Facturación y Cobranza",
        "TI":                   "TI",
        "Contabilidad":         "Contabilidad / Tesorería",
        "Post Venta":           "Post Venta",
        "Capital Humano":       "Capital Humano",
        "SAP":                  "TI",
        "Portal HTML":          "TI",
    }

    linked = 0
    for row in tareas_rows:
        title = get_page_title(row)
        if title.startswith("[EJEMPLO]"):
            continue

        # Vincular a proyecto
        if proyecto_id:
            link_row(row["id"], "↗ Proyecto", [proyecto_id])

        # Vincular a área si aplica
        for fragment, area_title in tarea_area_map.items():
            if fragment in title:
                area_id = areas_index.get(area_title)
                if area_id:
                    link_row(row["id"], "↗ Área", [area_id])
                break

        linked += 1
        logger.info(f"    ✅ '{title[:50]}'")

    logger.info(f"  Total vinculados: {linked}")


def setup_riesgos_relations(db_riesgos: str, db_fases: str, db_areas: str):
    """Riesgos → Fase y Riesgos → Área"""
    logger.info("  Agregando relations Riesgos → Fase y Riesgos → Área...")
    add_relation_property(db_riesgos, "↗ Fase", db_fases)
    add_relation_property(db_riesgos, "↗ Área", db_areas)

    fases_index = build_title_index(db_fases)
    areas_index = build_title_index(db_areas)
    riesgos_rows = get_all_rows(db_riesgos)

    # Todos los riesgos actuales son de Fase 0
    fase_id = fases_index.get("Fase 0 · Cimientos")

    # Mapa fragmento de riesgo → áreas involucradas
    riesgo_areas_map = {
        "Compras no coloca":        ["Compras", "CEDIS / Almacén", "Operaciones - Cirugías"],
        "Sin inventario digital":   ["Operaciones - Cirugías", "CEDIS / Almacén"],
        "Pérdida de conocimiento":  ["Operaciones - Cirugías"],
        "Portal HTML":              ["Operaciones - Cirugías", "TI"],
        "Comunicación informal":    ["Operaciones - Cirugías"],
        "Sin atribución de costos": ["Operaciones - Cirugías", "Facturación y Cobranza"],
        "Instrumental perdido":     ["Operaciones - Cirugías", "CEDIS / Almacén"],
        "SAP aislado":              ["Facturación y Cobranza", "TI"],
    }

    linked = 0
    for row in riesgos_rows:
        title = get_page_title(row)
        if title.startswith("[EJEMPLO]"):
            continue

        if fase_id:
            link_row(row["id"], "↗ Fase", [fase_id])

        for fragment, area_titles in riesgo_areas_map.items():
            if fragment in title:
                area_ids = [areas_index[a]
                            for a in area_titles if a in areas_index]
                if area_ids:
                    link_row(row["id"], "↗ Área", area_ids)
                break

        linked += 1
        logger.info(f"    ✅ '{title[:55]}'")

    logger.info(f"  Total vinculados: {linked}")


def setup_procesos_relations(db_procesos: str, db_areas: str):
    """Procesos → Área"""
    logger.info("  Agregando relation Procesos → Área...")
    add_relation_property(db_procesos, "↗ Área", db_areas)

    areas_index = build_title_index(db_areas)
    procesos_rows = get_all_rows(db_procesos)

    proceso_areas_map = {
        "Programación de Cirugía":      ["Operaciones - Cirugías", "CEDIS / Almacén", "Compras", "Facturación y Cobranza"],
        "Esterilización":               ["Operaciones - Cirugías"],
        "Conciliación Triple":          ["Operaciones - Cirugías"],
        "Abastecimiento e Importación": ["Compras", "CEDIS / Almacén", "Operaciones - Cirugías"],
    }

    linked = 0
    for row in procesos_rows:
        title = get_page_title(row)
        if title.startswith("[EJEMPLO]"):
            continue
        for fragment, area_titles in proceso_areas_map.items():
            if fragment in title:
                area_ids = [areas_index[a]
                            for a in area_titles if a in areas_index]
                if area_ids:
                    link_row(row["id"], "↗ Área", area_ids)
                    logger.info(f"    ✅ '{title[:50]}'")
                    linked += 1
                break

    logger.info(f"  Total vinculados: {linked}")


def setup_sistemas_relations(db_sistemas: str, db_areas: str):
    """Sistemas → Área"""
    logger.info("  Agregando relation Sistemas → Área...")
    add_relation_property(db_sistemas, "↗ Área", db_areas)

    areas_index = build_title_index(db_areas)
    sistemas_rows = get_all_rows(db_sistemas)

    sistema_areas_map = {
        "SAP":              ["Facturación y Cobranza"],
        "Portal HTML":      ["Operaciones - Cirugías", "TI"],
        "WhatsApp":         ["Operaciones - Cirugías"],
        "Word / PDF":       ["Operaciones - Cirugías"],
    }

    linked = 0
    for row in sistemas_rows:
        title = get_page_title(row)
        if title.startswith("[EJEMPLO]"):
            continue
        for fragment, area_titles in sistema_areas_map.items():
            if fragment in title:
                area_ids = [areas_index[a]
                            for a in area_titles if a in areas_index]
                if area_ids:
                    link_row(row["id"], "↗ Área", area_ids)
                    logger.info(f"    ✅ '{title}' → {area_titles}")
                    linked += 1
                break

    logger.info(f"  Total vinculados: {linked}")


def setup_reuniones_relations(db_reuniones: str, db_proyectos: str):
    """Reuniones → Proyecto"""
    logger.info("  Agregando relation Reuniones → Proyecto...")
    add_relation_property(db_reuniones, "↗ Proyecto", db_proyectos)

    proyectos_index = build_title_index(db_proyectos)
    reuniones_rows = get_all_rows(db_reuniones)

    proyecto_id = proyectos_index.get("Levantamiento de 9 Áreas — Fase 0")

    linked = 0
    for row in reuniones_rows:
        title = get_page_title(row)
        if title.startswith("[EJEMPLO]"):
            continue
        if proyecto_id:
            link_row(row["id"], "↗ Proyecto", [proyecto_id])
            logger.info(f"    ✅ '{title[:50]}'")
            linked += 1

    logger.info(f"  Total vinculados: {linked}")


def setup_decisiones_relations(db_decisiones: str, db_proyectos: str):
    """Decisiones → Proyecto"""
    logger.info("  Agregando relation Decisiones → Proyecto...")
    add_relation_property(db_decisiones, "↗ Proyecto", db_proyectos)

    proyectos_index = build_title_index(db_proyectos)
    decisiones_rows = get_all_rows(db_decisiones)

    proyecto_id = proyectos_index.get("Levantamiento de 9 Áreas — Fase 0")

    linked = 0
    for row in decisiones_rows:
        title = get_page_title(row)
        if title.startswith("[EJEMPLO]"):
            continue
        if proyecto_id:
            link_row(row["id"], "↗ Proyecto", [proyecto_id])
            logger.info(f"    ✅ '{title[:50]}'")
            linked += 1

    logger.info(f"  Total vinculados: {linked}")


# ============================================================
# IDEMPOTENCIA — verificar si la propiedad ya existe
# ============================================================

def relation_exists(db_id: str, prop_name: str) -> bool:
    """Verifica si una propiedad relation ya existe en la database."""
    sleep()
    try:
        db = notion.databases.retrieve(database_id=db_id)
        return prop_name in db.get("properties", {})
    except Exception:
        return False


def safe_add_relation(db_id: str, prop_name: str, target_db_id: str):
    """Agrega relation solo si no existe."""
    if relation_exists(db_id, prop_name):
        logger.info(f"    ⏭️  '{prop_name}' ya existe — skip")
    else:
        add_relation_property(db_id, prop_name, target_db_id)


# ============================================================
# MAIN
# ============================================================

def main():
    logger.info("=" * 60)
    logger.info("SCRIPT 05A - AGREGAR RELACIONES ENTRE DATABASES")
    logger.info("=" * 60)

    # Cargar IDs del registry
    db_fases = registry.get_database_id("db_fases")
    db_proyectos = registry.get_database_id("db_proyectos")
    db_tareas = registry.get_database_id("db_tareas")
    db_areas = registry.get_database_id("db_areas")
    db_riesgos = registry.get_database_id("db_riesgos")
    db_procesos = registry.get_database_id("db_procesos")
    db_sistemas = registry.get_database_id("db_sistemas")
    db_reuniones = registry.get_database_id("db_reuniones")
    db_decisiones = registry.get_database_id("db_decisiones")

    logger.info("\n[1/7] Proyectos → Fase")
    setup_proyectos_relations(db_proyectos, db_fases)

    logger.info("\n[2/7] Tareas → Proyecto + Área")
    setup_tareas_relations(db_tareas, db_proyectos, db_areas)

    logger.info("\n[3/7] Riesgos → Fase + Área")
    setup_riesgos_relations(db_riesgos, db_fases, db_areas)

    logger.info("\n[4/7] Procesos → Área")
    setup_procesos_relations(db_procesos, db_areas)

    logger.info("\n[5/7] Sistemas → Área")
    setup_sistemas_relations(db_sistemas, db_areas)

    logger.info("\n[6/7] Reuniones → Proyecto")
    setup_reuniones_relations(db_reuniones, db_proyectos)

    logger.info("\n[7/7] Decisiones → Proyecto")
    setup_decisiones_relations(db_decisiones, db_proyectos)

    logger.info("\n" + "=" * 60)
    logger.info("✅ SCRIPT 05A COMPLETADO — Relaciones creadas y vinculadas")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
