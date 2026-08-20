# Preguntas al profesor — EN-011

**Fecha de preparación:** 2026-08-19  
**Estado:** LISTAS PARA ENVIAR (`PENDIENTE` de respuesta)  
**Remitente sugerido:** Product Owner  
**Destinatario:** MSc. Lenin Javier Serrano Gil (mediación docente 2026-20)  
**Asunto sugerido:** Aclaración académica EN-011 — conservación post-eliminación y alcance de portabilidad

Solo se envían **dos** preguntas. El resto de pendientes lo cierra el PO o queda como diseño técnico futuro.

---

## P1 — Qué permanece tras eliminar la cuenta

**Origen en mediación:** 7.3.6 L2085–2090; 7.3.5 L2067–2071; 7.3.2 L1968–1972  
**Conflictos Fase 2:** C1 + C3  
**Por qué no lo resuelve el PO:** elegir qué se borra, se anonimiza o se conserva redefine “eliminación completa” frente a “auditoría inmutable” / “registro permanente de baneo”.

### Texto para enviar

> En 7.3.6 el usuario puede solicitar la eliminación completa de su cuenta, conservando solo registros financieros y de auditoría exigidos por ley. En 7.3.5 la auditoría es inmutable por 5 años. En 7.3.2 el baneo deja un registro permanente.
>
> Si un titular pide borrar su cuenta:
> 1. ¿Deben permanecer los registros de auditoría administrativa de 7.3.5? ¿Por 5 años?
> 2. ¿Deben permanecer los registros financieros? ¿Con qué plazo?
> 3. Si la cuenta estaba baneada, ¿permanece el registro de baneo? ¿El baneo impide el olvido, o el olvido conserva solo ese rastro (y el inventario congelado se anonimiza o se elimina)?

**Consecuencia para el producto:** habilita o bloquea el diseño de eliminación (HU-43) y la cláusula de conservación de la política.

---

## P2 — Alcance de “todos sus datos”

**Origen en mediación:** 7.3.6 L2093 frente a L2094–2095  
**Conflicto Fase 2:** C6  
**Por qué no lo resuelve el PO:** el techo de portabilidad es requisito académico, no UX.

### Texto para enviar

> En 7.3.6 se pide descargar “todos sus datos” en JSON/XML y, a renglón seguido, exportar inventario, estadísticas, comentarios e historial, más un PDF completo.
>
> ¿La exportación JSON/XML debe incluir solo esos cuatro rubros más los datos de registro (nombres, apellidos, email, apodo, avatar), o debe incluir cualquier otro dato personal que el sistema almacene (sanciones, IP de auditoría, chat, etc.)?

**Consecuencia para el producto:** habilita o bloquea el techo de HU-45. El **piso** (datos de alta + cuatro rubros) ya está documentado como decisión PO-15.

---

## Qué NO se pregunta (y por qué)

| Tema | Tratamiento |
| --- | --- |
| C2 (#37 solo auditoría) | La mediación ya dice financieros **y** auditoría. Se alinea la Issue; no se pregunta. |
| C4 Publicidad vs consentimiento | PO-04: mismo consentimiento; sin opt-in extra. |
| C5 SMS / teléfono | PO-05: no pedir teléfono; no ofrecer SMS. |
| C7 AD vs BD / cifrado | PO-17 / `TECNICO` Fase 4. |
| C8 Nombre de la ley | PO-16: citar “ley de protección de datos” como la mediación. |
| Versionado de política, catálogo de preguntas, 32/500 MB, JWT, checkbox, endpoints | Decisiones PO o técnicas; no autoridad académica. |

---

## Registro de envío

| Campo | Valor |
| --- | --- |
| Fecha de envío | _Pendiente de completar por el PO al enviar_ |
| Canal | _Correo / reunión / aula — completar_ |
| Respuesta recibida | No |
| Incorporación | Al llegar, etiquetar como `ACLARACION-PROFESOR` (no como `PO`) y actualizar política v1.0 + matriz |
