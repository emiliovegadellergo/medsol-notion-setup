# MedSol Notion Setup

Scripts de Python para construir y poblar el workspace de Notion del proyecto
**MedSol — Transformación Tecnológica**.

## Estructura

- `config/` — Configuración global y constantes del workspace
- `utils/` — Cliente de Notion, logging, helpers
- `content/markdown/` — Archivos `.md` existentes del proyecto
- `content/templates/` — Contenido generado por templates
- `scripts/` — Scripts numerados por orden de ejecución
- `logs/` — Logs de ejecución y registro de objetos creados

## Setup inicial

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Configura tu token de Notion en `.env`:

## Orden de Ejecución

```bash
source venv/bin/activate

python scripts/01_create_structure.py
python scripts/02_load_markdown.py
python scripts/03_create_templates.py
python scripts/04_create_databases.py
python scripts/05_seed_databases.py
python scripts/06_link_dashboard.py
```

## Verificar conexión

```bash
python -c "from utils.notion_client import verify_connection; verify_connection()"
```