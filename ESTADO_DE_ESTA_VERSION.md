# Semana 2 — CRUD y préstamos activos

Implementado y verificado por HTTP el 24/11/2026. `STAGE=2`.
Responsable: Bryan Alessandro Peralta Gutierrez.

Disponible: catálogo, búsqueda, acceso, CRUD con permisos, solicitudes,
aprobación/rechazo, entrega y préstamo activo. Mis préstamos muestra solicitudes,
fechas, préstamos activos y vencimientos. Cada aprobación se ejecuta en una
transacción y SQLite impide dos préstamos activos de un mismo ejemplar.

Pendiente para Semana 3: registrar devoluciones, restablecer disponibilidad,
verificar historial de devoluciones y preparar release/1.0.0 y v1.0.0.

Verificación: 46 pruebas HTTP aprobadas, 0 fallos; cuatro archivos PHP y JavaScript
pasan sintaxis. La revisión visual de esta versión sigue pendiente por bloqueo del
navegador de pruebas. Las capturas de Semana 1 son históricas.

Los tres cambios se proponen en PR encadenados: limpieza, CRUD y préstamos.
La publicación de una rama no equivale a integración en develop ni a aprobación docente.
