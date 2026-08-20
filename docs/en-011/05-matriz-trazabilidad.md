# Matriz de trazabilidad — EN-011

**Fecha:** 2026-08-19  
**Cadena:** mediación → requisito → autoridad → documentación → diseño (Fase 4) → implementación (Fase 5)

Leyenda de autoridad: `PROFESOR` | `PO-xx` | `PENDIENTE P1/P2` | `TECNICO`

---

## Requisitos y dueños

| Mediación | Requisito | Autoridad | Documento | Diseño | Implementación |
| --- | --- | --- | --- | --- | --- |
| 7.1 / 7.3.2 | Seis datos de alta + regla de contraseña + lista negra de apodo | `PROFESOR` | 01-verificación; este archivo | Vacío (Fase 4) | Vacío |
| 7.1 L1798-1799 | Preguntas de recovery existen y están preconfiguradas | `PROFESOR` + `PO-10` (catálogo) | 04-registro | Vacío | Vacío |
| 7.3.6 L2081 | Mecanismo de consentimiento explícito | `PROFESOR` + `PO-02/03/04` | 04; 06-política | Vacío | Vacío |
| — | Versionado de la política | `PO-01` | 06-política v0.1 | N/A | N/A |
| 7.3.6 L2082 | Portal para consultar datos almacenados | `PROFESOR` | 01; este archivo | Vacío | Vacío |
| 7.3.6 L2085-2089 | Olvido: solicitud, verificación, 30 días, confirmación | `PROFESOR` + `PO-13/14` | 04-registro | Vacío (parcial) | Vacío |
| 7.3.6 + 7.3.5 + 7.3.2 | Qué permanece tras eliminar / baneo | `PENDIENTE P1` | 03-preguntas | Bloqueado | Bloqueado |
| 7.3.6 L2093-2095 | Portabilidad JSON/XML/PDF + 4 rubros (piso) | `PROFESOR` + `PO-15` | 04; 06 | Vacío (parcial) | Vacío |
| 7.3.6 L2093 | Techo de “todos sus datos” | `PENDIENTE P2` | 03-preguntas | Bloqueado | Bloqueado |
| 7.3.7 L2100 | SMS opcional / teléfono | `PO-05` / `PO-06` | 04-registro | No diseñar SMS | No |
| 7.4.12 | Publicidad por correo | `PROFESOR` (finalidad) + `PO-04` | 06-política | Sin opt-in extra | — |
| 7.3.6 / §8 | Cifrado; AD vs BD | `TECNICO` + cliente | 04 PO-17 | Fase 4 | Fase 5 |
| 7.1 / 7.3.6 | “Ley de protección de datos” (sin nombre) | `PROFESOR` + `PO-16` | 06-política | N/A | N/A |
| — | Tope apodo 32 / avatar 500 MB | `PO-11` | 04-registro | Fase 4 | Fase 5 |
| — | Login email o apodo; 2FA admin por correo | `PO-12` | 04-registro | Fase 4 | Fase 5 |
| — | JWT / tokens / endpoints / jobs | `TECNICO` | — | Fase 4 | Fase 5 |
| — | RNF-11 como texto canónico | No es profesor | 01 (PARCIAL/NO) | Descartar como SRS | — |

---

## Inventario de datos (solo mediación + etiquetas PO)

| Dato | Origen | Etiqueta | Notas |
| --- | --- | --- | --- |
| Nombres | 7.1 / 7.3.2 | `PROFESOR` | Alta |
| Apellidos | 7.1 / 7.3.2 | `PROFESOR` | Alta |
| Email | 7.1 / 7.3.2 / 7.3.7 / 7.4.12 | `PROFESOR` + `PO-06` | Contacto = email |
| Contraseña | 7.1 | `PROFESOR` | Regla de composición |
| Apodo | 7.1 / 7.3.2 | `PROFESOR` + `PO-11` | Lista negra profesor; tope 32 = PO |
| Avatar | 7.1 | `PROFESOR` + `PO-11` | Existencia profesor; 500 MB = PO |
| Preguntas de seguridad | 7.1 | `PROFESOR` + `PO-10` | Catálogo PO |
| Preferencias / suscripciones / pagos | 7.1 categorías | `PROFESOR` (categoría) + `PO-07` | Sin campos inventados |
| IP auditoría | 7.3.5 | `PROFESOR` + `PENDIENTE P1` | Supervivencia al olvido abierta |
| Teléfono | No enumerado | `PO-05` | No se recolecta |
| Evidencia de consentimiento | — | `PO-03` | Contenido mínimo; no modelo |
| Ubicación | No enumerado | `PO-08` | No se recolecta |
| Tarjeta (checkout) | 7.5 formulario | `PO-09` | No almacén EN-011 |

---

## Clasificación de conflictos C1–C8

| ID | Dueño | Estado |
| --- | --- | --- |
| C1 | Profesor (P1) | `PENDIENTE` |
| C2 | PO (alinear #37) | Cerrado por alineación; Issue aún no editada |
| C3 | Profesor (P1) | `PENDIENTE` |
| C4 | PO-04 | Firmado |
| C5 | PO-05 | Firmado |
| C6 | Profesor (P2) | `PENDIENTE` |
| C7 | `TECNICO` | Aplazado |
| C8 | PO-16 | Firmado |
