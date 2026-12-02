# Entrega 1 — BookLoop

- Proyecto: 02 — préstamo e intercambio de libros entre estudiantes.
- Responsable único: Bryan Alessandro Peralta Gutierrez.
- Revisión docente prevista: 19 de noviembre de 2026 (25 puntos).
- Preparación inicial: 17/11/2026. Actualización y verificación: 18/11/2026.
- Repositorio privado: [https://github.com/lexuscruz/BookLoop](https://github.com/lexuscruz/BookLoop). El docente debe disponer de acceso para evaluar el código.
- Integración: `develop`. Rama de cierre: `feature/entrega-1-evidencias`.
- Ejecución de la demo: local, `http://127.0.0.1:8000`; no se requiere hosting público.

## Objetivo y alcance publicado

Presentar catálogo navegable, búsqueda por título, detalle, ficha de alta, registro y acceso. La aplicación usa PHP puro, JavaScript y SQLite/PDO, con Tailwind compilado y Google Fonts con fuente de sistema alternativa.

Edición/bajas, solicitudes, aprobación de préstamos y devoluciones corresponden a las próximas revisiones. Las tablas de esos procesos ya forman parte del modelo preliminar; sus flujos no se presentan como habilitados.

## Lista de entrega

| Requisito | Ubicación / estado |
| --- | --- |
| Problema, objetivo, alcance y ejecución | `README.md`, actualizado para Semana 1 |
| Historias con aceptación y backlog | `docs/HISTORIAS_USUARIO.md` (12 historias) y `docs/PLAN_SEMANAL.md` |
| Modelo preliminar | `docs/MODELO_DATOS.md` y `database/schema.sql` |
| Catálogo, detalle y alta | `public/assets/app.js`, `public/api.php`, `app/actions.php` |
| Búsqueda por título con datos locales | Verificación HTTP T01 y demostración en navegador |
| Capturas y comprobaciones | `docs/BOCETOS.md` y `docs/evidencias/semana1-verificacion.md` |
| Ramas `master`, `develop` y feature | Publicadas; la feature parte de `develop` |
| Primer PR revisado e integrado | [PR #1](https://github.com/lexuscruz/BookLoop/pull/1): revisión técnica y estado de integración consultables en GitHub |

## Instalación reproducible

Clonar el repositorio con una cuenta autorizada y abrir su carpeta. Con PHP 8.2+ y `pdo_sqlite` activos:

```powershell
php scripts/init.php
php -S 127.0.0.1:8000 -t public
```

Abrir `http://127.0.0.1:8000`. El inicializador genera SQLite fuera de `public/`, seis fichas y siete ejemplares semilla y cuentas sintéticas. Las claves aparecen únicamente en la terminal de la primera inicialización; no publicarlas ni capturarlas.

## Verificación y participación

El 18/11 se reejecutó `python tests/integration.py --php php`: **8 aprobadas, 0 fallos** en el código de este corte. Además pasaron **8 comprobaciones automatizadas de interfaz, 0 fallos**, con capturas de catálogo, detalle y alta, en escritorio y viewport móvil. El registro detalla entorno, casos, capturas y límites. Las operaciones de prueba usan bases aisladas; no se suben bases locales.

Responsabilidad: Bryan desarrolla y presenta el proyecto individual; Work proporciona apoyo técnico de edición y verificación. No se atribuyen contribuciones de terceros de LibraryFlow a BookLoop ni se inventa una aprobación externa. La revisión docente todavía está pendiente.

## Trazabilidad Git

- Código inicial: [`f677003`](https://github.com/lexuscruz/BookLoop/commit/f677003a9fe6eb3198b1a40e3e842edd8650e460).
- Cierre de evidencias: `feature/entrega-1-evidencias` → `develop`.
- La funcionalidad del catálogo ya estaba en el commit inicial. Este PR documenta y verifica la primera entrega; no reescribe su historial ni introduce artificialmente funciones que ya estaban publicadas.
- PR real: [PR #1](https://github.com/lexuscruz/BookLoop/pull/1). Consultar su conversación para la revisión técnica asistida y el resultado de merge; no corresponde a aprobación externa.

## Recorrido de demostración

Abrir catálogo → buscar `principito` → consultar detalle → mostrar alta protegida → acceder con una cuenta sintética → guardar una ficha válida → recargar y comprobar persistencia → mostrar un error validado. Explicar la consulta preparada PDO de búsqueda y localizar su código en GitHub.

El resultado técnico no equivale a acreditación docente. La revisión del 19/11 se realiza en la fecha del calendario.
