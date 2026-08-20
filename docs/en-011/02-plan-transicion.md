# Plan de transición EN-011 — ejecutar Fase 3

**Estado:** Aprobado por el PO — 2026-08-19  
**Rol:** Plan de transición. **No reemplaza** la Fase 2 ([01-verificacion-documental.md](01-verificacion-documental.md)).

## Secuencia

**Fase 1 → Fase 2 terminada (no se reabre) → este plan → Fase 3 → Fase 4 → Fase 5**

## Objetivo de Fase 3

Clasificar y cerrar cada pendiente según la autoridad que corresponda: **PO**, **profesor** o **diseño técnico futuro**.

No es “resolver todas las contradicciones mediante el profesor”.

Ejemplos:

- ¿La política tendrá control de versiones? → PO.
- ¿La auditoría con IP debe sobrevivir al derecho de eliminación? → Profesor (P1).
- ¿Qué algoritmo de cifrado utilizaremos? → Técnico / Fase 4.

## Jerarquía

1. Mediación docente 2026-20.
2. Aclaraciones formales del profesor.
3. Decisiones del Product Owner.
4. Decisiones técnicas después del requisito de producto.

Etiquetas: `PROFESOR` | `PO` | `PENDIENTE` | `TECNICO`.

## Resumen operativo

| Bloque | Acción |
| --- | --- |
| Confirmado por profesor | Usar como obligación de producto; no inventar el *cómo*. |
| PO-01…PO-18 | Firmadas en [04-registro-decisiones-po.md](04-registro-decisiones-po.md). |
| P1 / P2 | Únicas preguntas al profesor — [03-preguntas-profesor.md](03-preguntas-profesor.md). |
| C4, C5, C7, C8 | No escalar (PO o TECNICO). |
| Diseño / código | Prohibido hasta Fase 4 / 5 sobre lo cerrado. |

## Criterios de transición

**Entrada a Fase 3 (cumplida):**

- Verificación Fase 2 aceptada y congelada.
- Este plan aceptado por el PO.
- Jerarquía de autoridad aceptada.
- Apertura explícita: clasificación/cierre de pendientes, no diseño.

**Salida de Fase 3 (parcial hasta respuesta P1/P2):**

- Cada pendiente tiene dueño y estado.
- Decisiones PO firmadas.
- P1/P2 enviadas o listas para enviar.
- Documentación en `docs/en-011/` con etiquetas.
- Issues **no** editadas aún como requisito.

## Prohibido todavía

Código, esquemas, APIs, jobs, cerrar P1/P2 por analogía, reescribir Fase 2, editar Issues como si fueran mediación.

## Referencia completa

El detalle de secciones 1–15 del plan de transición vive en este repositorio como guía operativa; las decisiones firmadas y las preguntas canónicas están en los archivos 03–06 de este paquete.
