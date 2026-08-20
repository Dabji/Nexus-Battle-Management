# Notas internas — Issues relacionadas con EN-011

**Estado:** BORRADOR INTERNO — **no aplicar** ediciones a GitHub todavía  
**Fecha:** 2026-08-19  
**Regla del plan:** cero ediciones de Issues, cero tasks de implementación, cero PRs de código hasta criterio explícito del PO tras avanzar Fase 3.

Las Issues **organizan trabajo**; no son autoridad académica. La mediación manda.

---

## #197 — EN-011

- Separar lo que viene de 7.3.6 de añadidos de equipo (datos mínimos, matriz, ADD, paráfrasis RNF-11).
- No presentar RNF-11 como SRS del profesor.
- Cuando el PO autorice: enlazar `docs/en-011/`.

## #10 — Registro / HU-01

- Tope 32 del apodo y 500 MB del avatar = `PO-11`, no mediación.
- Consentimiento en el alta = `PO-02` (si se documenta en la Issue, etiquetar como PO).

## #11 — Cuenta / login

- Login email o apodo y 2FA admin por correo = `PO-12`.
- JWT = `TECNICO`, no del profesor.

## #37 — HU-43 (olvido / eliminación)

- Excepción académica de la mediación = registros **financieros y** auditoría (no solo auditoría).
- Permanencia de baneo / 5 años / IP = esperar `PENDIENTE P1`.
- **No** crear tasks de borrado todavía.

## #39 — HU-45 (portabilidad)

- Piso = `PO-15` (alta + cuatro rubros + formatos).
- Techo = `PENDIENTE P2`.
- **No** crear tasks de esquema JSON/XML todavía.

## #85 — Correo / HU-55

- Publicidad ya está en 7.4.12 (`PROFESOR`).
- Relación con consentimiento = `PO-04` (mismo consentimiento; sin opt-in extra).
- No inventar un requisito académico nuevo de marketing.

---

## Checklist antes de tocar Issues

- [ ] P1/P2 enviadas (registro de envío en 03-preguntas-profesor.md).
- [ ] PO autoriza explícitamente la edición de cada Issue.
- [ ] Cada afirmación nueva lleva etiqueta `PROFESOR` / `PO-xx` / `PENDIENTE` / `TECNICO`.
- [ ] Ninguna task de implementación de HU-43/45 mientras P1/P2 sigan abiertas.
