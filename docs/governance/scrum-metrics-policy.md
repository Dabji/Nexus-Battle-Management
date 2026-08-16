# Política de métricas Scrum

[Inicio](../../README.md) · [Product Backlog](product-backlog-policy.md) · [WSJF](wsjf.md) · [Enablers y Tasks](enablers-and-tasks-policy.md)

## Definiciones

```text
Product Velocity(Team, Sprint)
= suma de Story Points de User Stories en Done
```

```text
Enablement Completed(Team, Sprint)
= suma de Story Points de Enablers en Done
```

```text
Completed Delivery Load
= Product Velocity + Enablement Completed
```

## Inclusión y exclusión

No cuentan Tasks, trabajo parcial, elementos fuera de Done, elementos sin Sprint ni elementos sin Team. Los Bugs no cuentan salvo que se apruebe y documente una política futura distinta.

Los Story Points pertenecen a la User Story o Enabler padre. No se suman puntos desde subissues ni se distribuyen entre Tasks.

## Cortes y agregación

- La velocidad se calcula por Team Alfa, Team Beta y Team Gama para cada Sprint.
- La velocidad global es la suma de los tres equipos para el mismo Sprint, sin duplicar elementos.
- El momento de corte es el cierre formal del Sprint.
- Solo se considera Done cuando la Issue está cerrada y el Project refleja Done.
- Si un elemento se reabre antes del corte, se excluye del resultado de ese Sprint.
- Si se reabre después del corte, el ajuste debe quedar documentado y reflejarse en el siguiente reporte oficial.

Los Story Points no se cambian durante el Sprint salvo Refinement formal, con justificación y visibilidad para PO, Developers y Scrum Master.

## Uso responsable

Las métricas permiten inspeccionar capacidad y tendencia del sistema de entrega. No se utilizan para comparar personas, medir productividad individual ni incentivar estimaciones infladas.
