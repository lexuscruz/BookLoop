# Plan de avances semanales

Preparación realizada el 17 de noviembre de 2026. Se incluyen tres cortes ejecutables del código, preparados hoy; no son evidencia de trabajo realizado en fechas futuras. Cada semana debe registrar revisión, cambios, pruebas y participación reales. El backlog versionado satisface la alternativa permitida a GitHub Issues.

| Fecha | Valor | Corte | Demostrar | Ramas propuestas |
| --- | --- | --- | --- | --- |
| 19/11/2026 | 25 | semana_1 | Catálogo, ficha, alta, autenticación, búsqueda local, modelo y 12 historias | feature/catalog-foundation |
| 26/11/2026 | 35 | semana_2 | CRUD, permisos y solicitud → aprobación → préstamo activo | feature/catalog-crud; feature/loan-requests |
| 03/12/2026 | 40 | semana_3 | Devolución, historial, exclusividad, seguridad, pruebas y release | feature/returns-history; release/1.0.0 |

Las versiones comparten esquema y conservan storage al actualizarlas. No mezclar sus carpetas ni ejecutar init sobre una base de evaluación que se quiera reiniciar. Copiar código nuevo al mismo checkout conservando storage; init es idempotente. No subir tres aplicaciones dentro de GitHub: publicar un único proyecto que evolucione.

## Backlog

| Historias | Prioridad | Estado del código completo | Revisión objetivo |
| --- | --- | --- | --- |
| HU-01,02,03,12 | Must | Implementado; aprobación remota pendiente | 1 |
| HU-04,05,06,07,08 | Must | Implementado; aprobación remota pendiente | 2 |
| HU-09,10,11 | Must | Implementado; aprobación remota pendiente | 3 |

## Evidencias pendientes de ejecución en cada fecha

1. Semana 1: confirmar integrantes y responsabilidades; URL del nuevo repo; master/develop; feature; PR revisado por otra persona cuando corresponda e integrado; capturas del equipo ejecutando.
2. Semana 2: dos PR adicionales separados por funcionalidad; cinco pruebas manuales, dos negativas; evidencia de persistencia y autorización; backlog actualizado.
3. Semana 3: ocho pruebas, tres negativas; verificación móvil y escritorio; correcciones finales; release/1.0.0 → master; sincronización develop; tag v1.0.0; demostración de 8–10 minutos.

## Responsabilidades

Responsable identificado: Bryan Alessandro Peralta Gutierrez. Los demás integrantes de este proyecto no han sido confirmados; no se trasladó automáticamente el equipo de LibraryFlow. Asignar tareas reales y registrar autor/commit/PR, sin inventar participación.
