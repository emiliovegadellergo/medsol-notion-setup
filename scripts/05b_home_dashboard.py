"""
Script 05B: Construye el Home Dashboard del workspace MedSol.

1. Limpia todos los bloques existentes en la página Home
2. Inyecta dashboard con:
   - Header y estado general del proyecto
   - Métricas reales calculadas desde las databases
   - Navegación rápida a todas las secciones
   - Estado del levantamiento por área
   - Hitos del roadmap
   - Riesgos críticos activos
   - Tareas en progreso
   - Rituales de trabajo
"""

from utils.notion_client import notion
from utils.helpers import logger, registry
import sys
import time
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


RATE_DELAY = 0.4


def sleep():
    time.sleep(RATE_DELAY)


# ============================================================
# HELPERS — BLOQUES NOTION
# ============================================================

def heading_1(text: str) -> dict:
    return {
        "object": "block",
        "type": "heading_1",
        "heading_1": {
            "rich_text": [{"type": "text", "text": {"content": text}}]
        }
    }


def heading_2(text: str) -> dict:
    return {
        "object": "block",
        "type": "heading_2",
        "heading_2": {
            "rich_text": [{"type": "text", "text": {"content": text}}]
        }
    }


def heading_3(text: str) -> dict:
    return {
        "object": "block",
        "type": "heading_3",
        "heading_3": {
            "rich_text": [{"type": "text", "text": {"content": text}}]
        }
    }


def paragraph(text: str, bold: bool = False) -> dict:
    content = {"content": text}
    annotations = {}
    if bold:
        annotations["bold"] = True
    rt = {"type": "text", "text": content}
    if annotations:
        rt["annotations"] = annotations
    return {
        "object": "block",
        "type": "paragraph",
        "paragraph": {"rich_text": [rt]}
    }


def paragraph_with_link(text: str, url: str) -> dict:
    return {
        "object": "block",
        "type": "paragraph",
        "paragraph": {
            "rich_text": [{
                "type": "text",
                "text": {"content": text, "link": {"url": url}}
            }]
        }
    }


def callout(text: str, emoji: str, color: str = "gray_background") -> dict:
    return {
        "object": "block",
        "type": "callout",
        "callout": {
            "rich_text": [{"type": "text", "text": {"content": text}}],
            "icon": {"type": "emoji", "emoji": emoji},
            "color": color
        }
    }


def bullet(text: str, bold_prefix: str = None) -> dict:
    if bold_prefix:
        rt = [
            {"type": "text", "text": {"content": bold_prefix},
             "annotations": {"bold": True}},
            {"type": "text", "text": {"content": text}}
        ]
    else:
        rt = [{"type": "text", "text": {"content": text}}]
    return {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {"rich_text": rt}
    }


def divider() -> dict:
    return {"object": "block", "type": "divider", "divider": {}}


def quote(text: str) -> dict:
    return {
        "object": "block",
        "type": "quote",
        "quote": {
            "rich_text": [{"type": "text", "text": {"content": text}}]
        }
    }


def toggle(title: str, children: list) -> dict:
    return {
        "object": "block",
        "type": "toggle",
        "toggle": {
            "rich_text": [{"type": "text", "text": {"content": title}}],
            "children": children
        }
    }


# ============================================================
# LIMPIAR PÁGINA
# ============================================================

def clear_page(page_id: str):
    """Elimina todos los bloques existentes de una página."""
    logger.info("  🧹 Limpiando contenido existente...")
    while True:
        sleep()
        response = notion.blocks.children.list(block_id=page_id, page_size=100)
        blocks = response.get("results", [])
        if not blocks:
            break
        for block in blocks:
            sleep()
            try:
                notion.blocks.delete(block_id=block["id"])
            except Exception as e:
                logger.error(
                    f"    ❌ Error eliminando bloque {block['id']}: {e}")
        if not response.get("has_more"):
            break
    logger.info("  ✅ Página limpia")


# ============================================================
# MÉTRICAS — LEER DESDE DATABASES
# ============================================================

def get_all_rows(db_id: str) -> list:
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


def get_prop_value(row: dict, prop_name: str) -> str:
    """Extrae el valor de una propiedad de una fila."""
    prop = row.get("properties", {}).get(prop_name, {})
    ptype = prop.get("type")
    if ptype == "title":
        items = prop.get("title", [])
        return items[0]["text"]["content"] if items else ""
    if ptype == "select":
        sel = prop.get("select")
        return sel["name"] if sel else ""
    if ptype == "rich_text":
        items = prop.get("rich_text", [])
        return items[0]["text"]["content"] if items else ""
    if ptype == "number":
        return prop.get("number", 0)
    return ""


def compute_metrics() -> dict:
    """Calcula métricas reales desde las databases."""
    logger.info("  📊 Calculando métricas...")

    db_tareas = registry.get_database_id("db_tareas")
    db_riesgos = registry.get_database_id("db_riesgos")
    db_areas = registry.get_database_id("db_areas")
    db_proyectos = registry.get_database_id("db_proyectos")

    # Tareas
    tareas = [r for r in get_all_rows(db_tareas)
              if not get_prop_value(r, "Tarea").startswith("[EJEMPLO]")]
    tareas_total = len(tareas)
    tareas_completadas = sum(
        1 for r in tareas if get_prop_value(r, "Estado") == "Completada")
    tareas_en_progreso = sum(
        1 for r in tareas if get_prop_value(r, "Estado") == "En progreso")
    tareas_pendientes = sum(
        1 for r in tareas if get_prop_value(r, "Estado") == "Pendiente")
    tareas_bloqueadas = sum(
        1 for r in tareas if get_prop_value(r, "Estado") == "Bloqueada")

    # Riesgos
    riesgos = [r for r in get_all_rows(db_riesgos)
               if not get_prop_value(r, "Riesgo").startswith("[EJEMPLO]")]
    riesgos_criticos = sum(1 for r in riesgos
                           if get_prop_value(r, "Nivel") == "Crítico"
                           and get_prop_value(r, "Estado") == "Activo")
    riesgos_altos = sum(1 for r in riesgos
                        if get_prop_value(r, "Nivel") == "Alto"
                        and get_prop_value(r, "Estado") == "Activo")

    # Áreas
    areas = [r for r in get_all_rows(db_areas)
             if not get_prop_value(r, "Área").startswith("[EJEMPLO]")]
    areas_completas = sum(1 for r in areas if get_prop_value(
        r, "Estado levantamiento") == "Completo")
    areas_pendientes = sum(1 for r in areas if get_prop_value(
        r, "Estado levantamiento") == "Pendiente")
    areas_progreso = sum(1 for r in areas if get_prop_value(
        r, "Estado levantamiento") == "En progreso")

    # Proyectos
    proyectos = [r for r in get_all_rows(db_proyectos)
                 if not get_prop_value(r, "Proyecto").startswith("[EJEMPLO]")]
    proyectos_activos = sum(
        1 for r in proyectos if get_prop_value(r, "Estado") == "En progreso")

    # Riesgos críticos detalle
    riesgos_criticos_detalle = [
        get_prop_value(r, "Riesgo") for r in riesgos
        if get_prop_value(r, "Nivel") == "Crítico"
        and get_prop_value(r, "Estado") == "Activo"
    ]

    # Tareas en progreso detalle
    tareas_activas_detalle = [
        get_prop_value(r, "Tarea") for r in tareas
        if get_prop_value(r, "Estado") == "En progreso"
    ]

    # Tareas pendientes alta prioridad
    tareas_alta_prioridad = [
        get_prop_value(r, "Tarea") for r in tareas
        if get_prop_value(r, "Estado") == "Pendiente"
        and get_prop_value(r, "Prioridad") == "Alta"
    ][:5]  # Top 5

    logger.info(
        f"    Tareas: {tareas_total} total, {tareas_completadas} completadas, {tareas_en_progreso} en progreso")
    logger.info(
        f"    Riesgos: {riesgos_criticos} críticos, {riesgos_altos} altos")
    logger.info(
        f"    Áreas: {areas_completas} completas, {areas_pendientes} pendientes")

    return {
        "tareas_total": tareas_total,
        "tareas_completadas": tareas_completadas,
        "tareas_en_progreso": tareas_en_progreso,
        "tareas_pendientes": tareas_pendientes,
        "tareas_bloqueadas": tareas_bloqueadas,
        "riesgos_criticos": riesgos_criticos,
        "riesgos_altos": riesgos_altos,
        "areas_completas": areas_completas,
        "areas_pendientes": areas_pendientes,
        "areas_progreso": areas_progreso,
        "proyectos_activos": proyectos_activos,
        "riesgos_criticos_detalle": riesgos_criticos_detalle,
        "tareas_activas_detalle": tareas_activas_detalle,
        "tareas_alta_prioridad": tareas_alta_prioridad,
    }


# ============================================================
# CONSTRUIR DASHBOARD
# ============================================================

def build_dashboard(m: dict) -> list:
    """Construye la lista de bloques del dashboard."""
    hoy = date.today().strftime("%d de %B de %Y").replace(
        "January", "enero").replace("February", "febrero").replace(
        "March", "marzo").replace("April", "abril").replace(
        "May", "mayo").replace("June", "junio").replace(
        "July", "julio").replace("August", "agosto").replace(
        "September", "septiembre").replace("October", "octubre").replace(
        "November", "noviembre").replace("December", "diciembre")

    pct_tareas = round((m["tareas_completadas"] / m["tareas_total"])
                       * 100) if m["tareas_total"] > 0 else 0
    pct_areas = round((m["areas_completas"] / (m["areas_completas"] +
                      m["areas_pendientes"] + m["areas_progreso"])) * 100)

    bloques = []

    # ── HEADER ──────────────────────────────────────────────
    bloques.append(heading_1("🏠 MedSol — Transformación Tecnológica"))
    bloques.append(quote(
        "El producto adecuado, en el momento adecuado, en las condiciones adecuadas."))
    bloques.append(paragraph(
        f"Última actualización: {hoy}  ·  Consultor: Emilio Vega  ·  COO: Santiago"))
    bloques.append(divider())

    # ── ESTADO GENERAL ──────────────────────────────────────
    bloques.append(heading_2("📍 Estado General del Proyecto"))
    bloques.append(callout(
        f"Fase actual: Fase 0 · Cimientos  |  Periodo: Abril – Diciembre 2026  |  Estado: En progreso",
        "🟢", "green_background"
    ))
    bloques.append(divider())

    # ── MÉTRICAS ────────────────────────────────────────────
    bloques.append(heading_2("📊 Métricas al Día de Hoy"))

    bloques.append(callout(
        f"Levantamiento de áreas: {m['areas_completas']} de {m['areas_completas'] + m['areas_pendientes'] + m['areas_progreso']} completas ({pct_areas}%)",
        "🗺️", "blue_background"
    ))
    bloques.append(callout(
        f"Tareas Fase 0: {m['tareas_completadas']} completadas / {m['tareas_en_progreso']} en progreso / {m['tareas_pendientes']} pendientes / {m['tareas_bloqueadas']} bloqueadas  —  {pct_tareas}% avance",
        "✅", "yellow_background"
    ))
    bloques.append(callout(
        f"Riesgos activos: {m['riesgos_criticos']} críticos  |  {m['riesgos_altos']} altos",
        "⚠️", "red_background" if m["riesgos_criticos"] > 0 else "gray_background"
    ))
    bloques.append(callout(
        f"Proyectos en progreso: {m['proyectos_activos']}",
        "📋", "purple_background"
    ))
    bloques.append(divider())

    # ── TAREAS PRIORITARIAS ─────────────────────────────────
    bloques.append(heading_2("🔥 Tareas de Alta Prioridad — Pendientes"))
    if m["tareas_alta_prioridad"]:
        for t in m["tareas_alta_prioridad"]:
            bloques.append(bullet(t))
    else:
        bloques.append(paragraph("✅ Sin tareas de alta prioridad pendientes."))
    bloques.append(divider())

    # ── RIESGOS CRÍTICOS ────────────────────────────────────
    bloques.append(heading_2("🚨 Riesgos Críticos Activos"))
    if m["riesgos_criticos_detalle"]:
        for r in m["riesgos_criticos_detalle"]:
            bloques.append(bullet(r))
    else:
        bloques.append(paragraph("✅ Sin riesgos críticos activos."))
    bloques.append(divider())

    # ── ESTADO LEVANTAMIENTO ────────────────────────────────
    bloques.append(heading_2("🗺️ Estado del Levantamiento por Área"))
    areas_status = [
        ("🟢", "Operaciones - Cirugías", "Completo — v1.3"),
        ("🔴", "CEDIS / Almacén", "Pendiente"),
        ("🔴", "Compras", "Pendiente — prioridad alta (triángulo operativo)"),
        ("🔴", "Ventas / Comercial", "Pendiente"),
        ("🔴", "Facturación y Cobranza", "Pendiente"),
        ("🔴", "Contabilidad / Tesorería", "Pendiente"),
        ("🔴", "TI", "Pendiente"),
        ("🔴", "Post Venta", "Pendiente"),
        ("🔴", "Capital Humano", "Pendiente"),
    ]
    for emoji, area, status in areas_status:
        bloques.append(bullet(f" {area} — {status}", bold_prefix=emoji))
    bloques.append(divider())

    # ── HITOS DEL ROADMAP ───────────────────────────────────
    bloques.append(heading_2("🧭 Hitos del Roadmap"))
    hitos = [
        ("🏗️ 30 jun 2026", "Cierre Fase 0 · Cimientos — Presentación ejecutiva al COO"),
        ("📐 30 sep 2026", "Cierre Fase 1 · Fundamentos Digitales"),
        ("⚙️ 31 dic 2026", "Cierre Fase 2 · Automatización — Fin del periodo activo"),
        ("⏸️ Ene–Jun 2027", "Pausa programada de la consultoría"),
        ("🧠 Jul 2027+",   "Fase 3 · Inteligencia y Crecimiento"),
    ]
    for fecha, descripcion in hitos:
        bloques.append(bullet(f" {descripcion}", bold_prefix=fecha))
    bloques.append(divider())

    # ── RITUALES DE TRABAJO ─────────────────────────────────
    bloques.append(heading_2("🗣️ Rituales de Trabajo"))
    rituales = [
        ("Daily", "15-20 min · Emilio + COO · Seguimiento diario de tareas y bloqueos"),
        ("Weekly", "45 min · Emilio + COO · Revisión de entregables y decisiones"),
        ("Phase Gate", "90 min · Emilio + COO + Director General · Cierre y aprobación de fase"),
    ]
    for tipo, desc in rituales:
        bloques.append(bullet(f" {desc}", bold_prefix=f"{tipo}: "))
    bloques.append(divider())

    # ── NAVEGACIÓN RÁPIDA ───────────────────────────────────
    bloques.append(heading_2("🔗 Navegación Rápida"))
    nav = [
        ("📘 00 · Fundamentos", "Visión tecnológica, contexto de empresa, gobernanza"),
        ("🗺️ 01 · Mapa de Áreas", "Documentación por área funcional — 9 áreas"),
        ("🧭 02 · Roadmap y Fases", "Plan de trabajo Fase 0 → Fase 3"),
        ("📋 03 · Proyectos", "6 proyectos definidos — Fase 0 a Fase 3"),
        ("✅ 04 · Tareas",
         f"{m['tareas_total']} tareas totales · Kanban por estado"),
        ("⚠️ 07 · Riesgos",
         f"8 riesgos identificados · {m['riesgos_criticos']} críticos activos"),
        ("📊 08 · Procesos", "4 procesos documentados del triángulo operativo"),
        ("💻 09 · Inventario Tecnológico", "SAP, Portal HTML, WhatsApp, Word/PDF"),
        ("🗣️ 05 · Reuniones", "Histórico de sesiones y minutas"),
        ("🎯 06 · Decisiones (ADRs)", "5 decisiones estructurales registradas"),
        ("👥 10 · Stakeholders", "Emilio, Santiago (COO), Director General"),
        ("💼 99 · Administración", "Contrato, honorarios, gobernanza de la consultoría"),
    ]
    for titulo, desc in nav:
        bloques.append(bullet(f"{titulo} — {desc}"))
    bloques.append(divider())

    # ── FOOTER ──────────────────────────────────────────────
    bloques.append(callout(
        "Este dashboard se actualiza ejecutando: PYTHONPATH=. python -u scripts/05b_home_dashboard.py",
        "💡", "gray_background"
    ))

    return bloques


# ============================================================
# INYECTAR BLOQUES EN LOTES
# ============================================================

def append_blocks(page_id: str, blocks: list):
    """Agrega bloques a una página en lotes de 100."""
    BATCH = 100
    for i in range(0, len(blocks), BATCH):
        sleep()
        batch = blocks[i:i + BATCH]
        notion.blocks.children.append(block_id=page_id, children=batch)
        logger.info(
            f"  📝 Bloque {i+1}–{min(i+BATCH, len(blocks))} de {len(blocks)} inyectados")


# ============================================================
# MAIN
# ============================================================

def main():
    logger.info("=" * 60)
    logger.info("SCRIPT 05B - HOME DASHBOARD")
    logger.info("=" * 60)

    page_id = registry.get_page_id("home")
    if not page_id:
        logger.error("❌ No se encontró la página 'home' en el registry")
        return

    logger.info("\n[1/3] Limpiando página Home...")
    clear_page(page_id)

    logger.info("\n[2/3] Calculando métricas desde databases...")
    metrics = compute_metrics()

    logger.info("\n[3/3] Construyendo e inyectando dashboard...")
    blocks = build_dashboard(metrics)
    append_blocks(page_id, blocks)
    logger.info(f"  ✅ {len(blocks)} bloques inyectados")

    logger.info("\n" + "=" * 60)
    logger.info("✅ SCRIPT 05B COMPLETADO — Home Dashboard actualizado")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
