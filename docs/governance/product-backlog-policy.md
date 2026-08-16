# Política del Product Backlog

[Inicio](../../README.md) · [Definition of Ready](definition-of-ready.md) · [Flujo Scrum](scrum-workflow.md) · [WSJF](wsjf.md)

## Fuente única de verdad

`Nexus-Battle-VI/Nexus-Battle-Management` contiene el único Product Backlog para Team Alfa, Team Beta y Team Gama. Los futuros repositorios de microservicios tendrán Issues y Projects deshabilitados y no duplicarán trabajo.

La correspondencia arquitectónica inicial para esos repositorios futuros es `1 Module = 1 repositorio de desarrollo = 1 límite principal de microservicio`. Las excepciones requieren una decisión arquitectónica independiente; esta política no afirma que esos repositorios ya existan.

## Tipos y jerarquía

- **Epic:** objetivo amplio que agrupa capacidades relacionadas.
- **User Story:** necesidad con valor funcional directo para un usuario.
- **Enabler:** capacidad técnica que habilita historias o Epics o reduce un riesgo relevante.
- **Task:** trabajo técnico subordinado a una User Story o Enabler.
- **Bug:** desviación verificable frente al comportamiento esperado.

La jerarquía nativa es Epic → User Story/Enabler → Task. Los Bugs se relacionan con la capacidad afectada según su origen.

## Responsabilidades

- Product Owners: contenido, criterios, Priority, User Value, Time Criticality, Risk Reduction, RF Traceability, Story Map Activity, Release Slice y aceptación.
- Developers: Story Points, Tasks, dependencias técnicas, implementación y evidencia.
- Scrum Masters: Refinement, DoR/DoD, flujo, Sprints, impedimentos y métricas.

## Priorización

Priority expresa la decisión de negocio. WSJF aporta un orden cuantitativo después de que Developers estiman Story Points. El Product Backlog se ordena por WSJF descendente, sujeto al juicio del Product Owner, dependencias y objetivos del Sprint. Las excepciones deben quedar documentadas.

## Dependencias

Se utilizan exclusivamente las relaciones nativas `Blocked by` y `Blocking`. No se crea un campo de texto sustituto. Una dependencia documental no implica por sí sola que un elemento no pueda iniciarse hasta que otro esté Done; el bloqueo debe ser real y explicable.

## Refinement y Sprint Planning

Durante Refinement se aclaran alcance, criterios, dependencias y estimación. Solo los elementos que cumplen la [Definition of Ready](definition-of-ready.md) pueden pasar a `Ready`. Sprint Planning selecciona User Stories y Enablers `Ready`, define Sprint y confirma Team sin alterar Story Points unilateralmente.

## Reglas por tipo

- Las User Stories entregan valor funcional y conservan criterios propios.
- Los Enablers se priorizan en el Product Backlog y se miden separadamente.
- Las Tasks se priorizan dentro de su padre, no tienen Story Points independientes y no cuentan como velocidad.
- Los Bugs incluyen reproducción, impacto, regresión y criterios de solución. Su participación en métricas requiere una política futura explícita.

## Trazabilidad y Story Mapping

RF Traceability conserva los identificadores RF/RNF verificables. Story Map Activity ubica la User Story en una actividad. Release Slice aplica a User Story y Enabler y expresa el incremento previsto (`MVP`, `Release 2`, `Release 3` o `Future`). Estos campos no reemplazan la relación Parent issue ni los criterios de aceptación.

## Sprint y Milestone

Sprint es un campo de tipo Iteration para la iteración operativa. Milestone representa una entrega académica. No deben utilizarse como equivalentes ni asignarse automáticamente uno a partir del otro.

## Política de cambios

Los cambios de contenido y metadatos se realizan por el rol responsable y dentro de Refinement, Sprint Planning o aceptación según corresponda. No se duplican Issues en microservicios ni se incorporan Pull Requests externos como tarjetas independientes del Product Backlog.
