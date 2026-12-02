# Entrega final — BookLoop

**Proyecto:** 02 — BookLoop, préstamos de libros entre estudiantes.
**Equipo e integrantes:** proyecto individual de Bryan Alessandro Peralta Gutierrez.
**Revisión / fecha:** revisión final del 03/12/2026; documentación consolidada el 02/12/2026.
**Repositorio GitHub:** https://github.com/lexuscruz/BookLoop (privado; el docente necesita acceso).
**Rama de integración:** develop para funcionalidad; master para la versión estable por release.
**URL de demostración:** http://127.0.0.1:8000 en la computadora que ejecuta PHP.
**Publicación:** demostración local; no se ha desplegado BookLoop en Netlify mediante este trabajo.

## 1. Objetivo de esta entrega

Cerrar el MVP: catálogo persistente, CRUD, solicitudes, aprobación/rechazo, entrega,
devolución que libera el ejemplar, historial y protección de operaciones.
El sistema permite compartir libros físicos sin procesar cobros.

## 2. Funcionalidades implementadas

Responsable de todas las filas: Bryan Alessandro Peralta Gutierrez.
La columna Estado distingue implementación/integración de aprobación docente.

| Historia / alcance | Qué hace | Rama feature | PR y commit de referencia | Estado |
| --- | --- | --- | --- | --- |
| HU-01, HU-02, HU-03, HU-12 | Registro/acceso/salida, catálogo, búsqueda y alta de fichas | Base inicial; cierre en feature/entrega-1-evidencias | [PR #1](https://github.com/lexuscruz/BookLoop/pull/1); código inicial [f677003](https://github.com/lexuscruz/BookLoop/commit/f677003a9fe6eb3198b1a40e3e842edd8650e460) | Implementado; evidencia integrada |
| Formato y estilos | Código legible y Tailwind por CDN | feature/readable-code-cdn | [PR #2](https://github.com/lexuscruz/BookLoop/pull/2); [6ec0ba9](https://github.com/lexuscruz/BookLoop/commit/6ec0ba9e6b5c666e93865c3790e59ac42a64e614) | Integrado en develop |
| HU-04, HU-05, HU-06 | Gestión de copias, edición y baja lógica con permisos | feature/catalog-crud | [PR #3](https://github.com/lexuscruz/BookLoop/pull/3); [84065c9](https://github.com/lexuscruz/BookLoop/commit/84065c96a3de793e4079ee27ebc0d7dc0c44fff6) | Integrado en develop |
| HU-07, HU-08 | Solicitar, aprobar/rechazar y registrar entrega | feature/loan-requests | [PR #4](https://github.com/lexuscruz/BookLoop/pull/4); [5e2544b](https://github.com/lexuscruz/BookLoop/commit/5e2544bb6de1fa655c35aff1c27d8778b4851a99) | Integrado en develop |
| HU-09, HU-10, HU-11 | Devolver, consultar historial y verificar exclusión de préstamos simultáneos | feature/returns-history | [PR #5](https://github.com/lexuscruz/BookLoop/pull/5); [389db32](https://github.com/lexuscruz/BookLoop/commit/389db325fb54cfa6834fef2c3a8754cd0c72d7d9), [b6305a1](https://github.com/lexuscruz/BookLoop/commit/b6305a18ed930200a552859872d44454d48b135e) | Integrado en develop |
| Versión estable | Consolidación y documentación de 1.0.0 | release/1.0.0 | [PR #6](https://github.com/lexuscruz/BookLoop/pull/6) | Consultar integración y etiqueta en GitHub |

El catálogo inicial ya existía en f677003; el PR #1 documentó/verificó esa base.
No se atribuye su implementación original a un PR de documentación.
Historias completas y criterios: [HISTORIAS_USUARIO.md](../HISTORIAS_USUARIO.md).
Backlog versionado: [PLAN_SEMANAL.md](../PLAN_SEMANAL.md).

## 3. Instrucciones para ejecutar

Requisitos: PHP 8.2+ con PDO/pdo_sqlite, navegador moderno e internet para el diseño
Tailwind/Google Fonts. Python 3.10+ se requiere solo para pruebas. Sin frameworks,
Composer, npm ni variables secretas obligatorias.

Para una instalación nueva, con acceso autorizado al repositorio:

```powershell
git clone https://github.com/lexuscruz/BookLoop.git
Set-Location BookLoop
git switch develop
php -v
php -r "print_r(PDO::getAvailableDrivers());"
php scripts/init.php
php -S 127.0.0.1:8000 -t public
```

Para una instalación existente con el trabajo local guardado, actualizar develop
con `git fetch origin` y `git pull --ff-only origin develop`. El cierre estable se
consulta en master una vez integrado el release. Abrir http://127.0.0.1:8000.
No usar Live Server ni abrir index.html directamente.

En una base nueva se generan claves aleatorias para admin@bookloop.test,
prestador@bookloop.test y lector@bookloop.test. Guardarlas localmente; no incluirlas
en GitHub ni capturas. Repetir init conserva la base y no vuelve a mostrar claves.
BOOKLOOP_DB es opcional; el valor por defecto es storage/bookloop.sqlite.
Ver [README](../../README.md) y [GUIA_ENTREGA](../GUIA_ENTREGA.md) para Windows y demo aislada.

## 4. Modelo de datos y cambios en esta revisión

Entidades: users, books, copies, requests y loans; login_attempts es auxiliar.
Un libro es una ficha; cada ejemplar tiene dueño, condición y disponibilidad.
Aprobar crea loans y marca copies como loaned en una transacción. Devolver guarda
returned_at y devuelve copies a available. El índice parcial one_active_loan limita
un préstamo activo por ejemplar. Las bajas lógicas conservan relaciones e historial.

La revisión final usa las tablas existentes y no necesita migración destructiva.
Esquema: [schema.sql](../../database/schema.sql). Datos sintéticos: [seed.sql](../../database/seed.sql).
Relaciones, claves y seguridad: [MODELO_DATOS.md](../MODELO_DATOS.md).

## 5. Evidencia de pruebas

65 casos HTTP con SQLite temporal aprobados, 0 fallos. PHP 8.4.28 en la ejecución
local registrada, cuatro archivos PHP sin errores y JavaScript válido.

La [matriz de resultados](../MATRIZ_PRUEBAS_FINAL.md) contiene ID, acción, resultado
esperado, obtenido, evidencia y estado, con más de ocho casos y tres negativos.
La [salida completa](../evidencias/semana3-pruebas-http.txt) y el
[alcance de verificación](../evidencias/semana3-verificacion.md) permiten reproducirlos.

La [matriz manual](../PRUEBAS.md) sigue pendiente de ejecución visual en la
computadora de entrega. No se presenta una prueba automática como ensayo manual.

## 6. GitHub: commits, PR, backlog y release

La tabla del apartado 2 enlaza historias, ramas, commits y PR reales. PR #1–#5
integrados en develop. [PR #6 de release](https://github.com/lexuscruz/BookLoop/pull/6)
consolida la versión estable. El backlog es el documento versionado PLAN_SEMANAL.md.

[GitHub Actions](https://github.com/lexuscruz/BookLoop/actions) reproduce la suite.
Ejecución verificada del candidato anterior a esta consolidación:
[run 46799189472](https://github.com/lexuscruz/BookLoop/actions/runs/46799189472), aprobado.
Los nuevos commits tienen su propia ejecución; consultar su resultado en GitHub.

El cierre requiere release/1.0.0 → master, etiqueta v1.0.0 sobre master y
sincronización posterior a develop. Consultar [RELEASE.md](../RELEASE.md).
Las ramas de CRUD/préstamos se prepararon encadenadas antes de integrarse;
después sus PR se cambiaron a develop y fusionaron en orden. Esta preparación
difiere de crear cada feature después del merge anterior; no se reescribe el historial.

## 7. Problemas conocidos, pendientes y riesgos

- Verificación visual y móvil pendiente: el navegador remoto no pudo acceder al servidor local.
- Pendiente registrar el ensayo manual y presentar la demostración ante el docente.
- El profesor debe disponer de acceso al repositorio privado.
- El diseño por CDN requiere internet. El backend y SQLite se ejecutan localmente.
- Open Library se omite por ser opcional; disponibilidad y vencimientos se calculan con datos propios.
- La prueba de aprobaciones competidoras usa un solo trabajador PHP; no es una prueba de carga multiproceso.
- El cierre técnico del repositorio no acredita aprobación docente ni evidencia en fechas anteriores.

## 8. Participación por integrante

Bryan es el responsable único del proyecto. La tabla del apartado 2 asigna sus
funcionalidades y enlaza sus commits/PR; el apartado 5 identifica sus evidencias.
La verificación asistida no se presenta como revisión independiente de un compañero.
No se atribuye a otros integrantes de LibraryFlow participación en BookLoop.

## 9. Guion de demostración

[DEMO.md](../DEMO.md) organiza un recorrido de nueve minutos. Mostrar catálogo,
alta/edición, solicitud, error validado, aprobación, devolución, historial,
persistencia y GitHub. Usar dos ventanas con sesiones separadas y datos sintéticos.
[GUIA_ENTREGA.md](../GUIA_ENTREGA.md) contiene preguntas y archivos que Bryan puede explicar.
