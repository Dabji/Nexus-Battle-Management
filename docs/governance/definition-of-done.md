# Definition of Done

[Inicio](../../README.md) · [Definition of Ready](definition-of-ready.md) · [Flujo Scrum](scrum-workflow.md) · [Trazabilidad](cross-repository-traceability.md)

## Propósito

La Definition of Done (DoD) establece la evidencia mínima para considerar terminado un incremento. Complementa los criterios de aceptación de cada elemento; no los sustituye.

## Lista de verificación

- [ ] Todos los criterios de aceptación están cumplidos y demostrados.
- [ ] Las pruebas unitarias aplicables están aprobadas.
- [ ] Las pruebas de integración aplicables están aprobadas.
- [ ] Las pruebas de contrato están aprobadas cuando existe interacción entre servicios.
- [ ] Las pruebas de aceptación están aprobadas.
- [ ] Se realizó revisión por pares del código.
- [ ] El pipeline está verde.
- [ ] La cobertura global es al menos 80 % cuando aplica al componente.
- [ ] Los controles de seguridad aplicables no presentan hallazgos críticos sin resolver.
- [ ] La integración con los módulos afectados está completada.
- [ ] No existen defectos críticos conocidos asociados al alcance.
- [ ] La documentación funcional y técnica aplicable está actualizada.
- [ ] La evidencia está enlazada desde la Issue central y no contiene secretos.
- [ ] El despliegue se verificó cuando aplica.
- [ ] El procedimiento de rollback se documentó y verificó cuando aplica.
- [ ] La observabilidad de los servicios críticos se verificó cuando aplica.
- [ ] El Product Owner aceptó el resultado funcional.

## Cierre

El merge de un Pull Request no cierra automáticamente una User Story. Una HU puede requerir varios Pull Requests y varios módulos. Solo después de completar integración, evidencia, DoD y aceptación, el Product Owner o Scrum Master autorizado cierra la HU; entonces el workflow nativo `Item closed → Done` actualiza el Project.

Un Enabler se cierra después de demostrar sus criterios y evidencia técnica. Un Bug solo se cierra cuando la corrección completa y sus pruebas de regresión han sido verificadas.
