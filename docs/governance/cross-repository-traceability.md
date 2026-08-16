# Trazabilidad entre repositorios

[Inicio](../../README.md) · [Product Backlog](product-backlog-policy.md) · [Definition of Done](definition-of-done.md) · [Enablers y Tasks](enablers-and-tasks-policy.md)

## Modelo

```text
Management:
Issues + Project + Planning.
Sin Pull Requests de desarrollo.

Microservicios futuros:
Código + Pull Requests + CI/CD.
Sin Issues ni Projects propios.
```

Management es la fuente única de verdad. Los repositorios de microservicios no duplicarán Epics, User Stories, Enablers, Tasks ni Bugs.

La correspondencia inicial propuesta para la arquitectura futura es `1 Module = 1 repositorio de desarrollo = 1 límite principal de microservicio`. Ningún repositorio se considera existente hasta que su nombre, alcance y Team propietario hayan sido aprobados.

## Referencia obligatoria

Todo Pull Request externo debe usar el nombre completo:

```text
Nexus-Battle-VI/Nexus-Battle-Management#NUMERO
```

Desde otro repositorio no se utiliza `#NUMERO`, porque apuntaría a una Issue local inexistente o equivocada.

## User Stories y Tasks

Una User Story que afecte varios módulos se descompone en Tasks centrales. Cada Task tiene Module y corresponde preferiblemente a un único repositorio. Si requiere cambios independientes en varios repositorios, Developers evalúan dividirla durante Refinement o Sprint Planning.

Cuando un Pull Request completa totalmente una Task puede incluir:

```text
Closes Nexus-Battle-VI/Nexus-Battle-Management#TASK
```

Si la implementación es parcial, solo la referencia sin `Closes`. Un Pull Request no cierra la User Story padre por defecto. La HU permanece abierta hasta que todos los módulos estén integrados, se cumpla la DoD, exista evidencia y el Product Owner acepte el resultado.

## Bugs y Enablers

Un Pull Request solo puede cerrar automáticamente un Bug cuando resuelve completamente el defecto, las regresiones están aprobadas y no queda trabajo en otro módulo. Los Pull Requests de un Enabler cierran preferiblemente sus Tasks subordinadas; el Enabler padre se cierra después de demostrar todos sus criterios y evidencia.

## Evidencia y Product Backlog

Los enlaces a Pull Requests, pipelines, pruebas y despliegues se registran como evidencia desde la Issue central. Los Pull Requests externos deben ser visibles en Timeline, Development o referencias enlazadas, pero no se agregan como tarjetas independientes del Product Backlog.

La automatización de estados a partir de Pull Requests externos permanece deshabilitada hasta completar una prueba controlada entre repositorios.
