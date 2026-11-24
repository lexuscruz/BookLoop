# Entrega 2 — BookLoop

Responsable único: Bryan Alessandro Peralta Gutierrez.
Revisión: 26/11/2026. Implementación y pruebas: 24/11/2026.
Repositorio: https://github.com/lexuscruz/BookLoop (privado).
Demo local: http://127.0.0.1:8000. Rama propuesta: `feature/loan-requests`.

## Alcance implementado

- CRUD de libros y ejemplares con permisos y bajas lógicas.
- Solicitud → aprobación/rechazo → entrega → préstamo activo.
- SQLite conserva datos; disponibilidad y vencimientos calculados con datos locales.
- CSRF, sesiones, consultas preparadas y autorización en servidor.
- Tailwind por CDN para la demo; código con formato legible y sin instalación npm.

## Instalación y modelo

Seguir README: PHP 8.2+ con PDO_SQLite, `php scripts/init.php` y
`php -S 127.0.0.1:8000 -t public`. Conservar la carpeta storage al actualizar.
No reiniciar ni reemplazar una base existente. Tailwind necesita internet.
Esquema y semilla en database; relaciones en MODELO_DATOS.md.

## Pruebas y evidencia

46 pruebas HTTP aprobadas, 0 fallos el 24/11. Ver
[evidencia de préstamos](../evidencias/semana2-prestamos.md), con matriz manual pendiente.
Incluye 17 casos CRUD, errores, permisos y persistencia tras reiniciar PHP.
PHP y JavaScript pasan sintaxis. La comprobación visual sigue pendiente.

## Git y pendientes de aceptación

PR encadenados por alcance: limpieza → CRUD → préstamos. Ver ../GITHUB.md.
Consultar sus enlaces y estado real en GitHub. Publicar los PR no equivale a que
estén revisados e integrados; la revisión 2 pide dos PR adicionales integrados a develop.
Faltan revisión/integración, ejecutar cinco casos manuales (dos negativos) y demo docente.

Open Library es opcional y no se integra: catálogo y disponibilidad propios funcionan
sin una API externa de libros. Devolución, historial final y release quedan para Semana 3.
