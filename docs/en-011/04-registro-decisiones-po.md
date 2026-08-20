# Registro de decisiones del Product Owner — EN-011

**Fecha de firma:** 2026-08-19  
**Autoridad:** Product Owner  
**Etiqueta:** `PO` — estas decisiones **no** son texto de la mediación docente  
**Estado:** FIRMADAS (PO-01 … PO-18)

Regla: nada de este archivo se cita como requisito del profesor. Todo lo técnico (tablas, APIs, algoritmos) permanece `TECNICO`.

---

## Consentimiento de producto (resumen PO-02 / PO-03 / PO-04)

- El visitante acepta la Política de Privacidad publicada (versión visible) **en el alta**. Sin aceptación no hay cuenta. (`PO-02`)
- Evidencia mínima a registrar (contenido, no modelo): titular, que aceptó, versión de política, fecha/hora. (`PO-03`)
- Los mensajes publicitarios de 7.4.12 son una finalidad cubierta por ese mismo consentimiento; **no** hay opt-in publicitario aparte. (`PO-04`)

---

## Decisiones firmadas

| ID | Decisión | Motivo | Evidencia / límite | Estado |
| --- | --- | --- | --- | --- |
| PO-01 | Publicar Política de Privacidad del proyecto, **versionada**, como artefacto PO en este paquete. | El profesor asume políticas; no ordena el archivo ni el versionado. | No inventar finalidades, leyes ni plazos. Cláusulas P1/P2 = `PENDIENTE`. | FIRMADA |
| PO-02 | Consentimiento explícito en el **alta**; sin aceptación no hay cuenta. Versión de política visible. | 7.3.6 exige mecanismo, no el momento. | El *cómo* (UI/API) = `TECNICO`. | FIRMADA |
| PO-03 | Evidencia mínima: titular, aceptación, versión, fecha/hora. | Necesaria para que el consentimiento sea demostrable. | No se define esquema ni persistencia. | FIRMADA |
| PO-04 | Publicidad (7.4.12) cubierta por el mismo consentimiento; sin opt-in extra. Cierra C4. | Publicidad ya es finalidad escrita. | Si el profesor exige opt-in separado, se corrige. | FIRMADA |
| PO-05 | No pedir teléfono; no ofrecer SMS. Cierra C5. | “Opcional” permite no implementarlo; teléfono no está en el registro. | — | FIRMADA |
| PO-06 | Información de contacto = **email**. | Único canal enumerado en el alta. | No crear más canales. | FIRMADA |
| PO-07 | No inventar campos de preferencias, suscripciones ni pagos en EN-011. | 7.1 nombra categorías, no atributos. | Detalle = HU de esos módulos. | FIRMADA |
| PO-08 | No recolectar ubicación; moneda de 7.5 fuera de EN-011. | No está en el registro. | — | FIRMADA |
| PO-09 | Datos de tarjeta del checkout simulado no son almacén de EN-011. | Coherente con pasarela simulada; chatbot no debe guardarlos (7.4.8). | Procesamiento del simulador = `TECNICO`. | FIRMADA |
| PO-10 | Preguntas de seguridad: **3** elegidas de un catálogo institucional de **8**, configuradas en el alta. | Recovery exige preguntas “previamente configuradas”; el profesor no fija número ni texto. | Textos = `PO` (ver catálogo abajo). | FIRMADA |
| PO-11 | Apodo: máximo **32** caracteres. Avatar: imagen, máximo **500 MB**. | Topes no académicos; criterio de equipo. | Etiquetado `PO`, no mediación. | FIRMADA |
| PO-12 | Login: **email o apodo** + contraseña. 2FA admin por **correo**. | Profesor no elige identificador ni canal de 2FA. | JWT/tokens = `TECNICO`. | FIRMADA |
| PO-13 | Verificación de identidad del olvido = **titular autenticado**; sin KYC. | 7.3.6 pide verificar; no pide documento. | No cédula ni biométricos. | FIRMADA |
| PO-14 | El plazo de 30 días corre desde el **acuse** de una solicitud válida. | El tope es del profesor; el inicio del cómputo no está escrito. | Distinto del plazo de apelación (7.3.2). | FIRMADA |
| PO-15 | Exportación **mínima**: seis datos de alta + cuatro rubros de 7.3.6. Techo = `PENDIENTE P2`. | No recortar lo enumerado ni cerrar “todos sus datos”. | JSON/XML no se diseñan ahora. | FIRMADA |
| PO-16 | No nombrar una ley concreta. Citar “ley de protección de datos” como la mediación. Cierra C8. | Inventar 1581/GDPR fabricaría marco normativo. | — | FIRMADA |
| PO-17 | No decidir AD vs BD, algoritmo de cifrado, jobs ni endpoints. Cierra C7 como aplazamiento. | Guía de infraestructura + aprobación de cliente (L1712–1713, §8). | `TECNICO` / Fase 4. | FIRMADA |
| PO-18 | Historial de chatbot: el usuario puede borrarlo (7.4.8). Si se elimina la cuenta, sigue la regla que cierre P1. | No inventar régimen paralelo de conservación. | No diseñar borrado de chat hasta P1. | FIRMADA |

---

## Catálogo institucional de preguntas de seguridad (PO-10)

Etiqueta: `PO`. **No** atribuir al profesor.

El usuario elige **3** preguntas distintas y configura sus respuestas en el alta.

1. ¿Cuál fue el nombre de tu primera mascota?
2. ¿En qué ciudad naciste?
3. ¿Cuál es el segundo nombre de tu madre o padre?
4. ¿Cuál fue el nombre de tu escuela primaria?
5. ¿Cuál es tu comida favorita de la infancia?
6. ¿Cómo se llamaba tu mejor amigo(a) de la infancia?
7. ¿Cuál fue tu primer personaje o héroe favorito?
8. ¿En qué calle vivías cuando eras niño(a)? (solo el nombre de la calle)

Almacenamiento de respuestas, hashing y flujo de recovery = `TECNICO`.

---

## Pendientes que el PO no firma

| ID | Tema | Etiqueta |
| --- | --- | --- |
| P1 | Conservación post-olvido / auditoría / baneo | `PENDIENTE P1` |
| P2 | Techo de “todos sus datos” | `PENDIENTE P2` |

---

## Aplazado a diseño técnico

Cifrado concreto, Active Directory vs BD, JWT/revocación, esquemas, endpoints, jobs de borrado, backups vs olvido, generación PDF/JSON, implementación de 2FA.
