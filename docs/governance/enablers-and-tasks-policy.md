# Política de Enablers y Tasks

[Inicio](../../README.md) · [Product Backlog](product-backlog-policy.md) · [Definition of Ready](definition-of-ready.md) · [Métricas](scrum-metrics-policy.md)

| Aspecto | Enabler | Task |
|---|---|---|
| Propósito | Capacidad habilitadora | Paso concreto |
| Padre | Epic | User Story o Enabler |
| Story Points | Sí | No |
| Priorización | Product Backlog | Dentro del padre |
| Criterios | Independientes | Técnicos subordinados |
| Velocidad | Métrica separada | No cuenta |

## Cuándo usar un Enabler

Se crea un Enabler cuando el resultado habilita varias historias o una Epic, reduce un riesgo técnico relevante o produce conocimiento verificable necesario para decidir. Debe tener criterios propios, evidencia y un alcance estimable de máximo 8 Story Points; si lo supera, se divide.

Ejemplo candidato para Nexus Battles VI: establecer una capacidad reutilizable de pruebas de contrato que permita verificar integraciones de varias User Stories. El ejemplo no presupone un repositorio ni una tecnología concreta.

## Cuándo usar una Task

Se crea una Task para un paso técnico concreto requerido por una User Story o Enabler. Es subissue de su padre, tiene Module, corresponde preferiblemente a un único repositorio futuro y define condiciones técnicas de finalización. No tiene Story Points independientes.

Ejemplo: implementar y evidenciar un caso de prueba específico requerido por un criterio de una User Story. Si el mismo trabajo exige cambios independientes en dos módulos, Developers evalúan crear una Task por módulo.

## Reglas de decisión

1. Si entrega valor funcional directo a un usuario, debe evaluarse como User Story, no como Enabler.
2. Si habilita varias historias o reduce un riesgo relevante con resultado independiente, corresponde a Enabler.
3. Si es un paso subordinado para completar un padre, corresponde a Task.
4. Si es una actividad pequeña sin criterio independiente, no debe elevarse artificialmente a Enabler.
5. Enablers se priorizan y miden separadamente; Tasks no cuentan como velocidad.
