"""
Configuración global del proyecto MedSol Notion Setup.
Centraliza constantes, Page IDs y parámetros de ejecución.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# ============================================================
# NOTION API
# ============================================================
NOTION_TOKEN = os.getenv("NOTION_TOKEN")
NOTION_ROOT_PAGE_ID = os.getenv("NOTION_ROOT_PAGE_ID")
NOTION_API_VERSION = "2022-06-28"

# ============================================================
# PATHS
# ============================================================
CONTENT_DIR = BASE_DIR / "content"
MARKDOWN_DIR = CONTENT_DIR / "markdown"
TEMPLATES_DIR = CONTENT_DIR / "templates"
LOGS_DIR = BASE_DIR / "logs"

# Crear directorios si no existen
LOGS_DIR.mkdir(exist_ok=True)
MARKDOWN_DIR.mkdir(parents=True, exist_ok=True)
TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)

# ============================================================
# EJECUCIÓN
# ============================================================
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
RATE_LIMIT_DELAY = 0.35  # segundos entre requests (~3 req/s)
MAX_RETRIES = 3
RETRY_BACKOFF = 2  # multiplicador exponencial

# ============================================================
# ESTRUCTURA DEL WORKSPACE
# ============================================================

# Páginas principales del sidebar (nivel 1)
MAIN_PAGES = [
    {"emoji": "🏠", "title": "Home", "slug": "home"},
    {"emoji": "📘", "title": "00 · Fundamentos", "slug": "fundamentos"},
    {"emoji": "🗺️", "title": "01 · Mapa de Áreas", "slug": "mapa_areas"},
    {"emoji": "🧭", "title": "02 · Roadmap y Fases", "slug": "roadmap"},
    {"emoji": "📋", "title": "03 · Proyectos e Iniciativas", "slug": "proyectos"},
    {"emoji": "✅", "title": "04 · Tareas", "slug": "tareas"},
    {"emoji": "🗣️", "title": "05 · Reuniones y Minutas", "slug": "reuniones"},
    {"emoji": "🎯", "title": "06 · Decisiones (ADRs)", "slug": "decisiones"},
    {"emoji": "⚠️", "title": "07 · Riesgos", "slug": "riesgos"},
    {"emoji": "📊", "title": "08 · Procesos y Diagramas", "slug": "procesos"},
    {"emoji": "💻", "title": "09 · Inventario Tecnológico", "slug": "inventario_tech"},
    {"emoji": "👥", "title": "10 · Stakeholders", "slug": "stakeholders"},
    {"emoji": "📚", "title": "11 · Base de Conocimiento", "slug": "kb"},
    {"emoji": "📅", "title": "12 · Calendario", "slug": "calendario"},
    {"emoji": "💼", "title": "99 · Administración Consultoría",
        "slug": "admin_consultoria"},
]

# Sub-páginas de Fundamentos
FUNDAMENTOS_SUBPAGES = [
    {"emoji": "📍", "title": "Visión Tecnológica MedSol", "slug": "vision"},
    {"emoji": "🏢", "title": "Contexto de Empresa", "slug": "contexto_empresa"},
    {"emoji": "🔄", "title": "Procesos Generales MedSol", "slug": "procesos_generales"},
    {"emoji": "🧩", "title": "Coordinación General de Áreas",
        "slug": "coordinacion_areas"},
    {"emoji": "⚖️", "title": "Propuesta de Gobernanza", "slug": "gobernanza"},
    {"emoji": "📖", "title": "Glosario y Convenciones", "slug": "glosario"},
]

# Sub-páginas de Mapa de Áreas
AREAS_SUBPAGES = [
    {"emoji": "🏥", "title": "Operaciones - Cirugías",
        "slug": "operaciones", "status": "complete"},
    {"emoji": "📦", "title": "CEDIS / Almacén",
        "slug": "cedis", "status": "pending"},
    {"emoji": "🛒", "title": "Compras", "slug": "compras", "status": "pending"},
    {"emoji": "💼", "title": "Ventas / Comercial",
        "slug": "ventas", "status": "pending"},
    {"emoji": "💰", "title": "Facturación y Cobranza",
        "slug": "facturacion", "status": "pending"},
    {"emoji": "📊", "title": "Contabilidad / Tesorería",
        "slug": "contabilidad", "status": "pending"},
    {"emoji": "💻", "title": "TI", "slug": "ti", "status": "pending"},
    {"emoji": "🛎️", "title": "Post Venta", "slug": "postventa", "status": "pending"},
    {"emoji": "👥", "title": "Capital Humano",
        "slug": "capital_humano", "status": "pending"},
]

# Sub-páginas de Roadmap
ROADMAP_SUBPAGES = [
    {"emoji": "🏗️", "title": "Fase 0 · Cimientos", "slug": "fase_0"},
    {"emoji": "📐", "title": "Fase 1 · Fundamentos Digitales", "slug": "fase_1"},
    {"emoji": "⚙️", "title": "Fase 2 · Automatización", "slug": "fase_2"},
    {"emoji": "🧠", "title": "Fase 3 · Inteligencia y Crecimiento", "slug": "fase_3"},
]

# Mapeo de archivos .md a páginas destino
MARKDOWN_TO_PAGE = {
    "vision-tecnologica-medsol.md": "vision",
    "medsol-contexto-empresa.md": "contexto_empresa",
    "medsol-procesos-generales.md": "procesos_generales",
    "medsol-coordinacion-areas.md": "coordinacion_areas",
    "operaciones.md": "operaciones",
}
