# Automatizaciones informativas del backlog

Este directorio contiene un auditor de solo lectura para comprobar estructura, calidad y métricas del Product Backlog central de Nexus Battles VI. La primera versión no aplica enforcement, no comenta Issues y no escribe campos del Project.

## Subcomandos

```text
validate  Revisa la estructura textual de User Stories y Enablers.
quality   Revisa relaciones, campos, DoR, tipos y reglas de calidad.
metrics   Calcula métricas agregadas y registra exclusiones.
```

El programa utiliza exclusivamente la biblioteca estándar de Python.

## Modos de ejecución

### Fixture

`--fixture RUTA` lee un snapshot sintético y sanitizado. No usa red ni requiere credenciales. Es el modo empleado por las pruebas.

```powershell
python -B .github/scripts/backlog_audit.py validate `
  --fixture .github/scripts/tests/fixtures/project-snapshot.json `
  --output-dir "$env:TEMP\nexus-backlog-validate" `
  --report-only
```

### Live

`--live` consulta Issues, tipos, relaciones y valores del Project con paginación. Requiere `--org`, `--repo`, `--project-number` y una credencial de solo lectura disponible como `GH_TOKEN` o `GITHUB_TOKEN`. El valor nunca se imprime ni se almacena en los reportes.

La metadata y las definiciones del Project se consultan por separado. Los items se recuperan en páginas de 25 y hasta 50 valores de campo por item; una conexión incompleta queda como `field_not_returned`. El comando `metrics` omite los bodies mediante una directiva GraphQL, mientras `validate` y `quality` los conservan porque sus controles textuales los requieren.

Para diagnóstico seguro puede habilitarse `NEXUS_AUDIT_PROGRESS=1`. El progreso se escribe únicamente en `stderr` con categorías y conteos acumulados; no incluye títulos, bodies, valores de campos, tokens ni URLs.

```powershell
python -B .github/scripts/backlog_audit.py quality `
  --live `
  --org Nexus-Battle-VI `
  --repo Nexus-Battle-VI/Nexus-Battle-Management `
  --project-number 1 `
  --output-dir "$env:TEMP\nexus-backlog-quality" `
  --report-only
```

## Inputs comunes

- `--org`: organización propietaria del Project.
- `--repo`: repositorio Management, con o sin propietario.
- `--project-number`: número del Project V2.
- `--output-dir`: carpeta de salida.
- `--report-only`: declara que los hallazgos son informativos y no bloquean por calidad.

Debe elegirse exactamente uno entre `--live` y `--fixture`.

## Outputs

Cada subcomando genera un resumen Markdown, un reporte JSON y un CSV:

```text
validate-summary.md / validate-report.json / validate-report.csv
quality-summary.md  / quality-report.json  / quality-report.csv
metrics-summary.md  / metrics-report.json  / metrics-report.csv
```

Los archivos incluyen números de Issue, tipos, check IDs, campos faltantes, severidades, totales y métricas agregadas. No incluyen bodies, comentarios completos, correos, nombres personales innecesarios, datos del respaldo ni credenciales.

## Métricas

- Product Velocity: suma de Story Points de User Stories en Done por Team y Sprint.
- Enablement Completed: suma de Story Points de Enablers en Done por Team y Sprint.
- Completed Delivery Load: suma de las dos métricas anteriores.

Tasks, Bugs, trabajo parcial y elementos sin Team, Sprint o Story Points válidos quedan fuera y se reportan con su razón.

## Credenciales futuras

Los workflows están preparados para una GitHub App de alcance mínimo y solo lectura. Antes de habilitarla deberán aprobarse y configurarse:

- Secret `NEXUS_PROJECT_APP_PRIVATE_KEY`.
- Variables `NEXUS_PROJECT_APP_CLIENT_ID`, `NEXUS_PROJECT_NUMBER`, `NEXUS_ORG` y `NEXUS_MANAGEMENT_REPOSITORY`.

La App requerirá únicamente los permisos de lectura que se confirmen para Metadata, Contents, Issues, Organization Projects e Issue Types/Issue Fields. No se debe usar un PAT personal ni almacenar claves en archivos versionados.

## Pruebas locales

```powershell
python -B -m unittest discover -s .github/scripts/tests -p "test_*.py" -v
```

Las pruebas cubren parser, validación, calidad, métricas, determinismo y controles estáticos de solo lectura.

### Estados de campos

El auditor conserva la procedencia `project` o `issue_field` y distingue `field_unavailable`, `field_not_returned`, `field_empty` y `field_present`. Una respuesta incompleta nunca se interpreta como campo vacío; `0` es un valor presente. Si ambas fuentes exponen el mismo nombre, el Issue Field organizacional prevalece de forma determinista y el conflicto queda registrado en el snapshot interno, no en los artifacts.

## Política report-only

Los hallazgos de calidad producen reportes y salida exitosa. Solo deben fallar autenticación inválida, error de API, configuración requerida ausente, JSON inválido, excepción no controlada, violación de solo lectura o pruebas fallidas.

## Limitaciones

- La actividad concurrente puede cambiar conteos entre páginas; el auditor deduplica por número y no presupone un total fijo.
- La disponibilidad de Issue Fields y relaciones depende de los permisos y del esquema vigente de GitHub API.
- No se calcula ni escribe WSJF.
- No se asignan Sprint, Release Slice, Status ni otros campos.
- Los workflows no tienen triggers automáticos en esta primera versión.

## Habilitación posterior

La creación e instalación de la GitHub App, sus permisos, secrets y variables corresponde a un lote separado. Después de configurarlos se ejecutará cada workflow manualmente con datos controlados, se revisarán falsos positivos y solo entonces se evaluará cualquier automatización adicional.
