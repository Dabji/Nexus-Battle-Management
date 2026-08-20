# EN-011 — Protección de datos personales, privacidad y consentimiento

**Estado del paquete:** Fase 3 en ejecución (apertura formal 2026-08-19)  
**Issue de contexto (no es autoridad académica):** [#197](https://github.com/Nexus-Battle-VI/Nexus-Battle-Management/issues/197)

## Declaración de apertura — Fase 3

Por el Product Owner:

1. La **Fase 2** (verificación documental) queda **cerrada y congelada**. No se reabre salvo nueva documentación oficial del profesor.
2. Este paquete ejecuta el **plan de transición** hacia Fase 3.
3. Objetivo de Fase 3: **clasificar y cerrar cada pendiente según la autoridad que corresponda** (`PO`, profesor o diseño técnico futuro). No es “resolver todas las contradicciones con el profesor”.
4. **Prohibido en esta fase:** código, esquemas, APIs, jobs, diseño de cifrado/AD, editar Issues como requisito académico, afirmar “autorizado para implementar”.

## Jerarquía de autoridad

1. Documentación académica oficial del profesor (mediación docente 2026-20).
2. Aclaraciones formales del profesor.
3. Decisiones del Product Owner para producto no definido por la mediación.
4. Decisiones técnicas del equipo **después** de cerrar el requisito de producto.

## Etiquetas obligatorias

| Etiqueta | Significado |
| --- | --- |
| `PROFESOR` | Texto explícito de la mediación (sección/líneas). |
| `PO` / `PO-xx` | Decisión firmada del Product Owner. |
| `PENDIENTE` / `PENDIENTE P1/P2` | Esperando aclaración del profesor. |
| `TECNICO` | Diseño/implementación futura; no se decide ahora. |
| `ACLARACION-PROFESOR` | Respuesta formal del profesor (aún no incorporada). |

## Índice del paquete

| Archivo | Contenido | Estado |
| --- | --- | --- |
| [01-verificacion-documental.md](01-verificacion-documental.md) | Volcado de Fase 2 (no reauditoría) | Congelado |
| [02-plan-transicion.md](02-plan-transicion.md) | Plan de transición aprobado | Vigente |
| [03-preguntas-profesor.md](03-preguntas-profesor.md) | P1 y P2 listas para enviar | Pendiente de envío/respuesta |
| [04-registro-decisiones-po.md](04-registro-decisiones-po.md) | PO-01…PO-18 firmadas | Firmado 2026-08-19 |
| [05-matriz-trazabilidad.md](05-matriz-trazabilidad.md) | Profesor → requisito → autoridad → doc → diseño → impl | Activa |
| [06-politica-privacidad-v0.1.md](06-politica-privacidad-v0.1.md) | Política de producto (PO-01) | v0.1; P1/P2 pendientes |
| [07-notas-issues-internas.md](07-notas-issues-internas.md) | Notas para alinear Issues después; **no aplicar aún** | Interno |

## Qué está bloqueado

- Diseño e implementación del borrado / derecho al olvido (espera P1).
- Techo de portabilidad “todos sus datos” (espera P2).
- Tasks de implementación de HU-43 / HU-45.
- Cualquier solución técnica de consentimiento (tablas, endpoints, jobs).

## Qué no es este paquete

No es SRS del profesor. No es ADD. No autoriza código. Las Issues de GitHub **organizan trabajo**; no crean requisito académico.
