# Política WSJF

[Inicio](../../README.md) · [Product Backlog](product-backlog-policy.md) · [Métricas](scrum-metrics-policy.md) · [Definition of Ready](definition-of-ready.md)

## Fórmula

```text
WSJF =
(User Value + Time Criticality + Risk Reduction) / Story Points
```

## Escalas iniciales

- User Value: entero de 1 a 10.
- Time Criticality: entero de 1 a 10.
- Risk Reduction: entero de 1 a 10.
- Story Points: `{1, 2, 3, 5, 8}`.
- Resultado: redondeado a dos decimales.

No se calcula WSJF si faltan Story Points ni se permite dividir entre cero. El Product Owner define User Value, Time Criticality y Risk Reduction; Developers definen Story Points durante Refinement. El cálculo ocurre después de la estimación.

## Uso

El Product Backlog se ordena por WSJF descendente como evidencia cuantitativa de priorización. WSJF no reemplaza el juicio del Product Owner. Dependencias reales, riesgos, compromisos académicos y objetivos del Sprint pueden justificar excepciones; toda excepción debe documentarse.

WSJF es un campo derivado: no está fijado en el Issue Type User Story, pero continúa disponible y visible en el Project para cálculo, ordenamiento y auditoría. No se recalcula ni escribe automáticamente sin una automatización expresamente aprobada.
