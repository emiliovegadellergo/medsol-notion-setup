# Contexto de Área: Operaciones
**MedSol · Med Solution del Sureste S.A. de C.V.**
Versión 1.3 · Abril 2026 · Elaboró: Emilio Vega — Consultor
*Documento vivo — se actualiza con cada sesión de levantamiento*

---

## Rol del Área

Operaciones es el núcleo logístico de MedSol. Es el área que convierte una solicitud de cirugía en un evento exitosamente abastecido: coordina la programación, gestiona el inventario, administra la esterilización, prepara el pedido, supervisa la conciliación post-cirugía y genera la remisión que activa el cobro. Todo el flujo comercial de la empresa pasa por aquí.

---

## Actores del Área

| Rol | Función principal | Observaciones |
|-----|-------------------|---------------|
| Encargados de Operaciones | Reciben programaciones, arman pedidos, supervisan conciliación, generan remisiones, coordinan esterilización | Son el centro de control del proceso |
| Técnico / Instrumentista | Genera la solicitud de programación, revisa o recibe el material en oficina, asiste en quirófano, registra materiales usados, devuelve lo no utilizado | La misma persona cumple ambos roles |
| Diligenciero | Transporta los instrumentales al hospital para esterilización, los recoge una vez listos, apoya en traslados logísticos. También puede generar la remisión. | Recurso de campo clave — rol más amplio de lo que aparenta |

*Número exacto de personas por rol: pendiente de confirmar.*

---

## Productos que Maneja el Área

### Instrumentales (activo principal)
Herramientas especializadas de ortopedia: taladros, motores, fresas, guías, retractores y todo el instrumental necesario para cirugía ortopédica. Se organizan en **charolas** (sets completos por tipo de procedimiento).

- Son activos costosos y sensibles
- Requieren esterilización entre cada uso
- Regresan siempre sin esterilizar tras una cirugía
- Su disponibilidad determina si una programación puede aceptarse o debe reagendarse
- Cada instrumental cuenta con una **hoja técnica** y puede tener asociada una **baraja física** — documento de referencia que el técnico lleva a cirugía

### BOM — Contenedores de Programación
Los instrumentales se organizan y transportan en **cajas o contenedores BOM** (Bill of Materials), que son los sets físicos que se arman para cada programación. La bodega mantiene una **matriz de BOM disponibles** que representa el estado de almacenamiento de cada contenedor.

- La unidad de gestión del inventario no es el instrumento individual sino el **BOM completo**
- Cada BOM agrupa los instrumentales necesarios para un tipo de procedimiento
- Su trazabilidad es especialmente crítica: un BOM puede estar en bodega, en esterilización, en tránsito o en cirugía
- La falta de digitalización de esta matriz es una de las principales brechas identificadas

### Implantes y consumibles
Tornillos, placas, prótesis y materiales que se consumen durante la cirugía (no regresan). Son los productos que se facturan al médico.

### Suministros de soporte
Vendajes, suministros de curación y materiales de apoyo según el procedimiento.

---

## Flujo del Proceso — Descripción Detallada

### PASO 1 — Solicitud de Programación
- El **técnico** genera la solicitud con los requerimientos de la cirugía
- La envía como **PDF al grupo de WhatsApp** de Operaciones
- Los encargados de Operaciones reciben la solicitud en ese grupo
- El tiempo mínimo de anticipación es **24 horas** antes de la cirugía
- Las programaciones de último minuto son poco frecuentes; cuando ocurren se reagendan o se ajusta la logística
- **Documento generado:** Formato de programación (Word → PDF)

### PASO 2 — Confirmación y Orden de Programación
- Operaciones revisa disponibilidad de inventario y de instrumental
- Confirma la programación y genera la **Orden de Programación**
- Si no hay inventario o instrumental disponible: se reagenda o se activa una fuente alternativa

**Si falta inventario — dos vías alternativas (no simultáneas):**
- **Vía A — Bodega CEDIS:** Se solicita el material al inventario central de respaldo
- **Vía B — Alianzas Estratégicas:** Socios externos que cuentan con instrumental complementario; se recurre a ellos cuando CEDIS tampoco puede cubrir la necesidad

### PASO 3 — Esterilización de Instrumentales
*Este paso ocurre entre la devolución de una cirugía anterior y la preparación de la nueva. Solo se activa cuando hay una programación confirmada.*

**¿Quién hace qué?**
- Un encargado de Operaciones elabora una **lista física manuscrita** con: qué instrumentales van, el hospital destino y la fecha en que se necesitan
- El **diligenciero** lleva los instrumentales al hospital en una caja
- Operaciones **llama al hospital** para confirmar que ya están listos
- El diligenciero los recoge y los trae de regreso

**Tipos de esterilización:** Existen 3 tipos *(cuáles son y cuándo aplica cada uno: pendiente de confirmar)*

**Tiempos:** Variables — pueden estar listos el mismo día. En algunos casos la esterilización se realiza en el mismo hospital donde ocurrirá la cirugía.

**Costo:** Operaciones no tiene claridad sobre el costo de esterilización por cirugía ni su atribución al costo total del servicio.

### PASO 4 — Armado del Pedido (D-1)
- Operaciones prepara físicamente el pedido completo: instrumentales esterilizados + implantes + materiales de soporte
- El pedido queda listo el día anterior a la cirugía
- Se consolida en la **bodega de Operaciones** (primera mano)

*D-1 = día anterior a la cirugía*

### PASO 5 — Revisión o Recepción del Material
- El **técnico / instrumentista** acude a la oficina a revisar el pedido o simplemente lo recibe ahí
- Verifica que todo esté completo antes de trasladarlo al hospital

### PASO 6 — Asistencia en Quirófano
- El técnico / instrumentista se presenta en el hospital con el material
- Está presente durante toda la cirugía
- Asiste al médico y **registra en tiempo real** qué implantes y materiales se utilizaron

### PASO 7 — Conciliación Triple
Al regreso de la cirugía se realiza una verificación cruzada de tres fuentes:

| Fuente | Qué representa |
|--------|----------------|
| Orden de Programación original | Lo que se programó enviar |
| Reporte del técnico / instrumentista | Lo que se asignó y usó en quirófano |
| Conteo físico de retorno en bodega | Lo que regresó físicamente a Operaciones |

La diferencia entre lo que salió y lo que regresó = **lo que se factura**.
El material no utilizado se reintegra al inventario. El instrumental regresa **sin esterilizar** y quedará disponible para la siguiente programación que lo requiera.

### PASO 8 — Generación de Remisión
- Operaciones genera la **remisión** con el detalle exacto de productos consumidos
- En campo, el **diligenciero también tiene capacidad de generar la remisión** — esto sugiere que hay un paso de campo antes de que llegue a Operaciones *(flujo exacto pendiente de confirmar)*
- Este documento es el input directo para Facturación
- A partir de aquí Operaciones cierra su participación en el ciclo

---

## Inventario y Bodega

### Bodega de Operaciones (primera mano)
- Inventario ágil con los materiales y instrumentales esenciales
- Es la fuente principal de abastecimiento para las cirugías
- **No existe un sistema digital de inventario en tiempo real**
- El control es físico y depende del conocimiento del equipo

### Bodega CEDIS
- Inventario central de respaldo
- Se activa cuando la bodega de Operaciones no tiene lo requerido
- No es el área de análisis en esta fase

### Estado actual del inventario
- Sin base de datos digital viva
- Sin sistema de trazabilidad por instrumento
- Dependencia alta del conocimiento tácito del equipo para saber qué hay disponible

---

## Comunicación y Documentos del Área

| Medio / Documento | Uso | Formato | Limitaciones identificadas |
|-------------------|-----|---------|---------------------------|
| Grupo de WhatsApp | Recepción de programaciones | PDF adjunto | No estructurado, sin trazabilidad digital |
| Formato de programación | Solicitud del técnico | Word → PDF | Manual, sin integración a sistema |
| Orden de Programación | Documento maestro del proceso | Físico | No se digitaliza (pendiente confirmar) |
| Lista de esterilización | Control de qué va a esterilizar | Manuscrita en papel | Sin respaldo digital, sin historial |
| Llamada telefónica | Confirmación de esterilización lista | Verbal | Sin registro |
| Barajas físicas / Hojas técnicas | Referencia del instrumento en cirugía | Físico — el técnico las lleva al quirófano | Sin respaldo digital |
| Matriz de BOM | Estado de almacenamiento de contenedores | Física (cuadrícula en papel o pizarrón) | Sin digitalización, sin actualización automática |
| Remisión | Input para facturación | Por confirmar formato — puede generarla Operaciones o el diligenciero en campo | Pendiente confirmar flujo exacto |

---

## Brechas y Carencias Identificadas

### 1. Sin inventario digital en tiempo real
No existe una base de datos viva del stock disponible. Las decisiones de programación dependen de verificación física o del conocimiento del equipo. Riesgo: errores, pérdidas de instrumental y ausencia de datos para planificación.

### 2. Sin trazabilidad del instrumental
No se sabe en tiempo real dónde está cada instrumento: si está en bodega, en esterilización, en tránsito o en cirugía. Los instrumentales son activos costosos y su ubicación depende de la memoria del equipo.

### 3. Sin atribución de costos por cirugía
Operaciones no tiene visibilidad sobre el costo de esterilización por procedimiento ni sobre la rentabilidad real del arrendamiento de cada instrumental. Esto impide conocer el margen real por cirugía.

### 4. Comunicación informal sin trazabilidad
El canal principal de recepción de programaciones es WhatsApp — ágil pero sin estructura, sin búsqueda eficiente, sin historial organizado y sin integración a ningún sistema.

### 5. Documentación 100% manual y en papel
La lista de esterilización, la orden de programación y el proceso de conciliación son físicos y manuscritos. Sin respaldo digital, sin posibilidad de análisis histórico.

### 6. Sin datos duros de volumen y desempeño
No hay métricas formales: número de cirugías por semana, tiempos de ciclo, tasa de error en conciliación, utilización por instrumento, etc. Se estiman aproximadamente 5 cirugías por día, pero es un dato grueso sin soporte.

### 7. Conocimiento concentrado en personas clave
El proceso funciona gracias al conocimiento tácito del equipo. Si una persona clave sale, el conocimiento se va con ella.

### 8. Sin digitalización de la matriz BOM
La matriz que controla qué contenedores están disponibles, en esterilización o en cirugía es física. No hay forma de consultarla remotamente ni de cruzarla con la demanda de programaciones entrantes.

### 9. Posible existencia de sistema básico — sin confirmar
Las notas sugieren que puede existir un sistema web básico que "funciona con formulario de captura de datos, lista de hospitales, y transmite información en página". También hay mención de SAP en el contexto. Ambos puntos requieren confirmación: si existe algo, entender qué hace y qué no hace es prioritario antes de diseñar cualquier solución nueva.

---

## Oportunidad de Mejora Identificada: Sistema de Trazabilidad con Escaneo

Se ha identificado como mejora estructural la implementación de un sistema de **track & trace** mediante RFID o códigos QR de grado médico, que permita escanear cada instrumento o charola en cada punto del flujo:

| Punto de escaneo | Estado que registra |
|------------------|---------------------|
| Salida de bodega → caja de traslado | En tránsito a esterilización |
| Entrada a esterilización | En proceso de esterilización |
| Salida de esterilización | Esterilizado / listo |
| Entrada a quirófano | En cirugía |
| Salida de quirófano | Utilizado / regresando |
| Llegada a bodega | En inventario disponible (sin esterilizar) |

**Beneficios directos:**
- Inventario vivo y automatizado
- Trazabilidad completa de cada instrumento
- Atribución de costos por cirugía (esterilización, desgaste, uso)
- Base de datos para BI y análisis de rentabilidad
- Reducción de pérdidas de instrumental
- Eliminación de listas manuscritas

**Variable crítica a validar:** compatibilidad de los tags con los 3 tipos de esterilización que maneja MedSol (altas temperaturas, vapor, agentes químicos). La elección entre RFID y QR depende de esto.

**Nota sobre la unidad de escaneo:** dado que los instrumentales se gestionan como **BOM completos en contenedores**, el escaneo puede aplicarse tanto al contenedor BOM como a los instrumentos individuales dentro de él. Escanear el BOM es más ágil; escanear por instrumento da más granularidad. Lo ideal sería ambos niveles: el contenedor para el flujo logístico y el instrumento individual para control de desgaste y costos.

---

## Preguntas Pendientes para Profundizar

### Sobre el proceso
1. ¿Cuáles son los 3 tipos de esterilización que se utilizan? ¿Qué determina cuál aplica para cada instrumental?
2. ¿Cuánto tiempo tarda en promedio cada tipo de esterilización?
3. ¿La Orden de Programación se archiva en algún lugar después de cerrada la cirugía? ¿Física o digitalmente?
4. ¿Qué información exactamente contiene la remisión que genera Operaciones?
5. ¿Cómo se decide si se activa CEDIS o una Alianza Estratégica cuando falta material?
6. ¿Las Alianzas Estratégicas son acuerdos formales o informales? ¿Hay contrato?
7. ¿Qué sucede con la lista de esterilización después de que el material regresa? ¿Se archiva?

### Sobre el inventario y los instrumentales
8. ¿Cuántos sets o juegos del mismo tipo de instrumental tienen disponibles? ¿Hay redundancia o hay instrumentos únicos?
9. ¿Existe algún registro (aunque sea parcial) del inventario actual?
10. ¿Qué pasa cuando un instrumental regresa dañado de una cirugía? ¿Hay protocolo?
11. ¿Con qué frecuencia se dan de baja o se reemplazan instrumentales?
12. ¿Hay instrumentales que se estén perdiendo o cuyo paradero se desconozca?

### Sobre costos y rentabilidad
13. ¿Cuánto cuesta la esterilización por carga o por tipo? ¿Quién paga?
14. ¿Cómo se define el precio de arrendamiento de cada instrumental? ¿Hay una tabla de precios?
15. ¿Operaciones recibe retroalimentación sobre los márgenes de cada cirugía desde Facturación?

### Sobre volumen y desempeño
16. ¿Cuántas programaciones se manejan en promedio por semana?
17. ¿Cuáles son los días o temporadas de mayor demanda?
18. ¿Con qué frecuencia se tienen errores en la conciliación?
19. ¿Cuánto tiempo transcurre en promedio desde que termina una cirugía hasta que el instrumental está esterilizado y listo para otra?

### Sobre los BOM y contenedores
20. ¿Cuántos BOM/contenedores distintos tienen? ¿Están catalogados por tipo de procedimiento?
21. ¿La matriz de BOM es un documento físico, un pizarrón, o algo más? ¿Quién la actualiza?
22. ¿Hay BOM que se usen para múltiples tipos de cirugía o cada uno es exclusivo de un procedimiento?

### Sobre tecnología y sistemas
23. ¿Existe algún sistema web, ERP, o plataforma digital que se use actualmente aunque sea de forma parcial?
24. Las notas sugieren un sistema con "formulario de captura, lista de hospitales y transmisión en página" — ¿existe algo así? ¿Quién lo usa?
25. ¿Se ha mencionado o evaluado SAP u otro ERP en la empresa?
26. ¿Hay algún registro digital de las programaciones históricas?
27. ¿Qué tan abierto está el equipo a adoptar nuevas herramientas digitales?

### Sobre flujos adicionales a mapear (identificados en notas)
28. ¿Cómo funciona el flujo de almacenamiento desde que llega producto nuevo hasta que queda disponible en bodega?
29. ¿Qué es la "cartera de cirugías"? ¿Es un concepto que ya usan o una idea de implementación?
30. ¿El diligenciero genera la remisión en campo antes de regresar a oficina, o la genera Operaciones al recibir el retorno?

---

## Notas de Contexto

- El proceso funciona actualmente gracias al conocimiento tácito del equipo, no por el diseño del sistema. Esto es una fortaleza operativa de corto plazo y una vulnerabilidad estratégica de largo plazo.
- La implementación de trazabilidad digital (escaneo) y una base de datos de inventario en tiempo real son las dos intervenciones con mayor impacto potencial en el área.
- La unidad de gestión clave es el **BOM (contenedor de set)**, no el instrumento individual. Cualquier sistema de inventario debe modelarse en torno a esta realidad.
- La incorporación de BI/DA al área permitiría pasar de decisiones por intuición a decisiones por datos, especialmente en gestión de inventario, rentabilidad por cirugía y planificación de esterilización.
- Antes de diseñar cualquier solución tecnológica, es prioritario confirmar si ya existe algún sistema en uso (web, ERP, SAP) para evitar duplicar esfuerzos o proponer algo incompatible con lo existente.

### Flujos prioritarios a mapear en próximas sesiones
1. **Flujo de almacenamiento** — desde la llegada de producto nuevo hasta su disponibilidad en bodega
2. **Flujo de programación-cirugía (demanda)** — el flujo principal que ya se está documentando
3. **Flujo de utilizados (demanda)** — qué pasa con los materiales consumidos desde la conciliación hasta el reabastecimiento

---

*Próxima actualización: tras sesión formal de levantamiento con el equipo de Operaciones.*
*Siguientes áreas a levantar: Facturación, Bodega CEDIS, Ventas/Comercial.*
