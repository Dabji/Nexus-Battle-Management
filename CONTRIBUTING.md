# Contribución a Nexus-Battle-Management

Este es un repositorio de gestión del producto. No utiliza Pull Requests para su operación normal y no contiene código del producto. Las implementaciones y sus Pull Requests pertenecerán a los futuros repositorios de microservicios.

## Responsabilidades

### Product Owners

Son responsables de Epics, User Stories, criterios de aceptación, Priority, User Value, Time Criticality, Risk Reduction, RF Traceability, Story Map Activity, Release Slice y aceptación funcional.

### Developers

Son responsables de Story Points, Tasks técnicas, dependencias de implementación, código en los microservicios, evidencia técnica y Pull Requests externos. No asignan Story Points independientes a las Tasks.

### Scrum Masters

Son responsables de facilitar Refinement, verificar Definition of Ready y Definition of Done, administrar el flujo del Project y los Sprints, visibilizar impedimentos y custodiar las métricas Scrum.

## Cambios administrativos

Los archivos de Management solo pueden ser modificados por Product Owners o Scrum Masters autorizados. Cuando exista autorización para publicar un cambio:

1. Se confirma un respaldo vigente y un working tree controlado.
2. Se limita el cambio a archivos expresamente autorizados.
3. Se validan Markdown, YAML, enlaces y ausencia de secretos.
4. Se revisa el diff completo antes de registrar el cambio.
5. Se crea un commit directo, atómico y descriptivo en `main`.
6. Se solicita autorización antes del push cuando el plan de ejecución lo exija.
7. Se verifica el contenido remoto y que ninguna Issue haya sido modificada.

No se permite force push, reescritura del historial ni mezclar cambios administrativos independientes. Una reversión se realiza mediante un nuevo commit que deshaga de forma trazable el cambio anterior.

## Trabajo funcional

El contenido de las Issues no se modifica mediante commits. Epics, User Stories, Enablers, Tasks, Bugs, relaciones y campos del Project se gestionan en GitHub con los roles y controles definidos en la [política del Product Backlog](docs/governance/product-backlog-policy.md).

Los Pull Requests externos deben seguir la [política de trazabilidad entre repositorios](docs/governance/cross-repository-traceability.md).
