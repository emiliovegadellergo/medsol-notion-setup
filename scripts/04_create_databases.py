"""
Script 04: Crea y puebla las 10 databases del workspace MedSol en Notion.

Para cada database:
1. Crea la database con sus propiedades
2. Puebla con datos reales derivados de los archivos .md
3. Agrega una fila [EJEMPLO] como referencia de llenado

Databases:
    1. Fases          → parent: roadmap
    2. Proyectos      → parent: proyectos
    3. Tareas         → parent: tareas
    4. Áreas          → parent: mapa_areas
    5. Reuniones      → parent: reuniones
    6. Decisiones     → parent: decisiones
    7. Riesgos        → parent: riesgos
    8. Procesos       → parent: procesos
    9. Sistemas       → parent: inventario_tech
   10. Stakeholders   → parent: stakeholders
"""

from config.settings import AREAS_SUBPAGES
from utils.notion_client import notion
from utils.helpers import logger, registry
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


RATE_DELAY = 0.4  # segundos entre requests


def sleep():
    time.sleep(RATE_DELAY)


# ============================================================
# HELPERS
# ============================================================

def create_database(parent_page_id: str, title: str, emoji: str, properties: dict) -> str:
    """Crea una database en Notion y retorna su ID."""
    sleep()
    response = notion.databases.create(
        parent={"type": "page_id", "page_id": parent_page_id},
        title=[{"type": "text", "text": {"content": f"{emoji} {title}"}}],
        properties=properties,
    )
    db_id = response["id"]
    logger.info(f"  ✅ Database '{title}' creada → {db_id}")
    return db_id


def add_row(db_id: str, properties: dict, children: list = None) -> str:
    """Agrega una fila a una database y retorna su ID."""
    sleep()
    payload = {
        "parent": {"database_id": db_id},
        "properties": properties,
    }
    if children:
        payload["children"] = children
    response = notion.pages.create(**payload)
    return response["id"]


def title_prop(text: str) -> dict:
    return {"title": [{"text": {"content": text}}]}


def rich_text_prop(text: str) -> dict:
    return {"rich_text": [{"text": {"content": text}}]}


def select_prop(name: str) -> dict:
    return {"select": {"name": name}}


def multi_select_prop(names: list) -> dict:
    return {"multi_select": [{"name": n} for n in names]}


def date_prop(start: str, end: str = None) -> dict:
    d = {"start": start}
    if end:
        d["end"] = end
    return {"date": d}


def number_prop(value: float) -> dict:
    return {"number": value}


def checkbox_prop(checked: bool) -> dict:
    return {"checkbox": checked}


def url_prop(url: str) -> dict:
    return {"url": url}


def relation_prop(page_ids: list) -> dict:
    return {"relation": [{"id": pid} for pid in page_ids]}


def database_exists(slug: str) -> bool:
    """Verifica si ya existe la database en el registry."""
    return registry.get_database_id(slug) is not None


def save_db(slug: str, db_id: str, title: str = ""):
    """Guarda el ID de la database en el registry."""
    registry.register_database(slug, db_id, title)


# ============================================================
# 1. FASES
# ============================================================

def create_fases_db():
    slug = "db_fases"
    if database_exists(slug):
        logger.info(f"  ⏭️  Database 'Fases' ya existe — skip")
        return registry.get_database_id(slug)

    parent_id = registry.get_page_id("roadmap")
    properties = {
        "Nombre": {"title": {}},
        "Estado": {"select": {"options": [
            {"name": "En progreso", "color": "yellow"},
            {"name": "Pendiente", "color": "gray"},
            {"name": "Completada", "color": "green"},
            {"name": "Pausada", "color": "red"},
        ]}},
        "Fecha inicio": {"date": {}},
        "Fecha fin": {"date": {}},
        "Lema": {"rich_text": {}},
        "Duración estimada": {"rich_text": {}},
        "Responsable": {"rich_text": {}},
        "Notas": {"rich_text": {}},
    }
    db_id = create_database(parent_id, "Fases", "🧭", properties)
    save_db(slug, db_id, "Fases")

    # Datos reales derivados de vision-tecnologica-medsol.md
    fases = [
        {
            "Nombre": title_prop("Fase 0 · Cimientos"),
            "Estado": select_prop("En progreso"),
            "Fecha inicio": date_prop("2026-04-01"),
            "Fecha fin": date_prop("2026-06-30"),
            "Lema": rich_text_prop("Construir sobre tierra firme"),
            "Duración estimada": rich_text_prop("4-8 semanas"),
            "Responsable": rich_text_prop("Emilio Vega"),
            "Notas": rich_text_prop("Levantamiento de 9 áreas, documentación base, identificación de dolores operativos."),
        },
        {
            "Nombre": title_prop("Fase 1 · Fundamentos Digitales"),
            "Estado": select_prop("Pendiente"),
            "Fecha inicio": date_prop("2026-07-01"),
            "Fecha fin": date_prop("2026-09-30"),
            "Lema": rich_text_prop("Que todo el equipo hable el mismo idioma"),
            "Duración estimada": rich_text_prop("2-3 meses"),
            "Responsable": rich_text_prop("Emilio Vega / COO"),
            "Notas": rich_text_prop("Herramienta de comunicación, gestión de proyectos, repositorio de documentos, onboarding IA."),
        },
        {
            "Nombre": title_prop("Fase 2 · Automatización de Procesos"),
            "Estado": select_prop("Pendiente"),
            "Fecha inicio": date_prop("2026-10-01"),
            "Fecha fin": date_prop("2026-12-31"),
            "Lema": rich_text_prop("Eliminar el trabajo repetitivo para enfocarse en lo que importa"),
            "Duración estimada": rich_text_prop("3-6 meses"),
            "Responsable": rich_text_prop("Emilio Vega / Líder TI"),
            "Notas": rich_text_prop("Automatización de reportes, integración de sistemas, dashboards de métricas."),
        },
        {
            "Nombre": title_prop("Fase 3 · Inteligencia y Crecimiento"),
            "Estado": select_prop("Pendiente"),
            "Fecha inicio": date_prop("2027-01-01"),
            "Fecha fin": None,
            "Lema": rich_text_prop("Usar datos para tomar mejores decisiones"),
            "Duración estimada": rich_text_prop("Ongoing"),
            "Responsable": rich_text_prop("COO / Dirección General"),
            "Notas": rich_text_prop("Análisis predictivo, segmentación de clientes, agentes IA especializados por área."),
        },
    ]

    for f in fases:
        if f["Fecha fin"] is None:
            del f["Fecha fin"]
        add_row(db_id, f)
        logger.info(f"    ➕ {f['Nombre']['title'][0]['text']['content']}")

    # Fila ejemplo
    add_row(db_id, {
        "Nombre": title_prop("[EJEMPLO] Fase X · Nombre de Fase"),
        "Estado": select_prop("Pendiente"),
        "Fecha inicio": date_prop("2027-07-01"),
        "Fecha fin": date_prop("2027-12-31"),
        "Lema": rich_text_prop("Lema descriptivo de la fase"),
        "Duración estimada": rich_text_prop("X meses"),
        "Responsable": rich_text_prop("Nombre del responsable"),
        "Notas": rich_text_prop("Descripción de las iniciativas principales de esta fase."),
    })
    logger.info(f"    ➕ [EJEMPLO] fila de referencia agregada")
    return db_id


# ============================================================
# 2. ÁREAS
# ============================================================

def create_areas_db():
    slug = "db_areas"
    if database_exists(slug):
        logger.info(f"  ⏭️  Database 'Áreas' ya existe — skip")
        return registry.get_database_id(slug)

    parent_id = registry.get_page_id("mapa_areas")
    properties = {
        "Área": {"title": {}},
        "Estado levantamiento": {"select": {"options": [
            {"name": "Completo", "color": "green"},
            {"name": "En progreso", "color": "yellow"},
            {"name": "Pendiente", "color": "gray"},
        ]}},
        "Líder": {"rich_text": {}},
        "Descripción": {"rich_text": {}},
        "Parte del triángulo operativo": {"checkbox": {}},
        "Prioridad": {"select": {"options": [
            {"name": "Alta", "color": "red"},
            {"name": "Media", "color": "yellow"},
            {"name": "Baja", "color": "gray"},
        ]}},
    }
    db_id = create_database(parent_id, "Áreas", "🗺️", properties)
    save_db(slug, db_id, "Áreas")

    # Datos reales derivados de medsol-coordinacion-areas.md y settings.py
    areas = [
        {
            "Área": title_prop("Operaciones - Cirugías"),
            "Estado levantamiento": select_prop("Completo"),
            "Líder": rich_text_prop("Líder Operativo de Cirugías"),
            "Descripción": rich_text_prop("Núcleo logístico: coordina programaciones, inventario, esterilización, conciliación y remisión post-cirugía."),
            "Parte del triángulo operativo": checkbox_prop(True),
            "Prioridad": select_prop("Alta"),
        },
        {
            "Área": title_prop("CEDIS / Almacén"),
            "Estado levantamiento": select_prop("Pendiente"),
            "Líder": rich_text_prop("Líder Operativo"),
            "Descripción": rich_text_prop("Inventario central de respaldo. Recibe producto de importación y surte a Operaciones."),
            "Parte del triángulo operativo": checkbox_prop(True),
            "Prioridad": select_prop("Alta"),
        },
        {
            "Área": title_prop("Compras"),
            "Estado levantamiento": select_prop("Pendiente"),
            "Líder": rich_text_prop("Coordinador de Compras"),
            "Descripción": rich_text_prop("Gestiona órdenes de importación y abastecimiento. Principal punto de fricción del triángulo operativo."),
            "Parte del triángulo operativo": checkbox_prop(True),
            "Prioridad": select_prop("Alta"),
        },
        {
            "Área": title_prop("Ventas / Comercial"),
            "Estado levantamiento": select_prop("Pendiente"),
            "Líder": rich_text_prop("Líder Comercial"),
            "Descripción": rich_text_prop("Gestiona relación con médicos y hospitales. Puerta de entrada de nuevos clientes."),
            "Parte del triángulo operativo": checkbox_prop(False),
            "Prioridad": select_prop("Media"),
        },
        {
            "Área": title_prop("Facturación y Cobranza"),
            "Estado levantamiento": select_prop("Pendiente"),
            "Líder": rich_text_prop("Líder de Administración y Finanzas"),
            "Descripción": rich_text_prop("Recibe remisión de Operaciones, genera facturas y hace seguimiento de pagos. Usa SAP."),
            "Parte del triángulo operativo": checkbox_prop(False),
            "Prioridad": select_prop("Alta"),
        },
        {
            "Área": title_prop("Contabilidad / Tesorería"),
            "Estado levantamiento": select_prop("Pendiente"),
            "Líder": rich_text_prop("Líder de Administración y Finanzas"),
            "Descripción": rich_text_prop("Registro de operaciones financieras y gestión de cuentas por pagar."),
            "Parte del triángulo operativo": checkbox_prop(False),
            "Prioridad": select_prop("Media"),
        },
        {
            "Área": title_prop("TI"),
            "Estado levantamiento": select_prop("Pendiente"),
            "Líder": rich_text_prop("Líder TI"),
            "Descripción": rich_text_prop("Responsable del portal HTML de Operaciones y SAP. Área natural para implementar mejoras tecnológicas."),
            "Parte del triángulo operativo": checkbox_prop(False),
            "Prioridad": select_prop("Alta"),
        },
        {
            "Área": title_prop("Post Venta"),
            "Estado levantamiento": select_prop("Pendiente"),
            "Líder": rich_text_prop("Por confirmar"),
            "Descripción": rich_text_prop("Seguimiento posterior a la cirugía. Proceso no levantado formalmente."),
            "Parte del triángulo operativo": checkbox_prop(False),
            "Prioridad": select_prop("Media"),
        },
        {
            "Área": title_prop("Capital Humano"),
            "Estado levantamiento": select_prop("Pendiente"),
            "Líder": rich_text_prop("Líder de Capital Humano"),
            "Descripción": rich_text_prop("Gestión de personal, reclutamiento y nómina."),
            "Parte del triángulo operativo": checkbox_prop(False),
            "Prioridad": select_prop("Baja"),
        },
    ]

    for a in areas:
        add_row(db_id, a)
        logger.info(f"    ➕ {a['Área']['title'][0]['text']['content']}")

    add_row(db_id, {
        "Área": title_prop("[EJEMPLO] Nombre del Área"),
        "Estado levantamiento": select_prop("Pendiente"),
        "Líder": rich_text_prop("Nombre del líder responsable"),
        "Descripción": rich_text_prop("Descripción breve de la función del área."),
        "Parte del triángulo operativo": checkbox_prop(False),
        "Prioridad": select_prop("Media"),
    })
    logger.info(f"    ➕ [EJEMPLO] fila de referencia agregada")
    return db_id


# ============================================================
# 3. PROYECTOS
# ============================================================

def create_proyectos_db():
    slug = "db_proyectos"
    if database_exists(slug):
        logger.info(f"  ⏭️  Database 'Proyectos' ya existe — skip")
        return registry.get_database_id(slug)

    parent_id = registry.get_page_id("proyectos")
    properties = {
        "Proyecto": {"title": {}},
        "Fase": {"rich_text": {}},
        "Área(s) involucrada(s)": {"rich_text": {}},
        "Estado": {"select": {"options": [
            {"name": "En progreso", "color": "yellow"},
            {"name": "Pendiente", "color": "gray"},
            {"name": "Completado", "color": "green"},
            {"name": "Bloqueado", "color": "red"},
            {"name": "Cancelado", "color": "default"},
        ]}},
        "Prioridad": {"select": {"options": [
            {"name": "🔴 Alta", "color": "red"},
            {"name": "🟡 Media", "color": "yellow"},
            {"name": "🟢 Estratégica", "color": "green"},
        ]}},
        "Fecha inicio": {"date": {}},
        "Fecha fin": {"date": {}},
        "Responsable": {"rich_text": {}},
        "Descripción": {"rich_text": {}},
    }
    db_id = create_database(parent_id, "Proyectos", "📋", properties)
    save_db(slug, db_id, "Proyectos")

    # Proyectos derivados de medsol-coordinacion-areas.md (tabla oportunidades de mejora)
    proyectos = [
        {
            "Proyecto": title_prop("Levantamiento de 9 Áreas — Fase 0"),
            "Fase": rich_text_prop("Fase 0 · Cimientos"),
            "Área(s) involucrada(s)": rich_text_prop("Todas las áreas"),
            "Estado": select_prop("En progreso"),
            "Prioridad": select_prop("🔴 Alta"),
            "Fecha inicio": date_prop("2026-04-01"),
            "Fecha fin": date_prop("2026-06-30"),
            "Responsable": rich_text_prop("Emilio Vega"),
            "Descripción": rich_text_prop("Documentar procesos, roles, herramientas y dolores de las 9 áreas funcionales de MedSol."),
        },
        {
            "Proyecto": title_prop("Inventario Digital en Tiempo Real"),
            "Fase": rich_text_prop("Fase 2 · Automatización"),
            "Área(s) involucrada(s)": rich_text_prop("Operaciones, CEDIS"),
            "Estado": select_prop("Pendiente"),
            "Prioridad": select_prop("🔴 Alta"),
            "Fecha inicio": date_prop("2026-10-01"),
            "Fecha fin": date_prop("2026-12-31"),
            "Responsable": rich_text_prop("Emilio Vega / Líder TI"),
            "Descripción": rich_text_prop("Implementar base de datos viva de BOMs y charolas con trazabilidad por instrumento."),
        },
        {
            "Proyecto": title_prop("Rediseño Portal de Operaciones"),
            "Fase": rich_text_prop("Fase 2 · Automatización"),
            "Área(s) involucrada(s)": rich_text_prop("Operaciones, TI, Facturación"),
            "Estado": select_prop("Pendiente"),
            "Prioridad": select_prop("🔴 Alta"),
            "Fecha inicio": date_prop("2026-10-01"),
            "Fecha fin": date_prop("2026-12-31"),
            "Responsable": rich_text_prop("Líder TI / Emilio Vega"),
            "Descripción": rich_text_prop("Reemplazar o rediseñar el portal HTML actual de Operaciones integrando remisión → SAP."),
        },
        {
            "Proyecto": title_prop("Sistema de Punto de Reorden — Compras"),
            "Fase": rich_text_prop("Fase 2 · Automatización"),
            "Área(s) involucrada(s)": rich_text_prop("Compras, CEDIS"),
            "Estado": select_prop("Pendiente"),
            "Prioridad": select_prop("🟡 Media"),
            "Fecha inicio": date_prop("2026-10-01"),
            "Fecha fin": date_prop("2026-12-31"),
            "Responsable": rich_text_prop("Coordinador de Compras / Emilio Vega"),
            "Descripción": rich_text_prop("Definir e implementar alertas de abastecimiento para evitar atrasos en el triángulo operativo."),
        },
        {
            "Proyecto": title_prop("CRM para Gestión de Médicos"),
            "Fase": rich_text_prop("Fase 2 · Automatización"),
            "Área(s) involucrada(s)": rich_text_prop("Ventas, Operaciones"),
            "Estado": select_prop("Pendiente"),
            "Prioridad": select_prop("🟡 Media"),
            "Fecha inicio": date_prop("2026-10-01"),
            "Fecha fin": date_prop("2026-12-31"),
            "Responsable": rich_text_prop("Líder Comercial / Emilio Vega"),
            "Descripción": rich_text_prop("Implementar CRM para gestión de médicos, pipeline de cirugías y seguimiento comercial."),
        },
        {
            "Proyecto": title_prop("Dashboards de Rentabilidad por Cirugía"),
            "Fase": rich_text_prop("Fase 3 · Inteligencia y Crecimiento"),
            "Área(s) involucrada(s)": rich_text_prop("Todas las áreas"),
            "Estado": select_prop("Pendiente"),
            "Prioridad": select_prop("🟢 Estratégica"),
            "Fecha inicio": date_prop("2027-01-01"),
            "Fecha fin": date_prop("2027-06-30"),
            "Responsable": rich_text_prop("Emilio Vega / COO"),
            "Descripción": rich_text_prop("BI/DA: dashboards de rentabilidad por cirugía, médico y procedimiento para toma de decisiones."),
        },
    ]

    for p in proyectos:
        add_row(db_id, p)
        logger.info(f"    ➕ {p['Proyecto']['title'][0]['text']['content']}")

    add_row(db_id, {
        "Proyecto": title_prop("[EJEMPLO] Nombre del Proyecto"),
        "Fase": rich_text_prop("Fase X · Nombre"),
        "Área(s) involucrada(s)": rich_text_prop("Área A, Área B"),
        "Estado": select_prop("Pendiente"),
        "Prioridad": select_prop("🟡 Media"),
        "Fecha inicio": date_prop("2026-01-01"),
        "Fecha fin": date_prop("2026-03-31"),
        "Responsable": rich_text_prop("Nombre del responsable"),
        "Descripción": rich_text_prop("Descripción del objetivo del proyecto y su impacto esperado."),
    })
    logger.info(f"    ➕ [EJEMPLO] fila de referencia agregada")
    return db_id


# ============================================================
# 4. TAREAS
# ============================================================

def create_tareas_db():
    slug = "db_tareas"
    if database_exists(slug):
        logger.info(f"  ⏭️  Database 'Tareas' ya existe — skip")
        return registry.get_database_id(slug)

    parent_id = registry.get_page_id("tareas")
    properties = {
        "Tarea": {"title": {}},
        "Proyecto": {"rich_text": {}},
        "Fase": {"rich_text": {}},
        "Estado": {"select": {"options": [
            {"name": "Pendiente", "color": "gray"},
            {"name": "En progreso", "color": "yellow"},
            {"name": "Bloqueada", "color": "red"},
            {"name": "Completada", "color": "green"},
        ]}},
        "Prioridad": {"select": {"options": [
            {"name": "Alta", "color": "red"},
            {"name": "Media", "color": "yellow"},
            {"name": "Baja", "color": "gray"},
        ]}},
        "Responsable": {"rich_text": {}},
        "Fecha límite": {"date": {}},
        "Notas": {"rich_text": {}},
    }
    db_id = create_database(parent_id, "Tareas", "✅", properties)
    save_db(slug, db_id, "Tareas")

    # Entregables de Fase 0 derivados de vision-tecnologica-medsol.md
    tareas = [
        ("Completar archivo de contexto de empresa", "Levantamiento de 9 Áreas — Fase 0",
         "Alta", "2026-05-15", "Emilio Vega", "Completada"),
        ("Levantar área: Operaciones - Cirugías", "Levantamiento de 9 Áreas — Fase 0",
         "Alta", "2026-04-30", "Emilio Vega", "Completada"),
        ("Levantar área: CEDIS / Almacén", "Levantamiento de 9 Áreas — Fase 0",
         "Alta", "2026-05-15", "Emilio Vega", "Pendiente"),
        ("Levantar área: Compras", "Levantamiento de 9 Áreas — Fase 0",
         "Alta", "2026-05-15", "Emilio Vega", "Pendiente"),
        ("Levantar área: Ventas / Comercial", "Levantamiento de 9 Áreas — Fase 0",
         "Media", "2026-05-30", "Emilio Vega", "Pendiente"),
        ("Levantar área: Facturación y Cobranza", "Levantamiento de 9 Áreas — Fase 0",
         "Alta", "2026-05-30", "Emilio Vega", "Pendiente"),
        ("Levantar área: TI", "Levantamiento de 9 Áreas — Fase 0",
         "Alta", "2026-05-30", "Emilio Vega", "Pendiente"),
        ("Levantar área: Contabilidad / Tesorería", "Levantamiento de 9 Áreas — Fase 0",
         "Media", "2026-06-15", "Emilio Vega", "Pendiente"),
        ("Levantar área: Post Venta", "Levantamiento de 9 Áreas — Fase 0",
         "Media", "2026-06-15", "Emilio Vega", "Pendiente"),
        ("Levantar área: Capital Humano", "Levantamiento de 9 Áreas — Fase 0",
         "Baja", "2026-06-15", "Emilio Vega", "Pendiente"),
        ("Inventario de herramientas y sistemas existentes",
         "Levantamiento de 9 Áreas — Fase 0", "Alta", "2026-05-30", "Emilio Vega", "Pendiente"),
        ("Identificar los 3 principales dolores operativos",
         "Levantamiento de 9 Áreas — Fase 0", "Alta", "2026-06-15", "Emilio Vega", "Pendiente"),
        ("Roadmap preliminar priorizado por impacto y esfuerzo",
         "Levantamiento de 9 Áreas — Fase 0", "Alta", "2026-06-30", "Emilio Vega", "Pendiente"),
        ("Presentación ejecutiva de cierre Fase 0 para COO",
         "Levantamiento de 9 Áreas — Fase 0", "Alta", "2026-06-30", "Emilio Vega", "Pendiente"),
        ("Redactar hoja mínima de términos del contrato", "Levantamiento de 9 Áreas — Fase 0",
         "Alta", "2026-05-01", "Emilio Vega / COO", "Pendiente"),
        ("Definir honorarios mensuales con COO", "Levantamiento de 9 Áreas — Fase 0",
         "Alta", "2026-05-01", "Emilio Vega / COO", "Pendiente"),
        ("Solicitar acceso a SAP y Portal HTML", "Levantamiento de 9 Áreas — Fase 0",
         "Media", "2026-05-15", "Emilio Vega", "Pendiente"),
        ("Evaluar herramienta de grabación de entrevistas",
         "Levantamiento de 9 Áreas — Fase 0", "Baja", "2026-05-15", "Emilio Vega", "Pendiente"),
    ]

    for nombre, proyecto, prioridad, fecha, responsable, estado in tareas:
        add_row(db_id, {
            "Tarea": title_prop(nombre),
            "Proyecto": rich_text_prop(proyecto),
            "Fase": rich_text_prop("Fase 0 · Cimientos"),
            "Estado": select_prop(estado),
            "Prioridad": select_prop(prioridad),
            "Responsable": rich_text_prop(responsable),
            "Fecha límite": date_prop(fecha),
            "Notas": rich_text_prop(""),
        })
        logger.info(f"    ➕ {nombre}")

    add_row(db_id, {
        "Tarea": title_prop("[EJEMPLO] Descripción de la tarea"),
        "Proyecto": rich_text_prop("Nombre del proyecto padre"),
        "Fase": rich_text_prop("Fase X · Nombre"),
        "Estado": select_prop("Pendiente"),
        "Prioridad": select_prop("Media"),
        "Responsable": rich_text_prop("Nombre del responsable"),
        "Fecha límite": date_prop("2026-12-31"),
        "Notas": rich_text_prop("Contexto adicional, bloqueos o dependencias de esta tarea."),
    })
    logger.info(f"    ➕ [EJEMPLO] fila de referencia agregada")
    return db_id


# ============================================================
# 5. STAKEHOLDERS
# ============================================================

def create_stakeholders_db():
    slug = "db_stakeholders"
    if database_exists(slug):
        logger.info(f"  ⏭️  Database 'Stakeholders' ya existe — skip")
        return registry.get_database_id(slug)

    parent_id = registry.get_page_id("stakeholders")
    properties = {
        "Nombre": {"title": {}},
        "Rol": {"rich_text": {}},
        "Área": {"rich_text": {}},
        "Tipo": {"select": {"options": [
            {"name": "Interno", "color": "blue"},
            {"name": "Externo", "color": "purple"},
            {"name": "Consultor", "color": "yellow"},
        ]}},
        "Nivel de influencia": {"select": {"options": [
            {"name": "Alto", "color": "red"},
            {"name": "Medio", "color": "yellow"},
            {"name": "Bajo", "color": "gray"},
        ]}},
        "Contacto": {"rich_text": {}},
        "Notas": {"rich_text": {}},
    }
    db_id = create_database(parent_id, "Stakeholders", "👥", properties)
    save_db(slug, db_id, "Stakeholders")

    stakeholders = [
        {
            "Nombre": title_prop("Emilio Vega"),
            "Rol": rich_text_prop("Consultor de Datos e IA"),
            "Área": rich_text_prop("Consultoría externa"),
            "Tipo": select_prop("Consultor"),
            "Nivel de influencia": select_prop("Alto"),
            "Contacto": rich_text_prop("emiliovega.medsol@gmail.com"),
            "Notas": rich_text_prop("Responsable de la implementación tecnológica Fase 0-3. RESICO. Periodo: Abr 2026 – Dic 2026."),
        },
        {
            "Nombre": title_prop("Santiago (COO)"),
            "Rol": rich_text_prop("Chief Operating Officer"),
            "Área": rich_text_prop("Dirección"),
            "Tipo": select_prop("Interno"),
            "Nivel de influencia": select_prop("Alto"),
            "Contacto": rich_text_prop("Por confirmar"),
            "Notas": rich_text_prop("Primo de Emilio. Interlocutor principal del proyecto. Aprueba fases y presupuesto tecnológico."),
        },
        {
            "Nombre": title_prop("Director General"),
            "Rol": rich_text_prop("Director General"),
            "Área": rich_text_prop("Dirección"),
            "Tipo": select_prop("Interno"),
            "Nivel de influencia": select_prop("Alto"),
            "Contacto": rich_text_prop("Por confirmar"),
            "Notas": rich_text_prop("Cabeza de ambas unidades de negocio (médica e inmobiliaria). Aprobación estratégica final."),
        },
    ]

    for s in stakeholders:
        add_row(db_id, s)
        logger.info(f"    ➕ {s['Nombre']['title'][0]['text']['content']}")

    add_row(db_id, {
        "Nombre": title_prop("[EJEMPLO] Nombre Apellido"),
        "Rol": rich_text_prop("Título del rol en la empresa"),
        "Área": rich_text_prop("Área funcional"),
        "Tipo": select_prop("Interno"),
        "Nivel de influencia": select_prop("Medio"),
        "Contacto": rich_text_prop("correo@dominio.com / ext. 000"),
        "Notas": rich_text_prop("Notas relevantes sobre el stakeholder y su relación con el proyecto."),
    })
    logger.info(f"    ➕ [EJEMPLO] fila de referencia agregada")
    return db_id


# ============================================================
# 6. RIESGOS
# ============================================================

def create_riesgos_db():
    slug = "db_riesgos"
    if database_exists(slug):
        logger.info(f"  ⏭️  Database 'Riesgos' ya existe — skip")
        return registry.get_database_id(slug)

    parent_id = registry.get_page_id("riesgos")
    properties = {
        "Riesgo": {"title": {}},
        "Categoría": {"select": {"options": [
            {"name": "Operativo", "color": "red"},
            {"name": "Tecnológico", "color": "blue"},
            {"name": "Comercial", "color": "purple"},
            {"name": "Organizacional", "color": "yellow"},
            {"name": "Financiero", "color": "green"},
        ]}},
        "Área(s) afectada(s)": {"rich_text": {}},
        "Probabilidad (1-5)": {"number": {}},
        "Impacto (1-5)": {"number": {}},
        "Score (P×I)": {"number": {}},
        "Nivel": {"select": {"options": [
            {"name": "Crítico", "color": "red"},
            {"name": "Alto", "color": "orange"},
            {"name": "Medio", "color": "yellow"},
            {"name": "Bajo", "color": "gray"},
        ]}},
        "Contramedida": {"rich_text": {}},
        "Responsable": {"rich_text": {}},
        "Estado": {"select": {"options": [
            {"name": "Activo", "color": "red"},
            {"name": "Mitigado", "color": "green"},
            {"name": "Aceptado", "color": "yellow"},
            {"name": "Cerrado", "color": "gray"},
        ]}},
    }
    db_id = create_database(parent_id, "Riesgos", "⚠️", properties)
    save_db(slug, db_id, "Riesgos")

    # 8 riesgos derivados de medsol-coordinacion-areas.md y operaciones.md
    riesgos = [
        ("Compras no coloca órdenes a tiempo → retraso en cascada al triángulo", "Operativo", "Compras, CEDIS, Operaciones", 4,
         5, "Crítico", "Implementar punto de reorden y alertas automáticas de abastecimiento.", "COO / Coordinador de Compras"),
        ("Sin inventario digital: decisiones por conocimiento tácito", "Tecnológico", "Operaciones, CEDIS", 5, 4,
         "Crítico", "Digitalizar matriz BOM e inventario de charolas con trazabilidad.", "Emilio Vega / Líder TI"),
        ("Pérdida de conocimiento si persona clave sale del equipo", "Organizacional", "Operaciones", 3, 5, "Alto",
         "Documentar procesos y fichas técnicas. Reducir dependencia del conocimiento tácito.", "COO / Emilio Vega"),
        ("Portal HTML de Operaciones no cumple necesidades del área", "Tecnológico", "Operaciones, TI", 5, 4, "Crítico",
         "Auditar el portal actual y diseñar reemplazo funcional integrado a SAP.", "Líder TI / Emilio Vega"),
        ("Comunicación informal (WhatsApp) sin trazabilidad ni historial", "Operativo", "Operaciones", 5, 3,
         "Alto", "Implementar canal estructurado para recepción de programaciones.", "Líder Operativo de Cirugías"),
        ("Sin atribución de costos por cirugía — margen real desconocido", "Financiero", "Operaciones, Facturación", 4,
         4, "Alto", "Diseñar modelo de costeo por cirugía integrado a SAP.", "Líder de Administración / Emilio Vega"),
        ("Instrumental perdido o con paradero desconocido", "Operativo", "Operaciones, CEDIS", 3, 4, "Alto",
         "Implementar trazabilidad con RFID o QR médico en cada instrumento.", "Coordinador de Almacén"),
        ("SAP aislado — sin integración con otros sistemas", "Tecnológico", "Facturación, TI", 4, 3,
         "Alto", "Auditar SAP y diseñar mapa de integraciones necesarias.", "Líder TI / Emilio Vega"),
    ]

    for nombre, categoria, areas, prob, impacto, nivel, contramedida, responsable in riesgos:
        add_row(db_id, {
            "Riesgo": title_prop(nombre),
            "Categoría": select_prop(categoria),
            "Área(s) afectada(s)": rich_text_prop(areas),
            "Probabilidad (1-5)": number_prop(prob),
            "Impacto (1-5)": number_prop(impacto),
            "Score (P×I)": number_prop(prob * impacto),
            "Nivel": select_prop(nivel),
            "Contramedida": rich_text_prop(contramedida),
            "Responsable": rich_text_prop(responsable),
            "Estado": select_prop("Activo"),
        })
        logger.info(f"    ➕ {nombre[:60]}...")

    add_row(db_id, {
        "Riesgo": title_prop("[EJEMPLO] Descripción del riesgo identificado"),
        "Categoría": select_prop("Operativo"),
        "Área(s) afectada(s)": rich_text_prop("Área A, Área B"),
        "Probabilidad (1-5)": number_prop(3),
        "Impacto (1-5)": number_prop(3),
        "Score (P×I)": number_prop(9),
        "Nivel": select_prop("Medio"),
        "Contramedida": rich_text_prop("Acción concreta para mitigar o eliminar el riesgo."),
        "Responsable": rich_text_prop("Nombre del responsable de ejecutar la contramedida."),
        "Estado": select_prop("Activo"),
    })
    logger.info(f"    ➕ [EJEMPLO] fila de referencia agregada")
    return db_id


# ============================================================
# 7. REUNIONES
# ============================================================

def create_reuniones_db():
    slug = "db_reuniones"
    if database_exists(slug):
        logger.info(f"  ⏭️  Database 'Reuniones' ya existe — skip")
        return registry.get_database_id(slug)

    parent_id = registry.get_page_id("reuniones")
    properties = {
        "Reunión": {"title": {}},
        "Tipo": {"select": {"options": [
            {"name": "Daily", "color": "blue"},
            {"name": "Weekly", "color": "green"},
            {"name": "Phase Gate", "color": "red"},
            {"name": "Ad hoc", "color": "gray"},
            {"name": "Levantamiento", "color": "yellow"},
        ]}},
        "Fecha": {"date": {}},
        "Duración (min)": {"number": {}},
        "Participantes": {"rich_text": {}},
        "Proyecto relacionado": {"rich_text": {}},
        "Acuerdos": {"rich_text": {}},
        "Próximos pasos": {"rich_text": {}},
    }
    db_id = create_database(parent_id, "Reuniones y Minutas", "🗣️", properties)
    save_db(slug, db_id, "Reuniones")

    # Rituales de trabajo derivados del handoff
    reuniones = [
        {
            "Reunión": title_prop("Daily — Seguimiento diario COO"),
            "Tipo": select_prop("Daily"),
            "Fecha": date_prop("2026-04-22"),
            "Duración (min)": number_prop(20),
            "Participantes": rich_text_prop("Emilio Vega, Santiago (COO)"),
            "Proyecto relacionado": rich_text_prop("Levantamiento de 9 Áreas — Fase 0"),
            "Acuerdos": rich_text_prop("Ritual recurrente. 15-20 min. Seguimiento de tareas activas y bloqueos."),
            "Próximos pasos": rich_text_prop("Mantener como ritual semanal durante Fase 0."),
        },
        {
            "Reunión": title_prop("Weekly — Revisión semanal de avance"),
            "Tipo": select_prop("Weekly"),
            "Fecha": date_prop("2026-04-25"),
            "Duración (min)": number_prop(45),
            "Participantes": rich_text_prop("Emilio Vega, Santiago (COO)"),
            "Proyecto relacionado": rich_text_prop("Levantamiento de 9 Áreas — Fase 0"),
            "Acuerdos": rich_text_prop("Ritual recurrente. 45 min. Revisión de entregables, decisiones pendientes y priorización."),
            "Próximos pasos": rich_text_prop("Agendar primera sesión formal."),
        },
        {
            "Reunión": title_prop("Phase Gate — Cierre Fase 0 y arranque Fase 1"),
            "Tipo": select_prop("Phase Gate"),
            "Fecha": date_prop("2026-06-30"),
            "Duración (min)": number_prop(90),
            "Participantes": rich_text_prop("Emilio Vega, Santiago (COO), Director General"),
            "Proyecto relacionado": rich_text_prop("Levantamiento de 9 Áreas — Fase 0"),
            "Acuerdos": rich_text_prop("Presentación ejecutiva de resultados Fase 0. Aprobación de roadmap Fase 1."),
            "Próximos pasos": rich_text_prop("Preparar presentación ejecutiva antes del 30 de junio."),
        },
    ]

    for r in reuniones:
        add_row(db_id, r)
        logger.info(f"    ➕ {r['Reunión']['title'][0]['text']['content']}")

    add_row(db_id, {
        "Reunión": title_prop("[EJEMPLO] Nombre de la reunión — Fecha"),
        "Tipo": select_prop("Ad hoc"),
        "Fecha": date_prop("2026-12-31"),
        "Duración (min)": number_prop(60),
        "Participantes": rich_text_prop("Nombre 1, Nombre 2"),
        "Proyecto relacionado": rich_text_prop("Nombre del proyecto relacionado"),
        "Acuerdos": rich_text_prop("Resumen de los acuerdos tomados en la reunión."),
        "Próximos pasos": rich_text_prop("Acciones concretas acordadas con responsable y fecha."),
    })
    logger.info(f"    ➕ [EJEMPLO] fila de referencia agregada")
    return db_id


# ============================================================
# 8. DECISIONES (ADRs)
# ============================================================

def create_decisiones_db():
    slug = "db_decisiones"
    if database_exists(slug):
        logger.info(f"  ⏭️  Database 'Decisiones' ya existe — skip")
        return registry.get_database_id(slug)

    parent_id = registry.get_page_id("decisiones")
    properties = {
        "Decisión": {"title": {}},
        "Fecha": {"date": {}},
        "Tomada por": {"rich_text": {}},
        "Contexto": {"rich_text": {}},
        "Alternativas consideradas": {"rich_text": {}},
        "Justificación": {"rich_text": {}},
        "Estado": {"select": {"options": [
            {"name": "Vigente", "color": "green"},
            {"name": "Revisada", "color": "yellow"},
            {"name": "Revertida", "color": "red"},
        ]}},
    }
    db_id = create_database(parent_id, "Decisiones (ADRs)", "🎯", properties)
    save_db(slug, db_id, "Decisiones")

    # ADRs derivados del handoff de sesión anterior
    decisiones = [
        {
            "Decisión": title_prop("Setup del workspace Notion vía scripts Python"),
            "Fecha": date_prop("2026-04-21"),
            "Tomada por": rich_text_prop("Emilio Vega"),
            "Contexto": rich_text_prop("Se necesitaba crear 34 páginas jerárquicas en Notion con contenido."),
            "Alternativas consideradas": rich_text_prop("Setup manual página por página en Notion UI."),
            "Justificación": rich_text_prop("Scripts Python son reproducibles, versionables y escalables. Emilio tiene background técnico."),
            "Estado": select_prop("Vigente"),
        },
        {
            "Decisión": title_prop("Usar correo profesional emiliovega.medsol@gmail.com"),
            "Fecha": date_prop("2026-04-21"),
            "Tomada por": rich_text_prop("Emilio Vega"),
            "Contexto": rich_text_prop("Se necesitaba separar identidad profesional del proyecto MedSol."),
            "Alternativas consideradas": rich_text_prop("Correo corporativo @med-sol.mx, dominio propio."),
            "Justificación": rich_text_prop("Dominio propio pospuesto hasta fundación de empresa formal. Gmail profesional como solución provisional."),
            "Estado": select_prop("Vigente"),
        },
        {
            "Decisión": title_prop("Mantener cuenta Claude personal con Project dedicado a MedSol"),
            "Fecha": date_prop("2026-04-21"),
            "Tomada por": rich_text_prop("Emilio Vega"),
            "Contexto": rich_text_prop("Se evaluó si usar cuenta separada para MedSol."),
            "Alternativas consideradas": rich_text_prop("Cuenta Claude separada para MedSol."),
            "Justificación": rich_text_prop("Project dedicado en cuenta personal es suficiente para aislar el contexto sin costo adicional."),
            "Estado": select_prop("Vigente"),
        },
        {
            "Decisión": title_prop("Propiedad intelectual: todo el output es de MedSol"),
            "Fecha": date_prop("2026-04-21"),
            "Tomada por": rich_text_prop("Emilio Vega / COO"),
            "Contexto": rich_text_prop("Definición de propiedad de los entregables generados durante la consultoría."),
            "Alternativas consideradas": rich_text_prop("Propiedad compartida, licencia de uso."),
            "Justificación": rich_text_prop("El consultor conserva derecho de referencia pero todo el output operativo pertenece a MedSol."),
            "Estado": select_prop("Vigente"),
        },
        {
            "Decisión": title_prop("Contrato formal pendiente — hoja mínima de términos"),
            "Fecha": date_prop("2026-04-21"),
            "Tomada por": rich_text_prop("Emilio Vega"),
            "Contexto": rich_text_prop("Se inició el proyecto sin contrato formal firmado."),
            "Alternativas consideradas": rich_text_prop("Contrato completo, acuerdo verbal."),
            "Justificación": rich_text_prop("Se acordó redactar una hoja mínima de términos como primer paso. Pendiente de plantear al COO."),
            "Estado": select_prop("Vigente"),
        },
    ]

    for d in decisiones:
        add_row(db_id, d)
        logger.info(f"    ➕ {d['Decisión']['title'][0]['text']['content']}")

    add_row(db_id, {
        "Decisión": title_prop("[EJEMPLO] Nombre de la decisión tomada"),
        "Fecha": date_prop("2026-12-31"),
        "Tomada por": rich_text_prop("Nombre del decisor"),
        "Contexto": rich_text_prop("¿Qué problema o situación motivó esta decisión?"),
        "Alternativas consideradas": rich_text_prop("¿Qué otras opciones se evaluaron?"),
        "Justificación": rich_text_prop("¿Por qué se eligió esta opción sobre las demás?"),
        "Estado": select_prop("Vigente"),
    })
    logger.info(f"    ➕ [EJEMPLO] fila de referencia agregada")
    return db_id


# ============================================================
# 9. SISTEMAS (INVENTARIO TECNOLÓGICO)
# ============================================================

def create_sistemas_db():
    slug = "db_sistemas"
    if database_exists(slug):
        logger.info(f"  ⏭️  Database 'Sistemas' ya existe — skip")
        return registry.get_database_id(slug)

    parent_id = registry.get_page_id("inventario_tech")
    properties = {
        "Sistema": {"title": {}},
        "Tipo": {"select": {"options": [
            {"name": "ERP", "color": "blue"},
            {"name": "Portal web", "color": "green"},
            {"name": "Mensajería", "color": "yellow"},
            {"name": "Ofimática", "color": "gray"},
            {"name": "CRM", "color": "purple"},
            {"name": "BI / Analytics", "color": "pink"},
        ]}},
        "Área que lo usa": {"rich_text": {}},
        "Función": {"rich_text": {}},
        "Estado": {"select": {"options": [
            {"name": "En uso activo", "color": "green"},
            {"name": "Deficiente", "color": "red"},
            {"name": "Informal", "color": "yellow"},
            {"name": "Evaluando", "color": "blue"},
            {"name": "Descontinuado", "color": "gray"},
        ]}},
        "Brechas identificadas": {"rich_text": {}},
        "Proveedor": {"rich_text": {}},
    }
    db_id = create_database(
        parent_id, "Inventario Tecnológico", "💻", properties)
    save_db(slug, db_id, "Sistemas")

    # Sistemas derivados de medsol-coordinacion-areas.md (tabla sistemas tecnológicos)
    sistemas = [
        {
            "Sistema": title_prop("SAP"),
            "Tipo": select_prop("ERP"),
            "Área que lo usa": rich_text_prop("Facturación y Cobranza"),
            "Función": rich_text_prop("Gestión de facturación, cobranza y cuentas por pagar."),
            "Estado": select_prop("En uso activo"),
            "Brechas identificadas": rich_text_prop("Silo: no integrado con Portal de Operaciones ni otros sistemas. Captura manual entre áreas."),
            "Proveedor": rich_text_prop("SAP"),
        },
        {
            "Sistema": title_prop("Portal HTML de Operaciones"),
            "Tipo": select_prop("Portal web"),
            "Área que lo usa": rich_text_prop("Operaciones"),
            "Función": rich_text_prop("Portal de gestión de operaciones: formulario de captura, lista de hospitales, transmisión de información."),
            "Estado": select_prop("Deficiente"),
            "Brechas identificadas": rich_text_prop("No cumple las necesidades del área. Sin integración a SAP. Sin inventario ni trazabilidad de BOMs."),
            "Proveedor": rich_text_prop("Desarrollo interno (TI MedSol)"),
        },
        {
            "Sistema": title_prop("WhatsApp (grupos de operaciones)"),
            "Tipo": select_prop("Mensajería"),
            "Área que lo usa": rich_text_prop("Operaciones, Técnicos"),
            "Función": rich_text_prop("Recepción de solicitudes de programación vía PDF adjunto."),
            "Estado": select_prop("Informal"),
            "Brechas identificadas": rich_text_prop("Sin trazabilidad, sin estructura, sin historial organizado, sin integración a ningún sistema."),
            "Proveedor": rich_text_prop("Meta / WhatsApp"),
        },
        {
            "Sistema": title_prop("Word / PDF"),
            "Tipo": select_prop("Ofimática"),
            "Área que lo usa": rich_text_prop("Técnicos / Operaciones"),
            "Función": rich_text_prop("Formato de solicitud de programación. El técnico genera el documento y lo convierte a PDF."),
            "Estado": select_prop("Informal"),
            "Brechas identificadas": rich_text_prop("100% manual, sin integración, sin historial digital, depende de la persona que lo genera."),
            "Proveedor": rich_text_prop("Microsoft"),
        },
    ]

    for s in sistemas:
        add_row(db_id, s)
        logger.info(f"    ➕ {s['Sistema']['title'][0]['text']['content']}")

    add_row(db_id, {
        "Sistema": title_prop("[EJEMPLO] Nombre del sistema o herramienta"),
        "Tipo": select_prop("Portal web"),
        "Área que lo usa": rich_text_prop("Área que lo utiliza"),
        "Función": rich_text_prop("¿Para qué se usa? ¿Qué proceso soporta?"),
        "Estado": select_prop("En uso activo"),
        "Brechas identificadas": rich_text_prop("¿Qué no hace bien? ¿Qué falta? ¿Con qué no se integra?"),
        "Proveedor": rich_text_prop("Nombre del proveedor o si es desarrollo interno."),
    })
    logger.info(f"    ➕ [EJEMPLO] fila de referencia agregada")
    return db_id


# ============================================================
# 10. PROCESOS
# ============================================================

def create_procesos_db():
    slug = "db_procesos"
    if database_exists(slug):
        logger.info(f"  ⏭️  Database 'Procesos' ya existe — skip")
        return registry.get_database_id(slug)

    parent_id = registry.get_page_id("procesos")
    properties = {
        "Proceso": {"title": {}},
        "Área dueña": {"rich_text": {}},
        "Áreas involucradas": {"rich_text": {}},
        "Trigger (detonante)": {"rich_text": {}},
        "Input": {"rich_text": {}},
        "Output": {"rich_text": {}},
        "Estado de documentación": {"select": {"options": [
            {"name": "Documentado", "color": "green"},
            {"name": "En progreso", "color": "yellow"},
            {"name": "Pendiente", "color": "gray"},
        ]}},
        "Brechas identificadas": {"rich_text": {}},
        "Prioridad de mejora": {"select": {"options": [
            {"name": "Alta", "color": "red"},
            {"name": "Media", "color": "yellow"},
            {"name": "Baja", "color": "gray"},
        ]}},
    }
    db_id = create_database(parent_id, "Procesos y Diagramas", "📊", properties)
    save_db(slug, db_id, "Procesos")

    # Procesos derivados de medsol-procesos-generales.md y operaciones.md
    procesos = [
        {
            "Proceso": title_prop("Programación de Cirugía — Flujo completo"),
            "Área dueña": rich_text_prop("Operaciones"),
            "Áreas involucradas": rich_text_prop("Operaciones, CEDIS, Compras, Facturación"),
            "Trigger (detonante)": rich_text_prop("Solicitud de programación del médico vía WhatsApp (PDF)."),
            "Input": rich_text_prop("Formato de programación (Word→PDF) con requerimientos de la cirugía."),
            "Output": rich_text_prop("Remisión con materiales consumidos → input para Facturación."),
            "Estado de documentación": select_prop("En progreso"),
            "Brechas identificadas": rich_text_prop("Comunicación informal, sin trazabilidad digital, conciliación manual, inventario sin sistema."),
            "Prioridad de mejora": select_prop("Alta"),
        },
        {
            "Proceso": title_prop("Esterilización de Instrumentales"),
            "Área dueña": rich_text_prop("Operaciones"),
            "Áreas involucradas": rich_text_prop("Operaciones, Diligenciero, Hospital"),
            "Trigger (detonante)": rich_text_prop("Programación confirmada que requiere instrumental esterilizado."),
            "Input": rich_text_prop("Lista física manuscrita de instrumentales a esterilizar."),
            "Output": rich_text_prop("Instrumental esterilizado y listo en bodega de Operaciones."),
            "Estado de documentación": select_prop("En progreso"),
            "Brechas identificadas": rich_text_prop("Lista manuscrita sin respaldo digital, confirmación verbal por llamada, sin costo por cirugía atribuido."),
            "Prioridad de mejora": select_prop("Alta"),
        },
        {
            "Proceso": title_prop("Conciliación Triple Post-Cirugía"),
            "Área dueña": rich_text_prop("Operaciones"),
            "Áreas involucradas": rich_text_prop("Operaciones, Técnico/Instrumentista"),
            "Trigger (detonante)": rich_text_prop("Regreso del técnico de quirófano con material utilizado y no utilizado."),
            "Input": rich_text_prop("Orden de programación original + reporte del técnico + conteo físico de retorno."),
            "Output": rich_text_prop("Diferencia consumida = materiales a facturar. Material no consumido reintegrado a inventario."),
            "Estado de documentación": select_prop("En progreso"),
            "Brechas identificadas": rich_text_prop("Proceso 100% manual. Sin sistema de verificación digital. Tasa de error no medida."),
            "Prioridad de mejora": select_prop("Alta"),
        },
        {
            "Proceso": title_prop("Abastecimiento e Importación — Triángulo Operativo"),
            "Área dueña": rich_text_prop("Compras"),
            "Áreas involucradas": rich_text_prop("Compras, CEDIS, Operaciones"),
            "Trigger (detonante)": rich_text_prop("Nivel de inventario bajo o solicitud de reabastecimiento de Operaciones/CEDIS."),
            "Input": rich_text_prop("Necesidad de producto identificada (punto de reorden no formalizado)."),
            "Output": rich_text_prop("Producto importado disponible en CEDIS para surtir a Operaciones."),
            "Estado de documentación": select_prop("Pendiente"),
            "Brechas identificadas": rich_text_prop("Sin punto de reorden formalizado. Atrasos de Compras generan cascada de fallos en todo el triángulo."),
            "Prioridad de mejora": select_prop("Alta"),
        },
    ]

    for p in procesos:
        add_row(db_id, p)
        logger.info(f"    ➕ {p['Proceso']['title'][0]['text']['content']}")

    add_row(db_id, {
        "Proceso": title_prop("[EJEMPLO] Nombre del proceso"),
        "Área dueña": rich_text_prop("Área responsable del proceso"),
        "Áreas involucradas": rich_text_prop("Área A, Área B, Área C"),
        "Trigger (detonante)": rich_text_prop("¿Qué evento o condición inicia el proceso?"),
        "Input": rich_text_prop("¿Qué información o material entra al proceso?"),
        "Output": rich_text_prop("¿Qué produce el proceso al finalizar?"),
        "Estado de documentación": select_prop("Pendiente"),
        "Brechas identificadas": rich_text_prop("¿Qué falla, es manual, o no tiene trazabilidad en este proceso?"),
        "Prioridad de mejora": select_prop("Media"),
    })
    logger.info(f"    ➕ [EJEMPLO] fila de referencia agregada")
    return db_id


# ============================================================
# MAIN
# ============================================================

def main():
    logger.info("=" * 60)
    logger.info("SCRIPT 04 - CREAR Y POBLAR DATABASES")
    logger.info("=" * 60)

    logger.info("\n[1/10] Fases...")
    create_fases_db()

    logger.info("\n[2/10] Áreas...")
    create_areas_db()

    logger.info("\n[3/10] Proyectos...")
    create_proyectos_db()

    logger.info("\n[4/10] Tareas...")
    create_tareas_db()

    logger.info("\n[5/10] Stakeholders...")
    create_stakeholders_db()

    logger.info("\n[6/10] Riesgos...")
    create_riesgos_db()

    logger.info("\n[7/10] Reuniones...")
    create_reuniones_db()

    logger.info("\n[8/10] Decisiones (ADRs)...")
    create_decisiones_db()

    logger.info("\n[9/10] Sistemas (Inventario Tecnológico)...")
    create_sistemas_db()

    logger.info("\n[10/10] Procesos...")
    create_procesos_db()

    logger.info("\n" + "=" * 60)
    logger.info("✅ SCRIPT 04 COMPLETADO — 10 databases creadas y pobladas")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
