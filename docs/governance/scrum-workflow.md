# Flujo Scrum

[Inicio](../../README.md) · [Product Backlog](product-backlog-policy.md) · [Definition of Ready](definition-of-ready.md) · [Definition of Done](definition-of-done.md)

## Flujo vigente

```text
Backlog
→ Refinement
→ Ready
→ TO-DO
→ In Progress
→ In Review
→ Done
```

`TO-DO` es el nombre vigente. `Todo` queda registrado únicamente como posible normalización futura que requerirá revisión separada de filtros y workflows.

## Transiciones

| Transición | Responsable principal | Condición |
|---|---|---|
| Nuevo item → Backlog | Automatización del Project | La Issue se agrega al Project; no se asignan Sprint ni Release Slice automáticamente. |
| Backlog → Refinement | Product Owner / Scrum Master | El elemento está priorizado para aclaración. |
| Refinement → Ready | Scrum Master con PO y Developers | Cumple completamente la Definition of Ready. |
| Ready → TO-DO | Equipo en Sprint Planning | Fue seleccionado, tiene Team y Sprint y respeta la capacidad. |
| TO-DO → In Progress | Developers | El trabajo comenzó y se verificaron dependencias. |
| In Progress → In Review | Developers | La implementación e integración necesarias están listas para revisión y aceptación. |
| In Review → Done | Workflow `Item closed → Done` | PO/SM cierra la Issue después de DoD y aceptación. |

## Workflows nativos

- `Auto-add to project`: habilitado para Issues de `Nexus-Battle-VI/Nexus-Battle-Management` que cumplan `is:issue`; no incorpora Pull Requests ni elementos de otros repositorios.
- `Item added to project → Backlog`: habilitado para nuevos elementos incorporados.
- `Item closed → Done`: habilitado; cerrar la Issue es la operación oficial posterior a la aceptación.
- `Auto-add sub-issues to project`: habilitado.
- `Auto-close issue`: deshabilitado para impedir que mover una tarjeta a Done omita la aceptación.
- `Pull request linked to issue`: deshabilitado hasta validar el comportamiento entre repositorios y tipos.
- `Pull request merged`: deshabilitado; un merge no implica que una HU esté Done.
- `Item reopened`: sin automatización global. Según la causa, PO/SM decide entre `In Review`, `In Progress` o `TO-DO`.

## Cadencia

Los Sprints duran 14 días. Los espacios de una semana entre Sprints son descansos académicos intencionales y no deben normalizarse automáticamente.

- **Sprint Planning:** selecciona elementos `Ready`, confirma objetivo, Team, Sprint y capacidad.
- **Daily Scrum:** inspecciona progreso, coordinación y bloqueos; no es un reporte individual de desempeño.
- **Refinement:** prepara trabajo futuro y verifica DoR; puede realizarse durante el Sprint.
- **Sprint Review:** demuestra incrementos y recoge aceptación y retroalimentación.
- **Retrospective:** inspecciona el proceso y acuerda mejoras verificables.

El trabajo reabierto vuelve manualmente al estado que corresponda a su causa; no se aplica una regla única.
