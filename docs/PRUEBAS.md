# Pruebas de Semana 2

Ejecución del 24/11/2026: **46 aprobadas, 0 fallos**, con PHP 8.4.27 y SQLite temporal.
Ejecutar `python tests/integration.py --php php` desde la raíz.
Ver [resultados y matriz manual](evidencias/semana2-prestamos.md).
Las pruebas cubren el alcance de esta rama; las devoluciones siguen pendientes.
La verificación visual de Semana 2 no se pudo ejecutar por bloqueo de Chromium.

El siguiente registro conserva los resultados históricos de Semana 1; sus capturas
no prueban los cambios actuales.

---

# Pruebas del corte publicado — Semana 1

Versión: `STAGE=1`; código funcional base `f677003`. Última ejecución HTTP: 18/11/2026, con PHP 8.4.24, Python 3.12 y SQLite/PDO en Work. **8 casos aprobados, 0 fallos.** La salida coincide con `evidencias/pruebas-http.txt`.

```powershell
python tests/integration.py --php php
```

La suite inicia un servidor y una base SQLite temporales; los elimina al finalizar. Las claves sintéticas generadas durante la inicialización permanecen en memoria y no se incluyen en evidencias.

| ID | Comprobación ejecutada | Resultado |
| --- | --- | --- |
| T01 | Buscar por título sobre el catálogo persistido | PASS |
| T02 | Búsqueda sin coincidencias | PASS |
| T03 | Rechazo de credenciales incorrectas | PASS |
| T04 | Rechazo de POST sin CSRF | PASS |
| T05 | Rechazo de escritura anónima | PASS |
| T06 | Rechazo de registro con correo duplicado | PASS |
| S1-01 | Alta de una ficha de libro | PASS |
| S1-02 | API de préstamos aún no habilitada devuelve 404 | PASS |

S1-02 verifica el límite de esta etapa; no demuestra un préstamo funcional. No se atribuyen a Semana 1 las 34 comprobaciones de una versión completa preparada anteriormente. Los flujos de edición/bajas, solicitud, aprobación, préstamo y devolución deben verificarse cuando se incorporen.

## Evidencia funcional y visual

Se ejecutaron además **8 comprobaciones de interfaz, 0 fallos**, en Chromium, con catálogo, búsqueda, detalle, alta, acceso, errores y salida. Se verificaron catálogo, detalle y formulario a 390 px de ancho y las vistas de escritorio a 1440 px. Consultar [el registro de verificación](evidencias/semana1-verificacion.md) y [la salida de interfaz](evidencias/semana1-pruebas-interfaz.txt). Las capturas existentes `catalogo.jpg` y `detalle.jpg` corresponden a la preparación del 17/11. Cualquier nueva captura debe identificarse con su fecha y pantalla, sin credenciales ni datos personales reales.

Las comprobaciones con navegador automatizado se identifican como tales; no se presentan como pruebas manuales realizadas por Bryan ni como aprobación docente. Los ocho casos manuales previos reportados por Bryan no tienen todavía una matriz individual de pasos y resultados publicada.

## Matriz para la demostración de Semana 1

| Caso | Acción | Resultado esperado |
| --- | --- | --- |
| M01 | Abrir el catálogo | Libros y disponibilidad desde SQLite |
| M02 | Buscar `principito` y abrir su ficha | Una coincidencia y detalle con ejemplares |
| M03 | Buscar `zzzzzzzz` | Mensaje explícito sin resultados |
| M04 | Abrir alta sin sesión | Solicitud de inicio de sesión |
| M05 | Registrar una cuenta sintética y recargar | Sesión conservada |
| M06 | Intentar alta vacía y después alta válida | Campos obligatorios; ficha guardada y visible tras recargar |
| M07 | Repetir título y autor | Error comprensible y sin duplicado |
| M08 | Salir e intentar alta otra vez | Operación protegida |

## Pendientes de revisiones posteriores

Para Semana 2, documentar al menos cinco pruebas manuales (dos negativas) sobre el CRUD y el flujo de préstamo incorporados. Para la revisión final, completar ocho casos funcionales (tres negativos), exclusividad de préstamos, devolución e historial, además de la demostración docente y el release.

La revisión responsive con navegador no sustituye una comprobación en un teléfono físico. El servidor PHP integrado se usa solo para la demostración académica.

