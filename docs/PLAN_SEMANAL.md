# Plan de avances semanales

Responsable único: Bryan Alessandro Peralta Gutierrez.
Repositorio: https://github.com/lexuscruz/BookLoop.
Estado de esta rama al 24/11/2026: Semana 2 (`STAGE=2`), propuesta para revisión.

| Revisión | Valor | Alcance | Estado |
| --- | --- | --- | --- |
| 19/11 | 25 | Catálogo, alta, acceso, historias y modelo | PR #1 integrado; evidencia histórica |
| 26/11 | 35 | CRUD, solicitudes, aprobación/rechazo y préstamo activo | Implementado; 46 pruebas HTTP aprobadas; PR pendientes de integrar |
| 03/12 | 40 | Devolución, historial y release | Pendiente de implementar |

| Historias | Estado técnico en esta rama | Aceptación |
| --- | --- | --- |
| HU-01, HU-02, HU-03, HU-12 | Base conservada | Evidencia de Semana 1 |
| HU-04, HU-05, HU-06 | CRUD y permisos implementados | Pruebas HTTP aprobadas; revisión manual/PR pendiente |
| HU-07, HU-08 | Solicitud y decisión con entrega implementadas | Pruebas HTTP aprobadas; revisión manual/PR pendiente |
| HU-09, HU-10, HU-11 | Pendientes para Semana 3 | No marcar como terminadas |

## Integración de los avances

Limpieza y formato, CRUD y préstamos se proponen en tres PR encadenados.
Revisar e integrar en ese orden; tras integrar cada dependencia, cambiar la base
del siguiente PR a develop y comprobar su diff. No fusionar directamente a master.
Esto permite preparar todo sin esperar a cada revisión; las dependencias deben
quedar integradas en develop para cumplir el flujo final de la guía.

Falta ejecutar y documentar cinco pruebas manuales, dos negativas, y presentar la
revisión del 26/11. La prueba visual automatizada fue bloqueada por el entorno.
Para el 03/12, implementar devoluciones/restaurar disponibilidad, verificar historial,
preparar release/1.0.0 hacia master, sincronizar develop y crear v1.0.0 tras aceptación.
