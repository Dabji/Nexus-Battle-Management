# Nexus Battles VI — Gestión del producto: guía técnica

> Documentación técnica escrita durante el desarrollo. La presentación del proyecto está en el [README](../README.md).

`Nexus-Battle-Management` es el repositorio central de administración de Nexus Battles VI. Es la fuente única de verdad para Issues, Product Backlog, GitHub Project, Story Mapping, Sprints, políticas Scrum, formularios, trazabilidad y métricas.

Este repositorio no contiene código del producto ni recibe Pull Requests de desarrollo.

## Arquitectura de repositorios

```text
Management:
Issues + Project + Planning.
Gobierno documental y automatización del backlog.
Sin Pull Requests de desarrollo.

Microservicios futuros:
Código + ramas + Pull Requests + CI/CD.
Sin Issues ni Projects propios.
```

Los repositorios de microservicios todavía no se presuponen creados. Su definición y configuración requieren aprobación arquitectónica independiente.

La decisión inicial para esa arquitectura futura es:

```text
1 Module
= 1 repositorio de desarrollo
= 1 límite principal de microservicio
```

Cualquier excepción deberá aprobarse como una decisión arquitectónica independiente.

## Jerarquía del trabajo

```text
Epic
├── User Story
│   └── Task
└── Enabler
    └── Task
```

Los Bugs se registran centralmente en este repositorio y se relacionan con la capacidad afectada. Una Task no recibe Story Points independientes: la estimación permanece en su User Story o Enabler padre.

## Roles

- **Product Owners:** mantienen Epics, User Stories, criterios de aceptación, valor, prioridad, trazabilidad y aceptación.
- **Scrum Masters:** facilitan Refinement, Sprints, flujo, métricas y cumplimiento de DoR/DoD.
- **Developers:** estiman, crean Tasks técnicas, implementan en los futuros microservicios y aportan evidencia.
- **Team Alfa, Team Beta y Team Gama:** ejecutan el trabajo asignado mediante el Project compartido.

## Navegación

- [Definition of Ready](governance/definition-of-ready.md)
- [Definition of Done](governance/definition-of-done.md)
- [Política del Product Backlog](governance/product-backlog-policy.md)
- [Flujo Scrum](governance/scrum-workflow.md)
- [Trazabilidad entre repositorios](governance/cross-repository-traceability.md)
- [Política de métricas Scrum](governance/scrum-metrics-policy.md)
- [Política de Enablers y Tasks](governance/enablers-and-tasks-policy.md)
- [Política WSJF](governance/wsjf.md)

## Reglas clave

1. `Nexus-Battle-Management` es la única fuente de verdad del trabajo.
2. Los futuros microservicios tendrán Issues y Projects deshabilitados.
3. Los Pull Requests de desarrollo se crean en los repositorios de microservicios, nunca en Management.
4. Una User Story se cierra únicamente después de cumplir la Definition of Done y recibir aceptación del Product Owner.
5. Las Tasks no tienen Story Points independientes ni cuentan como velocidad.
6. Sprint es un campo de tipo Iteration; Milestone representa una entrega académica. No son equivalentes.
7. Todo Pull Request externo usa una referencia completa como `Nexus-Battle-VI/Nexus-Battle-Management#NUMERO`.
