# Coordinación General de Áreas — MedSol
**Med Solution del Sureste S.A. de C.V.**
Versión 1.0 · Abril 2026 · Elaboró: Emilio Vega — Consultor
*Documento vivo — se actualiza con cada sesión de levantamiento por área*

---

## Contexto Estratégico

MedSol es un **grupo empresarial con dos unidades de negocio diferenciadas**:

1. **MedSol Soluciones Médicas** — Importación y distribución de equipamiento, instrumentales e implantes ortopédicos para médicos y hospitales en México. Es el core del negocio y el foco de este análisis.
2. **Unidad Inmobiliaria** — Administración de condominios y mantenimiento de inmuebles. Opera de forma semi-independiente bajo el Líder de Inmobiliaria.

Este documento se enfoca en la unidad médica, aunque la estructura organizacional es compartida bajo un mismo Director General.

**Tamaño:** ~50 personas en total entre ambas unidades.
**Filosofía operativa:** *"El producto adecuado, en el momento adecuado, en las condiciones adecuadas."*

---

## Estructura Organizacional

```
DIRECTOR GENERAL
│
├── LÍDER COMERCIAL
│   ├── Ejecutivo de Ventas
│   └── Encargado de Tienda
│       ├── Pasantía Marketing
│       └── Vendedor de Tienda
│
├── LÍDER OPERATIVO DE CIRUGÍAS
│   └── Instrumentista Sr.
│       ├── Instrumentista Jr.
│       └── Auxiliar Técnico
│
├── LÍDER OPERATIVO  ◄─── [TRIÁNGULO OPERATIVO]
│   ├── Coordinador de Almacén (CEDIS)
│   │   ├── Auxiliar de Almacén
│   │   ├── Chofer / Diligenciario
│   │   └── Pasantía Almacén
│   └── Coordinador de Compras
│       └── Analista de Compras
│
├── LÍDER TI
│   └── Coordinador de TI
│       └── Proyectos TI
│
├── LÍDER DE CAPITAL HUMANO
│   └── Coordinador de Capital Humano
│
├── LÍDER DE ADMINISTRACIÓN Y FINANZAS
│   ├── Coordinador de Contabilidad
│   │   ├── Auxiliar de Contabilidad
│   │   └── Pasantía Facturación y Cobranza
│   ├── Tesorero
│   │   └── Analista de Cuentas por Pagar
│   └── Coordinador de Facturación y Cobranza
│       ├── Auxiliar de Facturación y Cobranza
│       └── Pasantía
│
└── LÍDER DE INMOBILIARIA
    ├── Administrador de Condominios
    │   ├── Administrador de E32
    │   └── Auxiliar de Administración de Condominios
    └── Coordinador de Mantenimiento
        └── Auxiliar de Mantenimiento
```

---

## El Triángulo Operativo — Cerebro de la Empresa

La operación médica gira en torno a tres áreas interdependientes que funcionan como un sistema:

```
         COMPRAS
        /       \
       /         \
    CEDIS ──── OPERACIONES
```

| Área | Función principal | Falla cuando... |
|------|-------------------|-----------------|
| **Compras** | Gestiona órdenes de importación y abastecimiento de producto | No coloca órdenes a tiempo → atrasos en cascada para todo el triángulo |
| **CEDIS** | Inventario central. Recibe producto de importación y surte a Operaciones | Falta de stock o mala gestión → Operaciones no puede armar BOMs |
| **Operaciones** | Gestiona los BOMs, coordina la logística de cirugías, esterilización y conciliación | Depende de los dos anteriores para funcionar |

**Principal punto de fricción identificado:** cuando Compras no ejecuta correctamente (órdenes tardías, errores de pedido), el retraso se propaga a CEDIS y luego a Operaciones, afectando directamente la capacidad de aceptar programaciones.

---

## Mapa de Áreas y Sus Roles

### 1. Ventas (Líder Comercial)
- Gestiona la relación con médicos y hospitales
- Es la puerta de entrada de nuevos médicos/clientes
- **Nota:** Los técnicos de Operaciones también pueden traer médicos por su red propia — canal de adquisición informal pero relevante
- Tiene una unidad de tienda (venta directa de productos)
- Pendiente: entender el proceso completo de captación y qué pasa después de que un médico nuevo entra

### 2. Operaciones — Cirugías (Líder Operativo de Cirugías)
- Gestiona a los Instrumentistas Sr. y Jr. y Auxiliares Técnicos
- Los instrumentistas son los que asisten físicamente en quirófano
- Son el punto de contacto técnico con el médico durante la cirugía
- Ver archivo detallado: `areas/operaciones.md`

### 3. Operaciones — Almacén / CEDIS (Líder Operativo)
- **Coordinador de Almacén:** gestiona el inventario central (CEDIS), entradas de producto, organización de BOMs
- **Chofer / Diligenciario:** traslados a esterilización, hospitales y entre bodegas
- **Coordinador de Compras:** gestiona órdenes de importación y abastecimiento

### 4. Facturación y Cobranza (Líder de Administración y Finanzas)
- Recibe la remisión de Operaciones y genera la factura
- Hace seguimiento de pagos al médico
- Usa **SAP** como sistema principal
- Maneja: anticipos, pagos directos, notas de crédito
- Pendiente: entender el flujo completo de cobro y los tiempos promedio de pago

### 5. Contabilidad y Tesorería (Líder de Administración y Finanzas)
- Contabilidad: registro de operaciones financieras
- Tesorería: gestión de cuentas por pagar (proveedores, importaciones)
- Pendiente: entender cómo se costea cada cirugía y si hay reporting de rentabilidad

### 6. TI (Líder TI)
- Coordinador de TI y equipo de Proyectos TI
- Responsables del portal HTML de gestión de Operaciones (actualmente deficiente)
- SAP está en Facturación — pendiente confirmar si TI lo administra
- **Oportunidad clave:** son el área natural para implementar mejoras tecnológicas (inventario digital, trazabilidad, portal mejorado)

### 7. Capital Humano (Líder de Capital Humano)
- Gestión de personal, reclutamiento, nómina
- Pendiente: entender estructura de compensación de técnicos e instrumentistas (¿por cirugía, por hora, fijo?)

### 8. Post Venta
- No levantado formalmente aún
- Se asume que gestiona atención al cliente (médico/paciente) sobre productos post-cirugía
- Pendiente: confirmar quién lo opera, qué activa el proceso y qué herramientas usa

### 9. Inmobiliaria (Líder de Inmobiliaria)
- Unidad de negocio separada: administración de condominios y mantenimiento
- Opera bajo el mismo Director General
- No es objeto de este análisis en esta fase

---

## Flujo de Valor Completo — Coordinación Entre Áreas

```
VENTAS                    COMPRAS / CEDIS              OPERACIONES               FACTURACIÓN
   │                            │                            │                         │
   │ Médico nuevo               │                            │                         │
   │──────────────────────────►│                            │                         │
   │                            │ Orden de importación       │                         │
   │                            │ (producto entra a CEDIS)   │                         │
   │                            │                            │                         │
   │                      Producto disponible en CEDIS        │                         │
   │                            │──────────────────────────►│                         │
   │                            │                     BOM armado                       │
   │                            │                            │                         │
   │ Médico programa cirugía     │                            │                         │
   │────────────────────────────────────────────────────────►│                         │
   │                            │                     Esterilización                    │
   │                            │                     Preparación D-1                  │
   │                            │                     Cirugía                          │
   │                            │                     Conciliación                     │
   │                            │                     Remisión ────────────────────────►
   │                            │                            │                Factura   │
   │                            │                            │                al médico │
   │                            │ Reabastecimiento de        │                         │
   │                            │◄──────────────────────────│                         │
   │                            │ consumibles usados         │                         │
```

---

## Sistemas Tecnológicos Actuales

| Sistema | Área que lo usa | Qué hace | Estado |
|---------|-----------------|----------|--------|
| **SAP** | Facturación | Gestión de facturación y cobranza | En uso activo |
| **Portal HTML** | Operaciones | Portal de gestión de operaciones | En uso pero muy deficiente |
| **WhatsApp (grupos)** | Operaciones / Técnicos | Recepción de programaciones (PDFs) | Informal, sin trazabilidad |
| **Word / PDF** | Técnicos | Formato de solicitud de programación | Manual |
| **Listas físicas manuscritas** | Operaciones | Control de esterilización, contenido de BOMs | Sin respaldo digital |

**Brechas tecnológicas críticas:**
- No hay sistema unificado entre áreas — SAP solo cubre Facturación
- El portal de Operaciones existe pero no cumple las necesidades del área
- No hay inventario digital en tiempo real
- No hay trazabilidad de BOMs ni instrumentales
- La comunicación entre áreas es informal (WhatsApp, llamadas)

---

## Catálogo de Procedimientos Quirúrgicos

Los BOMs están estructurados alrededor de estos procedimientos. Cada uno requiere un set específico de charolas e instrumentales.

### Medicina Deportiva (Endoscopía / Artroscopía)

**Pie y tobillo**
- Diagnóstica
- Limpieza articular
- Tratamiento de pinzamientos óseos
- Lesiones de ligamentos pequeños
- Limpieza fibrosis

**Rodilla**
- Diagnóstica
- Limpieza articular
- Meniscectomía
- Reconstrucción de LCA
- Reconstrucción de LCP

**Cadera**
- Diagnóstica
- Limpieza articular
- Tratamiento de choque femoroacetabular
- Reparación de labrum acetabular

**Hombro**
- Diagnóstica
- Limpieza articular
- Reparación manguito rotador
- Tratamiento de inestabilidad
- Descompresión subacromial

### Reconstrucción (Implantes / Prótesis)

**Rodilla**
- Prótesis total de rodilla (ATR)
- Prótesis unicompartimental
- Artroplastia de revisión

**Cadera**
- Reemplazo total de cadera
- Hemiartroplastia
- Artroplastia de revisión

**Hombro**
- Prótesis anatómica
- Prótesis inversa

### Trauma

**General**
- Osteosíntesis

**Total: 3 segmentos · 9 regiones anatómicas · 40 procedimientos**

---

## Sobre los BOMs y Charolas

### BOM (Bill of Materials) — Contenedor de Programación
Cajas prearmadas con todo el material necesario para un procedimiento específico. Se preparan con **material de sobra** (distintas medidas, necesidades imprevistas). Después de la cirugía regresan y se concilian.

### Charolas
Bandejas metálicas que contienen instrumentales (taladros, pinzas, fresas, guías, etc.) organizados en kits específicos por tipo de cirugía. Pueden ser kits completos o instrumentos individuales.

- Actualmente se están desarrollando las **fichas técnicas** de cada charola
- Las fichas técnicas son el primer paso hacia la digitalización del inventario de instrumentales
- Cada charola tiene asociada una **lista física** de lo que debe contener

### Relación BOM → Charolas → Procedimiento
```
PROCEDIMIENTO (ej. Reconstrucción de LCA)
    └── BOM (contenedor de la programación)
          ├── Charola(s) con instrumentales específicos
          ├── Implantes y consumibles del procedimiento
          └── Material de soporte (con excedente por medidas)
```

---

## Preguntas Pendientes por Área

### Ventas
- ¿Cuál es el proceso exacto de onboarding de un médico nuevo?
- ¿Qué información se captura de cada médico? ¿Hay un CRM?
- ¿Cómo se coordinan Ventas y Operaciones cuando entra un médico nuevo?
- ¿Cuál es el rol de la tienda física? ¿Qué vende y a quién?
- ¿Hay metas de ventas formales? ¿Cómo se mide el desempeño comercial?

### Compras / CEDIS
- ¿Cómo se define cuándo y cuánto comprar? ¿Hay un punto de reorden?
- ¿Cuánto tiempo tarda un ciclo de importación de principio a fin?
- ¿Cuáles son los errores más frecuentes que generan los atrasos del triángulo?
- ¿Cómo entra el producto físicamente al CEDIS? ¿Hay proceso de recepción y verificación?
- ¿El CEDIS tiene sistema de inventario? ¿SAP, Excel, físico?

### Facturación y Cobranza
- ¿Cuál es el tiempo promedio desde que se genera la remisión hasta que se emite la factura?
- ¿Cuáles son los motivos más frecuentes de retraso en el pago del médico?
- ¿Cómo se registra en SAP la información que viene de la remisión de Operaciones?
- ¿Hay integración entre el portal de Operaciones y SAP, o es captura manual?
- ¿Cómo se manejan las notas de crédito? ¿Con qué frecuencia se generan?
- ¿Existe reporte de rentabilidad por cirugía o por médico?

### TI
- ¿Qué hace exactamente el portal HTML de Operaciones? ¿Qué funciona y qué no?
- ¿Quién lo desarrolló y cuándo? ¿Hay documentación técnica?
- ¿SAP está integrado con algún otro sistema o es un silo?
- ¿Hay roadmap de proyectos TI activos o planeados?
- ¿Cuál es la infraestructura actual (servidores, nube, local)?

### Operaciones (pendientes del levantamiento formal)
- Ver lista completa en `areas/operaciones.md` — 30 preguntas catalogadas

### Post Venta
- ¿Quién lo opera y cuántas personas hay?
- ¿Qué activa el proceso de post venta? ¿Una queja, un seguimiento rutinario?
- ¿Se registra algo de la interacción post-venta?
- ¿Hay métricas de satisfacción del médico o paciente?

### Capital Humano
- ¿Cómo es la estructura de compensación de técnicos e instrumentistas?
- ¿Hay rotación alta en algún rol específico?

### Dirección / Coordinación General
- ¿Hay reuniones formales entre líderes de área? ¿Con qué frecuencia?
- ¿Cómo se escalan los problemas inter-área?
- ¿Hay KPIs formales que la dirección monitoree?
- ¿Cuál es la visión del Director General para los próximos 2-3 años?

---

## Oportunidades de Mejora — Visión Transversal

| Prioridad | Área(s) afectadas | Oportunidad |
|-----------|-------------------|-------------|
| 🔴 Alta | Operaciones + CEDIS | Inventario digital en tiempo real (BOMs y charolas) |
| 🔴 Alta | Operaciones + Facturación | Integración remisión → SAP (eliminar captura manual) |
| 🔴 Alta | Todo el triángulo | Portal de Operaciones rediseñado o reemplazado |
| 🟡 Media | Compras + CEDIS | Sistema de punto de reorden y alertas de abastecimiento |
| 🟡 Media | Operaciones | Trazabilidad de BOMs con escaneo (RFID o QR médico) |
| 🟡 Media | Ventas + Operaciones | CRM para gestión de médicos y pipeline de cirugías |
| 🟢 Estratégica | Todas | BI/DA: dashboards de rentabilidad por cirugía, médico, procedimiento |
| 🟢 Estratégica | Operaciones | Digitalización de fichas técnicas de charolas |

---

## Estado del Levantamiento por Área

| Área | Estado | Archivo de contexto |
|------|--------|---------------------|
| Operaciones — Cirugías | 🟡 En progreso (v1.3) | `areas/operaciones.md` |
| CEDIS / Almacén | 🔴 Pendiente | — |
| Compras | 🔴 Pendiente | — |
| Facturación y Cobranza | 🔴 Pendiente | — |
| Ventas / Comercial | 🔴 Pendiente | — |
| TI | 🔴 Pendiente | — |
| Post Venta | 🔴 Pendiente | — |
| Capital Humano | 🔴 Pendiente | — |
| Contabilidad / Tesorería | 🔴 Pendiente | — |

---

*Siguiente área a levantar: CEDIS / Almacén (parte del triángulo operativo)*
*Área con mayor impacto potencial de mejora inmediata: Compras (punto de fricción del triángulo)*
