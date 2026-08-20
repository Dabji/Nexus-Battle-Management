# Verificación documental EN-011 (Fase 2)

**Estado:** CERRADA Y CONGELADA — 2026-08-19  
**Corpus Nivel 1:** Mediación Docente Proyecto Integrador II 2026-20 (MSc. Lenin Javier Serrano Gil)  
**Regla aplicada:** profesor autoriza · Issue contextualiza · código no existe  

Este archivo es el **volcado** de la verificación de Fase 2. **No es una reauditoría.** No se modifica salvo nueva documentación oficial del profesor.

---

## Contrato de implementación

Ninguna línea de código, tabla, endpoint, política ni flujo de consentimiento quedó autorizada como solución. El profesor confirma obligaciones de producto; no cierra el *cómo*.

---

## Cadena Fase 1 → profesor

| Fase 1 (afirmación) | Evidencia del profesor | Resultado | ¿Autoriza implementar? |
| --- | --- | --- | --- |
| Registro pide nombres, apellidos, email, contraseña, apodo y avatar | Mediación 7.1 L1800-1801 y 7.3.2 L1942-1944 | CONFIRMADO | El producto debe solicitar esos seis datos. No extras ni el cómo persistirlos. |
| El registro exige preguntas de seguridad | 7.1 L1798-1799 | PARCIAL | Deben existir preguntas previas al recovery. No número, texto ni almacenamiento. |
| Contraseña > 8 caracteres y 4 clases | 7.1 L1801-1802 | CONFIRMADO | Regla de composición. Precisión “8 no cumple / 9 mínimo” es de equipo, no del profesor. |
| Apodo máximo 32 caracteres | Profesor prohíbe ofensas/políticos/celebridades/marcas; sin tope numérico | NO RESPALDADO | El 32 no es requisito académico. |
| Avatar máximo 500 MB | Exige avatar; sin tamaño/formato | NO RESPALDADO | Decisión de equipo/cliente fuera del documento. |
| RNF-11 exige mínimos, política, consentimiento, olvido y portabilidad | Documento no usa RNF-11. 7.3.6 confirma consentimiento, portal, olvido 30 días, JSON/XML/PDF | PARCIAL | No tratar la paráfrasis de #197 como texto canónico de RNF-11. |
| Consentimiento explícito exigido | 7.3.6 L2081 | PARCIAL | Autoriza que el mecanismo exista. No checkbox, tabla ni flujo. |
| Política propia versionada publicada y trazable | 7.3.2 / 7.4.12 asumen políticas; no ordenan el artefacto | NO RESPALDADO | El profesor asume políticas; no especifica el entregable. |
| Eliminación en máximo 30 días | 7.3.6 L2088 | CONFIRMADO | Plazo máximo. No inicio del cómputo ni job. |
| Tras el olvido solo queda auditoría (#37) | 7.3.6: financieros + auditoría; 7.3.5: 5 años; 7.3.2: baneo permanente; #37 omite financieros | CONFLICTO | No implementar borrado hasta clasificar/cerrar en Fase 3. |
| Auditoría 5 años e IP | 7.3.5 L2059-2071 | CONFIRMADO | Como registro administrativo. No como lista de lo que sobrevive al olvido. |
| Portabilidad JSON/XML y PDF con 4 bloques | 7.3.6 L2093-2095 | PARCIAL | Formatos sí. Alcance de “todos sus datos” ambiguo. |
| Login con email o apodo y sesión JWT | No describe identificador ni JWT | NO RESPALDADO | De #11; el profesor no los escribe. |
| 2FA administrativo por correo | 7.3.9 L2137: 2FA admin sí; canal no | PARCIAL | 2FA admin sí. Canal correo no. |
| Correos publicitarios (HU-55) | 7.4.12 publicidad; 7.3.6 consentimiento; sin relación | CONFLICTO | No diseñar publicidad ni consentimiento publicitario como requisito cerrado. |
| SMS opcional en suspensión | 7.3.7 L2100; registro sin teléfono | CONFLICTO | No implementar SMS ni crear campo teléfono. |
| Directorio activo para perfiles y credenciales | §8 L3139-3140; L1712-1713 aprobación cliente | PARCIAL | Guía de infraestructura, no diseño cerrado de EN-011. |
| «Sí, esos campos» autorizaba implementar registro | Corrección Fase 2 | CORREGIDO | Ninguna línea de código. Contrato de implementación vacío. |

---

## Datos: autorizados vs no diseñables

| Dato | Sección / línea | Uso escrito | Autorizado como requisito | ¿Diseño/código? |
| --- | --- | --- | --- | --- |
| Nombres | 7.1 L1800; 7.3.2 L1943 | Obligatorio de registro | Sí como dato de cuenta | No el modelo |
| Apellidos | 7.1 L1800; 7.3.2 L1943 | Obligatorio de registro | Sí como dato de cuenta | No el modelo |
| Email | 7.1; 7.3.2; 7.3.7; 7.4.12 | Cuenta y comunicaciones | Sí | No el modelo |
| Contraseña | 7.1 L1800-1802 | Credencial | Sí el dato y la regla | No hash/cifrado concreto |
| Apodo | 7.1; 7.3.2 | Identidad pública | Sí + lista negra | No el tope 32 |
| Avatar | 7.1; 7.9 | Imagen de cuenta | Sí que existe | No 500 MB |
| Preguntas de seguridad | 7.1 L1798-1799 | Recuperar cuenta | Sí que existen | No cuántas ni cómo se guardan |
| Preferencias del sistema | 7.1 L1794 | Mi Cuenta | La categoría | Ningún campo |
| Suscripciones y pagos | 7.1 L1796 | Mi Cuenta | La categoría | Operaciones no listadas |
| Datos de tarjeta (checkout) | 7.5 | Pago simulado | El formulario | No si se persisten |
| IP de auditoría | 7.3.5 L2066 | Auditoría admin | Sí en el log | No vs olvido |
| Teléfono | No enumerado | — | No | SMS L2100 en conflicto |
| Consentimiento / versión de política | 7.3.6 L2081 | Tratamiento | Que exista mecanismo | Campos y flujo no |

---

## Finalidades escritas

| Finalidad | Sección | Dato asociado | ¿Cerrada? |
| --- | --- | --- | --- |
| Disponer de cuenta de jugador | 7.1 / 7.3.2 | Los 6 datos de registro | Sí |
| Recuperar acceso | 7.1 L1798-1799 | Preguntas + código al correo | Sí el flujo, no el protocolo |
| Administrar perfil y credenciales | 7.1 L1790-1798 | Categorías Mi Cuenta | Categorías sí; campos no |
| Comunicar alta, recovery, misiones, subasta y publicidad | 7.4.12 | Email | Publicidad vs consentimiento = conflicto |
| Sancionar y notificar | 7.3.2; 7.3.7 | Email; SMS opcional | SMS = conflicto |
| Consultar datos almacenados | 7.3.6 L2082 | Datos no listados | Portal sí; inventario no |
| Eliminar cuenta y datos asociados | 7.3.6 L2085-2090 | Cuenta + asociados | Excepción no cerrada |
| Portar datos | 7.3.6 L2093-2095 | «Todos» + 4 bloques + PDF | Formatos sí; esquema no |
| Auditar acciones administrativas | 7.3.5 | Actor, IP, valores, motivo | Sí; tensión con olvido |
| Analizar estadísticamente | 7.3.6 L2080 | Conjunto no listado | Finalidad sí; conjunto no |

---

## Conflictos registrados en Fase 2 (C1–C8)

| ID | Conflicto | Tratamiento en Fase 3 (no resuelto aquí) |
| --- | --- | --- |
| C1 | Olvido vs auditoría inmutable 5 años | `PENDIENTE P1` (profesor) |
| C2 | Financieros + auditoría (mediación) vs #37 solo auditoría | PO alinea Issue al profesor; no se pregunta |
| C3 | Eliminación completa vs registro permanente de baneo | `PENDIENTE P1` (profesor) |
| C4 | Consentimiento explícito vs publicidad por correo | Decisión PO (PO-04) |
| C5 | SMS opcional sin teléfono en registro | Decisión PO (PO-05) |
| C6 | «Todos sus datos» vs cuatro rubros | `PENDIENTE P2` (profesor) |
| C7 | Active Directory vs información en BD | `TECNICO` (Fase 4 + cliente) |
| C8 | «Ley de protección de datos» sin marco concreto | Decisión PO (PO-16): no inventar norma |

---

## Qué no se diseñó en Fase 2

Nada de solución técnica. Minimización inventada, política versionada como mandato del profesor, JWT, 500 MB, 32 caracteres y tablas de consentimiento **no** salen de la mediación como autorización de implementación.
