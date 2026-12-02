# Verificación de Semana 3

Ejecutar desde la raíz: `python tests/integration.py --php php`.
Resultado local: **65 aprobadas, 0 fallos** con PHP 8.4.28 y SQLite temporal.
Salida completa: [semana3-pruebas-http.txt](evidencias/semana3-pruebas-http.txt).
Matriz con resultado esperado, obtenido y evidencia: [MATRIZ_PRUEBAS_FINAL.md](MATRIZ_PRUEBAS_FINAL.md).

| Grupo | Casos | Cantidad |
| --- | --- | --- |
| Búsqueda, acceso, CSRF y registro | T01–T06 | 6 |
| CRUD, persistencia y propiedad | C01–C17 | 17 |
| Solicitudes, aprobación, fechas y bloqueos | T07–T16 | 10 |
| Rechazo, privacidad, fechas, competidores y reinicio | L01–L12 | 12 |
| Devoluciones, historial, nuevo préstamo y salida | R01–R20 | 20 |

Los negativos incluyen permisos insuficientes, duplicados, fechas inválidas,
fechas futuras/anteriores a la entrega y devolución repetida. La suite utiliza
la API real, sesiones/cookies y SQLite; no simula las escrituras de negocio.
Se reinicia PHP con la misma base para verificar persistencia. Los dos clientes
de aprobación compiten sobre un servidor de un trabajador, no bajo carga multiproceso.

PHP lint (cuatro archivos), `node --check public/assets/app.js` y
`git diff --check` también pasan. El workflow .github/workflows/verify.yml reproduce
los controles en GitHub; consultar el resultado de su ejecución, no asumirlo.

## Comprobación visual/manual pendiente

El navegador remoto no pudo acceder al servidor local. No se afirma prueba visual,
responsive o manual de esta versión. Ejecutar estos casos antes de exponer y registrar
resultado real y captura sin contraseñas:

| Caso | Pasos | Resultado esperado | Estado |
| --- | --- | --- | --- |
| M01 | Crear ficha y ejemplar, editar y recargar | Valores conservados | Pendiente |
| M02 | Lector solicita; prestador aprueba con fechas | Activo; ejemplar prestado | Pendiente |
| M03 | Repetir solicitud pendiente | Error de duplicado | Pendiente |
| M04 | Aprobar entrega futura | Error; no crea préstamo | Pendiente |
| M05 | Prestador registra devolución válida | Historial y disponibilidad recuperada | Pendiente |
| M06 | Lector intenta confirmar devolución | Sin botón; API devuelve 403 | Pendiente |
| M07 | Repetir devolución | Error; historial no se duplica | Pendiente |
| M08 | Volver a solicitar la copia devuelta | Nuevo préstamo posible | Pendiente |
| M09 | Catálogo, detalle, panel y modal a 390 px | Sin desbordamiento y controles utilizables | Pendiente |

El conjunto incluye al menos ocho casos y tres negativos para la revisión final.
Las evidencias semana1-* y semana2-* son registros históricos y se conservan con sus fechas.
