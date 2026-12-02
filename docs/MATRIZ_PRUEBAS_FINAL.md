# Matriz de pruebas funcionales — BookLoop

Responsable del proyecto: Bryan Alessandro Peralta Gutierrez.
Consolidación de evidencia: 02/12/2026.
Tipo: pruebas automatizadas por HTTP contra PHP y SQLite temporal.
Ejecución local registrada: 01/12/2026, PHP 8.4.28, Python 3.12, PDO_SQLite.
Resultado total: **65 aprobadas, 0 fallos**.

Las filas siguientes consolidan casos de la suite publicada y su salida real.
No son pruebas visuales ni se atribuyen a una ejecución manual de Bryan.
El cliente de pruebas verifica códigos HTTP y valores persistidos mediante aserciones.

Evidencias reproducibles:

- [Código de las aserciones](../tests/integration.py).
- [Salida completa de los 65 casos](evidencias/semana3-pruebas-http.txt).
- [Alcance y límites](evidencias/semana3-verificacion.md).
- [CI de release aprobado](https://github.com/lexuscruz/BookLoop/actions/runs/46799189472).
- Comando: `python tests/integration.py --php php`.

## Resultados obtenidos

| ID | Acción | Resultado esperado | Resultado obtenido | Evidencia | Estado |
| --- | --- | --- | --- | --- | --- |
| T01 | Buscar principito en catálogo | Una coincidencia desde SQLite | La respuesta contiene una ficha coincidente | Salida PASS T01; aserción de cantidad | Aprobado |
| T02 | Buscar texto sin coincidencias | Lista vacía | Lista de libros vacía | PASS T02 | Aprobado |
| T03 | Iniciar sesión con contraseña incorrecta | Rechazo HTTP 401 | El cliente comprueba HTTP 401 | PASS T03 | Aprobado, negativo |
| T04 | Enviar escritura sin token CSRF | Rechazo HTTP 403 | El cliente comprueba HTTP 403 | PASS T04 | Aprobado, negativo |
| C03 | Otro estudiante intenta editar una ficha ajena | Rechazo HTTP 403 | El cliente comprueba HTTP 403 | PASS C03 | Aprobado, negativo |
| C05 | Consultar una ficha editada con un cliente HTTP nuevo | Título actualizado desde SQLite | El nuevo cliente recibe CRUD updated | PASS C05 | Aprobado |
| C09 | Consultar condición editada de ejemplar | Valor Usado persistido | La API devuelve Usado | PASS C09 | Aprobado |
| T08 | Leer una solicitud creada | Misma solicitud en el panel | Coincide el identificador guardado | PASS T08 | Aprobado |
| T09 | Duplicar solicitud pendiente | Conflicto HTTP 409 | El cliente comprueba HTTP 409 | PASS T09 | Aprobado, negativo |
| T10 | Solicitante intenta aprobar su propia solicitud | Rechazo HTTP 403 | El cliente comprueba HTTP 403 | PASS T10 | Aprobado, negativo |
| T12 | Dueño aprueba con fechas válidas | Operación HTTP 200 | Aprobación aceptada | PASS T12 y T13 | Aprobado |
| T13 | Consultar ejemplar tras aprobación | Estado loaned | La API devuelve loaned | PASS T13 | Aprobado |
| T16 | Administrador retira libro con préstamo activo | Conflicto HTTP 409 | El cliente comprueba HTTP 409 | PASS T16 | Aprobado, negativo |
| L05 | Estudiante ajeno consulta su panel | No ver actividad de otros | requests y loans vacíos | PASS L05 | Aprobado |
| L08 | Dos clientes intentan aprobaciones competidoras | Una aceptación y un conflicto | Una respuesta 200 y otra 409 | PASS L08; aserciones de respuesta | Aprobado |
| L09 | Consultar SQLite después de los competidores | Un préstamo activo para la copia | count(*) es 1 | PASS L09 | Aprobado |
| L12 | Reiniciar PHP y volver a consultar | Conservar el ejemplar prestado | La API sigue devolviendo loaned | PASS L12 | Aprobado |
| R02 | Solicitante intenta confirmar devolución | Rechazo HTTP 403 | El cliente comprueba HTTP 403 | PASS R02 | Aprobado, negativo |
| R05 | Devolver con fecha futura | Rechazo HTTP 422 | El cliente comprueba HTTP 422 | PASS R05 | Aprobado, negativo |
| R06 | Devolver con fecha anterior a la entrega | Rechazo HTTP 422 | El cliente comprueba HTTP 422 | PASS R06 | Aprobado, negativo |
| R08 | Dueño confirma devolución válida | Operación HTTP 200 | Devolución aceptada | PASS R08 | Aprobado |
| R09 | Consultar disponibilidad después de devolver | Estado available | La API devuelve available | PASS R09 | Aprobado |
| R10 | Consultar historial del solicitante | Fecha real de devolución conservada | returned_at coincide con la fecha enviada | PASS R10 | Aprobado |
| R11 | Repetir la devolución de un préstamo cerrado | Conflicto HTTP 409 | El cliente comprueba HTTP 409 | PASS R11 | Aprobado, negativo |
| R12 | Solicitar y aprobar otra vez la copia devuelta | Nuevo préstamo aceptado | Aprobación HTTP 200 | PASS R12 | Aprobado |
| R14 | Consultar historial de esa copia | Dos préstamos conservados | Se recuperan dos préstamos | PASS R14 | Aprobado |
| R17 | Archivar copia devuelta y consultar historial | Conservar préstamos anteriores | Permanecen los dos préstamos | PASS R17 | Aprobado |
| R20 | Acceder al panel después de salir | Rechazo HTTP 401 | El cliente comprueba HTTP 401 | PASS R20 | Aprobado, negativo |

La suite completa también cubre los casos no desglosados aquí. Cada ID de esta
matriz existe en el código y aparece como PASS en el registro enlazado.
Las aprobaciones competidoras se procesan con un servidor PHP de un trabajador;
no se presentan como prueba de carga multiproceso.

## Incidencias y correcciones verificables

| Incidencia u observación | Cambio aplicado | Evidencia |
| --- | --- | --- |
| Código fuente comprimido y difícil de explicar | Sangría, bloques y consultas SQL legibles | PR #2 y commit 4d61db3 del PR #5 |
| Instalación/compilación Tailwind innecesaria para la demo | CDN para desarrollo; retirada del flujo npm de ejecución | PR #2; README |
| Operación de devolución todavía ausente en Semana 2 | Fecha real y disponibilidad se actualizan juntas | PR #5; R08–R10 |
| Faltaba comprobar errores de devolución | Casos de permisos, fechas y repetición | PR #5; R01–R07 y R11 |
| Evidencia dispersa sin tabla esperado/obtenido | Consolidación de esta matriz y plantilla de entrega | Documento actual |
| No se pudo abrir la demo en el navegador remoto | Sigue pendiente el ensayo en el equipo de entrega | PRUEBAS.md, matriz manual |

## Evidencia manual pendiente

La matriz de [PRUEBAS.md](PRUEBAS.md) contiene los pasos de escritorio/móvil y sus
estados pendientes. Hay que registrar resultados reales y capturas al ejecutarlos.
Los 65 resultados HTTP no acreditan diseño responsivo ni la demostración docente.
