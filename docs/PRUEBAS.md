> Este documento incluye el plan de verificación del producto completo. Para el resultado ejecutado **sobre este corte**, consulta `evidencias/pruebas-http.txt`. Las funciones de etapas posteriores no se incluyen en esta versión.

# Pruebas y evidencias

Ejecutadas el 17/11/2026 con PHP 8.4.27, Python 3.12 y SQLite PDO. 34 comprobaciones HTTP pasaron; 0 fallaron. Ver salida sin modificar en evidencias/pruebas-http.txt. Cada ejecución utiliza base temporal independiente y cuentas sintéticas con claves aleatorias. No se presentan pruebas automatizadas como capturas de una revisión docente.

| ID | Caso | Resultado obtenido | Estado |
| --- | --- | --- | --- |
| T01 | Search by title uses persisted catalog | Aserción HTTP/SQLite cumplida | PASS |
| T02 | Empty search results | Aserción HTTP/SQLite cumplida | PASS |
| T03 | Invalid credentials rejected | Aserción HTTP/SQLite cumplida | PASS |
| T04 | Missing CSRF rejected | Aserción HTTP/SQLite cumplida | PASS |
| T05 | Anonymous mutation rejected | Aserción HTTP/SQLite cumplida | PASS |
| T06 | Duplicate registration rejected | Aserción HTTP/SQLite cumplida | PASS |
| T07 | Cannot request own copy | Aserción HTTP/SQLite cumplida | PASS |
| T08 | Request persists across reads | Aserción HTTP/SQLite cumplida | PASS |
| T09 | Duplicate pending request rejected | Aserción HTTP/SQLite cumplida | PASS |
| T10 | Borrower cannot approve | Aserción HTTP/SQLite cumplida | PASS |
| T11 | Invalid delivery date rejected | Aserción HTTP/SQLite cumplida | PASS |
| T12 | Approval creates active loan | Aserción HTTP/SQLite cumplida | PASS |
| T13 | Loaned copy unavailable | Aserción HTTP/SQLite cumplida | PASS |
| T14 | Cannot request loaned copy | Aserción HTTP/SQLite cumplida | PASS |
| T15 | Cannot archive active copy | Aserción HTTP/SQLite cumplida | PASS |
| T16 | Cannot archive book with active loan | Aserción HTTP/SQLite cumplida | PASS |
| T17 | Borrower cannot confirm return | Aserción HTTP/SQLite cumplida | PASS |
| T18 | Return restores availability | Aserción HTTP/SQLite cumplida | PASS |
| T19 | Returned date persists in history | Aserción HTTP/SQLite cumplida | PASS |
| T20 | Copy available after return | Aserción HTTP/SQLite cumplida | PASS |
| T21 | Double return rejected | Aserción HTTP/SQLite cumplida | PASS |
| T22 | Unauthorized metadata change rejected | Aserción HTTP/SQLite cumplida | PASS |
| T23 | Book edit persists | Aserción HTTP/SQLite cumplida | PASS |
| T24 | Copy edit persists | Aserción HTTP/SQLite cumplida | PASS |
| T25 | Copy archive works | Aserción HTTP/SQLite cumplida | PASS |
| T26 | Book archive removes it from catalog | Aserción HTTP/SQLite cumplida | PASS |
| T27 | Archived book inaccessible | Aserción HTTP/SQLite cumplida | PASS |
| T28 | Rejection without loan | Aserción HTTP/SQLite cumplida | PASS |
| T29 | Registration cannot elevate role | Aserción HTTP/SQLite cumplida | PASS |
| T30 | Competing approvals produce one active loan | Aserción HTTP/SQLite cumplida | PASS |
| T31 | Database active-loan uniqueness | Aserción HTTP/SQLite cumplida | PASS |
| T32 | Passwords stored as hashes | Aserción HTTP/SQLite cumplida | PASS |
| T33 | Logout invalidates session | Aserción HTTP/SQLite cumplida | PASS |
| T34 | Session gone after logout | Aserción HTTP/SQLite cumplida | PASS |

## Comprobación visual realizada

Catálogo, búsqueda “principito” y ficha con dos ejemplares disponibles observados en navegador de escritorio. Evidencias: catalogo.jpg y detalle.jpg. Se corrigió la prioridad del CSS personalizado para que anchos, etiquetas y checkbox respetaran las utilidades Tailwind.

## Matriz manual para ejecutar y registrar en cada revisión

Los resultados siguientes están pendientes de la demostración del equipo; no confundir con la suite automatizada anterior.

| Caso | Acción | Esperado | Evidencia/resultado manual |
| --- | --- | --- | --- |
| M01 | Buscar principito | Solo coincidencias | Pendiente en equipo |
| M02 | Buscar zzzzzzzz | Estado vacío | Pendiente en equipo |
| M03 | Crear libro/ejemplar y reiniciar navegador | Datos conservados | Pendiente en equipo |
| M04 | Solicitar y aprobar con otra cuenta | Préstamo activo y no disponible | Pendiente en equipo |
| M05 | Solicitar mismo ejemplar prestado | Rechazo del servidor | Pendiente en equipo |
| M06 | Intentar aprobación como solicitante | Acceso denegado | Pendiente en equipo |
| M07 | Registrar devolución | Historial y disponible | Pendiente en equipo |
| M08 | Repetir devolución / fecha anterior a entrega | Rechazo sin alterar datos | Pendiente en equipo |
| M09 | Pantalla 390 px y escritorio | Formularios legibles, sin desbordamiento | Móvil pendiente |
| M10 | Dos usuarios solicitan y aprueban casi a la vez | Solo un activo | Prueba de concurrencia multiproceso pendiente |

La prueba T30 envía solicitudes concurrentes desde dos sesiones, pero el servidor integrado de prueba usa un solo trabajador. Prueba transaccional y restricción única implementadas; no se afirma una prueba de carga ni validación multiproceso.

## Incidencias y límites

- Entorno de validación: PHP no estaba preinstalado; se preparó runtime temporal con PDO SQLite. No es una dependencia distribuida.
- Directorio de sesiones del runtime temporal inexistente: corregido en configuración de ese runtime. En instalación normal usar una ruta de sesiones escribible.
- CSS personalizado sobreescribía utilidades de ancho: se colocó en capa base y se revisó catálogo.
- Google Fonts requiere red para cargar la tipografía; los estilos compilados y las operaciones no requieren Internet.
- Falta registrar la prueba móvil y manual del equipo, revisiones de PR, hosting si se desea y release final.
