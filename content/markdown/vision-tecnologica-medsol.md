# Visión Tecnológica MedSol
## Guía Maestra para el Uso de IA y Buenas Prácticas Tecnológicas

> Este documento es el punto de partida obligatorio para cualquier persona en MedSol que trabaje con herramientas de inteligencia artificial o participe en proyectos tecnológicos. Su propósito es garantizar que todos estemos construyendo en la misma dirección, sobre las mismas bases.
>
> Última actualización: Abril 2026 — Versión 1.0

---

## ¿Por qué existe este documento?

MedSol lleva más de 10 años conectando a los profesionales de la salud en México con los mejores productos del mundo. Hoy, la tecnología y la inteligencia artificial representan la misma oportunidad: conectar a nuestro equipo con las mejores herramientas del mundo para que podamos operar, crecer y servir mejor.

Este documento no es un manual técnico. Es una **brújula**. Nos dice hacia dónde vamos, cómo tomamos decisiones tecnológicas y cómo aseguramos que cada herramienta, proyecto o automatización que implementemos esté alineada con lo que somos y a dónde queremos llegar.

---

## Principios Fundamentales

Antes de arrancar cualquier proyecto tecnológico en MedSol, toda decisión debe evaluarse contra estos principios:

**1. Primero entender, luego construir.**
Ninguna herramienta o sistema se implementa sin antes entender el proceso humano que busca mejorar. La tecnología sirve a las personas, no al revés.

**2. Bases sólidas antes que velocidad.**
Preferimos hacer menos cosas bien hechas que muchas cosas a medias. Un proceso bien documentado y automatizado vale más que diez procesos rotos con tecnología encima.

**3. Contexto compartido, siempre.**
Toda herramienta de IA que se use en MedSol debe operar con contexto claro de la empresa, el área y el proyecto. Sin contexto, la IA improvisa. Con contexto, la IA ejecuta.

**4. Documentar para escalar.**
Lo que no está escrito no existe. Cada proceso, decisión y aprendizaje debe quedar documentado para que el conocimiento crezca con la empresa, no dependa de personas específicas.

**5. Iterar, no perfeccionar.**
Lanzamos versiones, aprendemos, mejoramos. No esperamos tener todo perfecto para empezar.

---

## La Estructura de Contexto: Nuestros Planos de Construcción

Trabajar con IA sin contexto es como contratar al mejor arquitecto del mundo y no mostrarle el terreno. Para que la IA sea realmente útil en MedSol, mantenemos una biblioteca de archivos de contexto organizados en tres niveles:

### Nivel 1 — Empresa (Base Inamovible)
Un solo archivo. Describe quiénes somos, a qué nos dedicamos, nuestra misión, visión, valores y mercado. Cambia raramente. Es el terreno sobre el que construimos todo.

📄 `medsol-contexto-empresa.md`

### Nivel 2 — Áreas (Planos Estructurales)
Un archivo por área funcional de la empresa. Describe cómo opera cada área, sus KPIs, herramientas, procesos clave y responsables. Se actualiza cuando cambian procesos importantes.

```
📁 areas/
├── ventas.md
├── operaciones.md
├── marketing.md
├── finanzas.md
└── logistica.md
```

### Nivel 3 — Proyectos (Planos de Ejecución)
Un archivo por proyecto activo. Describe el objetivo, fases, responsables, decisiones tomadas y estado actual. Vive mientras vive el proyecto.

```
📁 proyectos/
├── [nombre-proyecto].md
└── ...
```

### Regla de uso
Antes de pedirle a la IA que trabaje en cualquier tarea, se comparten los archivos de contexto relevantes. La IA no adivina — ejecuta con base en lo que sabe de nosotros.

---

## Fases de Implementación Tecnológica

La transformación tecnológica de MedSol se divide en cuatro fases. No se avanza a la siguiente sin consolidar la anterior.

---

### FASE 0 — Cimientos
**"Construir sobre tierra firme"**
**Estado actual: En progreso**

Esta es la fase en la que estamos hoy. El objetivo no es implementar nada todavía — es conocer, documentar y entender. Sin esta fase, todo lo que construyamos después tendrá grietas.

**Entregables de esta fase:**
- [ ] Archivo de contexto de empresa completo
- [ ] Mapa del equipo: roles, responsabilidades, herramientas que usan hoy
- [ ] Inventario de procesos actuales (ventas, operaciones, logística, marketing)
- [ ] Inventario de herramientas y sistemas existentes
- [ ] Identificación de los 3 principales dolores operativos
- [ ] Roadmap preliminar de proyectos priorizado por impacto y esfuerzo
- [ ] Archivos de contexto por área (borrador inicial)

**Duración estimada:** Primeras 4-8 semanas

---

### FASE 1 — Fundamentos Digitales
**"Que todo el equipo hable el mismo idioma"**
**Estado: Pendiente**

Antes de automatizar o usar IA de forma avanzada, el equipo necesita herramientas base que funcionen bien y que todos usen consistentemente.

**Iniciativas típicas de esta fase:**
- [ ] Definir y adoptar una herramienta central de comunicación (ej. Slack)
- [ ] Definir y adoptar una herramienta de gestión de proyectos y tareas
- [ ] Implementar un repositorio de documentos compartido y organizado (ej. Notion)
- [ ] Establecer convenciones básicas: cómo nombramos archivos, cómo organizamos carpetas, cómo documentamos procesos
- [ ] Onboarding básico del equipo a herramientas de IA (Claude / Cowork)
- [ ] Primeros archivos de contexto por área finalizados

**Duración estimada:** 2-3 meses

---

### FASE 2 — Automatización de Procesos
**"Eliminar el trabajo repetitivo para enfocarse en lo que importa"**
**Estado: Pendiente**

Con fundamentos sólidos, empezamos a automatizar los procesos que consumen tiempo sin agregar valor estratégico.

**Iniciativas típicas de esta fase:**
- [ ] Automatización de reportes y seguimiento de ventas
- [ ] Flujos automáticos de comunicación con clientes y proveedores
- [ ] Integración de sistemas (CRM, inventario, facturación)
- [ ] Dashboards de métricas clave por área
- [ ] Automatización de procesos de cotización y seguimiento
- [ ] Flujos de aprobación digitales

**Duración estimada:** 3-6 meses

---

### FASE 3 — Inteligencia y Crecimiento
**"Usar datos para tomar mejores decisiones"**
**Estado: Pendiente**

Con procesos automatizados y datos fluyendo, la IA se convierte en un verdadero motor de decisiones y crecimiento.

**Iniciativas típicas de esta fase:**
- [ ] Análisis predictivo de ventas y demanda
- [ ] Segmentación inteligente de clientes
- [ ] Optimización de inventario con datos históricos
- [ ] Identificación de nuevas oportunidades de mercado
- [ ] Agentes de IA especializados por área
- [ ] KPIs en tiempo real para dirección

**Duración estimada:** Ongoing

---

## Cómo Usar la IA en MedSol: Protocolo Básico

### Antes de cualquier tarea con IA:
1. **Comparte el contexto relevante** — archivo de empresa + área + proyecto si aplica
2. **Define claramente el objetivo** — ¿qué quieres lograr exactamente?
3. **Especifica el formato de salida** — ¿un documento, una tabla, un plan, un correo?

### Buenas prácticas:
- La IA es un colaborador, no un oráculo. Revisa siempre sus outputs.
- Si la IA da una respuesta genérica, es señal de que falta contexto. Agrega más.
- Los archivos de contexto son documentos vivos — actualízalos cuando cambien los procesos.
- Documenta lo que funciona: si una forma de trabajar con IA da buenos resultados, escríbela para que todo el equipo la use.

### Lo que la IA puede hacer por MedSol hoy:
- Redactar documentos, reportes, correos y presentaciones
- Analizar datos y generar insights
- Organizar y estructurar información
- Investigar mercados, competidores, tendencias
- Crear planes de proyecto detallados
- Automatizar flujos de trabajo repetitivos
- Preparar materiales de ventas personalizados

---

## Responsables y Gobierno

| Rol | Responsabilidad |
|-----|----------------|
| COO | Visión estratégica tecnológica, aprobación de fases |
| Consultor de Datos (Emilio) | Implementación, documentación, proyectos de datos e IA |
| Líderes de área | Mantener actualizados los archivos de contexto de su área |
| Todo el equipo | Seguir el protocolo de uso de IA, documentar aprendizajes |

---

## Glosario Rápido

**Archivo de contexto:** Documento markdown que describe una empresa, área o proyecto para que la IA lo use como referencia.

**Fase:** Etapa de implementación tecnológica. No se salta ninguna.

**Skill:** Flujo de trabajo reutilizable que se activa con un comando en Cowork (ej. `/data:analyze`).

**Connector:** Integración que conecta una herramienta externa (Gmail, Slack, Notion) con la IA.

---

*Este documento se revisa al inicio de cada nueva fase y cada vez que haya cambios estratégicos relevantes en la empresa.*
