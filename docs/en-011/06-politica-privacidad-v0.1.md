# Política de Privacidad y Tratamiento de Datos — Nexus Battles VI

**Versión:** 0.1  
**Fecha:** 2026-08-19  
**Autoridad:** Product Owner (`PO-01`) — **no** es un entregable ordenado textualmente por la mediación  
**Estado:** Borrador de producto. Cláusulas marcadas `PENDIENTE P1/P2` no están cerradas.

Esta política se publica para soportar el mecanismo de consentimiento explícito exigido en la mediación (7.3.6). El control de versiones es decisión del PO.

---

## 1. Responsable del tratamiento

UPB-COMPANY / proyecto académico Nexus Battles VI (contexto de Proyecto Integrador II).  
Contacto de privacidad del producto: el correo registrado de la cuenta del titular (`PO-06`).

---

## 2. Marco normativo

`PROFESOR` + `PO-16`: el sistema se alinea con la **ley de protección de datos**, en los mismos términos genéricos de la mediación docente.  
Esta versión **no** nombra una ley concreta (p. ej. no se invoca unilateralmente Ley 1581 ni GDPR).

---

## 3. Datos que tratamos

### 3.1 Datos de registro (`PROFESOR`)

Nombres, apellidos, email, contraseña, apodo y avatar.

### 3.2 Preguntas de seguridad (`PROFESOR` existencia + `PO-10` catálogo)

Tres preguntas elegidas de un catálogo institucional de ocho, configuradas en el alta para recuperación de cuenta.

### 3.3 Categorías de Mi Cuenta (`PROFESOR` categorías + `PO-07`)

Información personal y credenciales, preferencias del sistema, estadísticas y logros, suscripciones y métodos de pago — **sin inventar campos** en esta política más allá de lo que definan los módulos correspondientes.

### 3.4 Datos que no pedimos (`PO-05`, `PO-08`)

- Teléfono (no se ofrece SMS).
- Ubicación geográfica como dato de cuenta.

### 3.5 Checkout simulado (`PO-09`)

Los datos de tarjeta del formulario de pago simulado **no** se tratan como almacén de datos personales de esta política.

### 3.6 Auditoría administrativa (`PROFESOR` 7.3.5)

Fecha/hora, administrador, acción, afectado, valores, motivo e IP. Conservación mínima de 5 años e inmutabilidad según mediación.  
**Relación con el derecho al olvido:** `PENDIENTE P1`.

---

## 4. Finalidades

| Finalidad | Base en mediación / PO |
| --- | --- |
| Crear y operar la cuenta de jugador | `PROFESOR` 7.1 / 7.3.2 |
| Recuperar acceso (preguntas + código al correo) | `PROFESOR` 7.1 |
| Administrar perfil y categorías de Mi Cuenta | `PROFESOR` 7.1 |
| Comunicaciones por email: alta, recuperación, misiones, subasta y **mensajes publicitarios** | `PROFESOR` 7.4.12 + `PO-04` (mismo consentimiento) |
| Sanciones y notificaciones por email | `PROFESOR` 7.3.2 / 7.3.7 |
| Consulta de datos vía portal de privacidad | `PROFESOR` 7.3.6 |
| Derecho al olvido (eliminación) | `PROFESOR` 7.3.6; excepción = `PENDIENTE P1` |
| Portabilidad (JSON/XML/PDF) | `PROFESOR` 7.3.6; piso `PO-15`; techo `PENDIENTE P2` |
| Auditoría de acciones administrativas | `PROFESOR` 7.3.5 |
| Análisis estadístico con anonimización | `PROFESOR` 7.3.6 |

No se añaden finalidades que no estén escritas en la mediación o firmadas como `PO`.

---

## 5. Consentimiento (`PO-02`, `PO-03`, `PO-04`)

1. En el registro, el visitante debe aceptar expresamente esta Política (versión visible).
2. Sin aceptación no se crea la cuenta.
3. Ese consentimiento cubre el tratamiento descrito aquí, incluida la finalidad de mensajes publicitarios de 7.4.12. **No** hay un segundo opt-in de marketing.
4. Evidencia mínima (contenido): identificación del titular, hecho de la aceptación, versión de esta política, fecha y hora. La forma técnica de guardarlo es `TECNICO`.

---

## 6. Portal de privacidad (`PROFESOR`)

Los usuarios pueden consultar sus datos almacenados mediante el portal de privacidad previsto en 7.3.6. El inventario exacto de campos del portal se diseñará en Fase 4 sobre lo cerrado.

---

## 7. Derecho al olvido (`PROFESOR` + `PO-13` + `PO-14` + `PENDIENTE P1`)

- El titular puede solicitar la eliminación completa de su cuenta y datos asociados (`PROFESOR`).
- Verificación de identidad: el solicitante debe ser el **titular autenticado** de la cuenta (`PO-13`). No se exige KYC documental.
- Plazo máximo: **30 días** desde el acuse de una solicitud válida (`PROFESOR` + `PO-14`).
- Se notificará la confirmación al completar la eliminación (`PROFESOR`).
- Conservación “únicamente de datos requeridos por ley (registros financieros, auditoría)” (`PROFESOR` 7.3.6).

### 7.1 Cláusula abierta — conservación y baneo (`PENDIENTE P1`)

Hasta aclaración del profesor:

- No se afirma qué campos de auditoría (incluida IP) o financieros permanecen tras el olvido, ni el régimen exacto del registro permanente de baneo (7.3.2) frente a la eliminación.
- El historial de chatbot asociado a una cuenta eliminada seguirá la regla que cierre P1 (`PO-18`).

---

## 8. Portabilidad (`PROFESOR` + `PO-15` + `PENDIENTE P2`)

- Formatos: JSON/XML estructurados y reporte PDF completo (`PROFESOR`).
- **Piso documentado (`PO-15`):** datos de registro (nombres, apellidos, email, apodo, avatar) más inventario, estadísticas, comentarios e historial de transacciones.
- **Techo (`PENDIENTE P2`):** si “todos sus datos” obliga a incluir sanciones, IP de auditoría, chat u otros datos personales no listados, se actualizará esta sección en v1.0.

---

## 9. Seguridad (`PROFESOR` obligación + `TECNICO` medios)

- Cifrado de información sensible en base de datos (`PROFESOR` 7.3.6). Algoritmo y arquitectura = `TECNICO` (Fase 4; aprobación de cliente según mediación).
- Anonimización para análisis estadísticos (`PROFESOR`).
- 2FA obligatoria para administradores (`PROFESOR`); canal correo = `PO-12`.

---

## 10. Control de versiones (`PO-01`)

| Versión | Fecha | Cambios |
| --- | --- | --- |
| 0.1 | 2026-08-19 | Primera publicación PO. P1/P2 abiertas. |

La v1.0 incorporará `ACLARACION-PROFESOR` de P1 y P2 cuando existan.

---

## 11. Aceptación

Al crear una cuenta, el usuario declara haber leído y aceptado la versión de esta Política mostrada en el alta (`PO-02`).
