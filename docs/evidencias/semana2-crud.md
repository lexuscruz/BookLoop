# CRUD — 24/11/2026

Rama: `feature/catalog-crud`. Depende de la limpieza en `feature/readable-code-cdn`.
Prueba ejecutada: `python tests/integration.py --php php`, PHP 8.4.27, SQLite temporal.
Resultado: **25 aprobadas, 0 fallos**. JavaScript y PHP pasan comprobación de sintaxis.

| Casos | Resultado |
| --- | --- |
| Base: búsqueda, acceso, CSRF, duplicados y préstamo deshabilitado | 8 aprobados |
| C01–C05: alta, duplicado, permiso y edición persistente del libro | 5 aprobados |
| C06–C09: permiso, condición inválida y edición persistente del ejemplar | 4 aprobados |
| C10–C12: baja del ejemplar por su dueño y ocultamiento | 3 aprobados |
| C13–C17: baja del libro por admin, exclusión y recursos inexistentes | 5 aprobados |

Las comprobaciones consultan la API real y una base aislada. Una lectura con cliente
nuevo verifica que el cambio no depende del estado de la interfaz. Las bajas conservan
filas para no destruir el historial. No se modifica ninguna base de Bryan.

## Guion de comprobación manual pendiente

1. Como prestador, crear una ficha y agregar un ejemplar.
2. Editar título y estado físico; recargar y comprobar los valores.
3. Como lector, verificar que no aparecen controles de edición del prestador.
4. Como prestador, retirar el ejemplar y comprobar que desaparece del detalle.
5. Como administrador, retirar la ficha y comprobar que desaparece del catálogo.

Chromium no pudo arrancar por restricciones del entorno. Estos pasos no se presentan
como ejecutados. Quedan pendientes revisión del PR e integración.
