# Préstamos — 24/11/2026

Rama: `feature/loan-requests`, dependiente de `feature/catalog-crud`.
Comando: `python tests/integration.py --php php`.
Entorno: PHP 8.4.27, PDO_SQLite, Python 3.12, SQLite temporal.
Resultado: **46 aprobadas, 0 fallos**. PHP y JavaScript pasan sintaxis.

| Grupo | Casos | Resultado |
| --- | --- | --- |
| Catálogo, acceso y CSRF | T01–T06 | 6 aprobados |
| CRUD y permisos de fichas/ejemplares | C01–C17 | 17 aprobados |
| Solicitud, aprobación, fechas y disponibilidad | T07–T16 | 10 aprobados |
| Rechazo y permisos | L01–L05 | 5 aprobados |
| Fechas futuras e invertidas | L06–L07 | 2 aprobados |
| Aprobaciones competidoras y estado SQLite | L08–L10 | 3 aprobados |
| Inicializador idempotente y reinicio de PHP | L11–L12 | 2 aprobados |
| Devolución aún no habilitada | S2-01 | 1 aprobado |

Dos clientes envían aprobaciones competidoras; solo una responde 200 y la otra 409.
Se comprueba que hay un préstamo activo y que la otra solicitud queda rechazada.
El servidor de pruebas PHP tiene un solo trabajador: esto verifica conflictos de
negocio, no carga real multiproceso. La transacción `BEGIN IMMEDIATE` y el índice
parcial `one_active_loan` protegen también el estado persistido.

Se detiene y reinicia PHP con la misma SQLite y se comprueba que el ejemplar sigue
prestado. Repetir el inicializador tampoco borra los préstamos.

## Verificación manual pendiente para el 26/11

| Caso | Pasos | Resultado esperado | Estado |
| --- | --- | --- | --- |
| M01 | Lector solicita ejemplar disponible; recarga Mis préstamos | Solicitud pendiente conservada | Pendiente |
| M02 | Prestador aprueba y registra entrega/fecha prevista | Préstamo activo y ejemplar prestado | Pendiente |
| M03 | Lector repite la solicitud pendiente | Error de duplicado | Pendiente |
| M04 | Prestador intenta fecha futura o devolución prevista anterior | Error; solicitud sigue pendiente | Pendiente |
| M05 | Prestador rechaza otra solicitud | Rechazada; sin préstamo nuevo | Pendiente |
| M06 | Otro estudiante abre Mis préstamos | Solo su actividad | Pendiente |

Chromium no pudo iniciarse por restricciones de sockets del entorno. No se presentan
pruebas visuales ni manuales como realizadas. Pendientes revisión e integración de PR,
demo en la computadora de Bryan y aprobación docente. Las devoluciones son Semana 3.
