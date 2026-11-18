# Plan de avances semanales

Responsable único: Bryan Alessandro Peralta Gutierrez. Repositorio: https://github.com/lexuscruz/BookLoop.

El repositorio contiene una sola aplicación que evoluciona. Estado actual: Semana 1 (`STAGE=1`). Las versiones preparadas fuera de este repositorio no se presentan como funcionalidad ya incorporada ni como trabajo en fechas futuras.

| Revisión | Valor | Alcance | Estado actual |
| --- | --- | --- | --- |
| 19/11/2026 | 25 | Catálogo, detalle, alta, acceso, búsqueda local, modelo e historias | Código publicado; cierre de evidencias mediante `feature/entrega-1-evidencias` |
| 26/11/2026 | 35 | CRUD de libros/ejemplares y solicitud → aprobación → préstamo activo | Pendiente; dos PR separados: `feature/catalog-crud` y `feature/loan-requests` |
| 03/12/2026 | 40 | Devolución, historial, exclusividad, pruebas y release | Pendiente; `feature/returns-history` y `release/1.0.0` |

## Backlog versionado

| Historias | Prioridad | Estado en `STAGE=1` | Revisión objetivo |
| --- | --- | --- | --- |
| HU-01, HU-02, HU-03, HU-12 | Must | Habilitadas; verificación técnica de Semana 1 documentada | 1 |
| HU-04 | Must | Alta de ejemplares habilitada; edición/baja pendientes | 2 |
| HU-05, HU-06, HU-07, HU-08 | Must | Pendientes de incorporar | 2 |
| HU-09, HU-10, HU-11 | Must | Pendientes de incorporar | 3 |

## Evidencias y trazabilidad

- Semana 1: código base `f677003`, historias, modelo, capturas y prueba HTTP de 8 casos. El primer PR agrega correcciones documentales y verificaciones reales; no se atribuye la creación original del catálogo a ese PR ni se reescribe el historial.
- Semana 2: dos PR nuevos integrados a `develop`, separados por funcionalidad; persistencia, permisos y cinco pruebas manuales documentadas, dos negativas.
- Semana 3: ocho pruebas funcionales, tres negativas; estabilización, `release/1.0.0` → `master`, reintegración a `develop`, etiqueta `v1.0.0` y demo de 8–10 minutos.

Cada feature nace de `develop` actualizada y vuelve por PR. Trabajando solo, registrar la autorrevisión técnica; no inventar un aprobador externo. Conservar `storage/` local al actualizar y excluirla de Git.

Las fechas del calendario son fechas de revisión docente; no acreditan revisiones ya realizadas. Registrar solo cambios, pruebas y merges que efectivamente ocurran.
