# Contexto: Procesos Generales de MedSol

> Este archivo describe el flujo operativo macro de MedSol — cómo funciona el negocio de principio a fin. Es la referencia base antes de entrar al detalle de cada área.
> Última actualización: Abril 2026 — v1.0 (en construcción)

---

## El Modelo de Negocio en Una Línea

MedSol importa y distribuye equipamiento e implantes médicos especializados. Su operación central es la **venta de consumibles quirúrgicos bajo programación**: el material llega al quirófano, se usa lo necesario, y MedSol cobra por lo consumido.

---

## Actores Clave del Proceso

| Actor | Rol en el proceso |
|-------|-------------------|
| **Médico** | Solicita la programación y es quien paga a MedSol |
| **Paciente** | Cliente final — se arregla económicamente con el médico |
| **Operaciones** | Coordina, prepara y gestiona todo el flujo pre y post cirugía |
| **Instrumentista / Técnico** | Presente en quirófano, asiste y registra lo utilizado |
| **Bodega Operaciones** | Inventario de primera mano, recepción de retornos |
| **Bodega CEDIS** | Inventario central de respaldo |
| **Facturación** | Emisión de facturas y seguimiento de pagos |
| **Post venta** | Seguimiento posterior a la cirugía *(detalle por confirmar)* |

---

## Flujo General del Proceso (Macro)

```
MÉDICO solicita
      ↓
OPERACIONES recibe, prepara pedido (D-1)
      ↓
INSTRUMENTISTA lleva material al hospital
      ↓
CIRUGÍA — se usa lo necesario
      ↓
CONCILIACIÓN — triple verificación de lo usado
      ↓
RETORNO de material no utilizado a Bodega
      ↓
REMISIÓN — documento con lo consumido
      ↓
FACTURACIÓN — cobro al médico
      ↓
POST VENTA *(por definir)*
```

---

## Características Clave del Modelo

- **Programación bajo demanda:** El proceso arranca con la solicitud del médico. No hay producción anticipada — todo se mueve cuando hay una cirugía confirmada.

- **Cobro por consumo:** MedSol no factura lo que envía sino lo que se usa. El diferencial entre lo enviado y lo utilizado regresa a inventario.

- **Presencia física en quirófano:** MedSol tiene instrumentistas presentes en cada cirugía. Esto es un diferenciador competitivo y al mismo tiempo el punto de control más crítico del proceso.

- **El médico como intermediario comercial:** Los pacientes son los usuarios finales pero los médicos son los clientes comerciales. El médico paga a MedSol y gestiona su relación económica con el paciente de forma independiente.

- **Dos niveles de inventario:** Bodega de Operaciones (ágil, primera mano) y CEDIS (respaldo). La gestión eficiente entre ambas es crítica para no perder programaciones.

---

## Áreas Funcionales de la Empresa

| Área | Función principal | Archivo de contexto |
|------|-------------------|---------------------|
| Operaciones | Coordinación y logística quirúrgica | `areas/operaciones.md` |
| Bodega / CEDIS | Gestión de inventario | *(pendiente)* |
| Facturación | Facturación y cobranza | *(pendiente)* |
| Ventas / Comercial | Relación con médicos y hospitales | *(pendiente)* |
| Post venta | Seguimiento post cirugía | *(pendiente)* |
| Importaciones | Abastecimiento de marcas internacionales | *(pendiente)* |

---

## Puntos Críticos del Negocio

*(Identificados en la Fase 0 — se irán completando)*

- [ ] ¿Cuál es el mayor cuello de botella en el flujo actual?
- [ ] ¿Qué porcentaje de programaciones llegan con menos de 24h de anticipación?
- [ ] ¿Cómo se gestiona actualmente el inventario? ¿Hay sistema o es manual?
- [ ] ¿Cuál es la tasa de error en la conciliación?
- [ ] ¿Cuáles son los principales motivos de retraso en pagos?

---

*Próximo paso: levantar el detalle de cada área comenzando por Operaciones.*
