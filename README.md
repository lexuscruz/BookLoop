> **Rama de revisión: Semana 2 (`STAGE=2`).** CRUD de libros/ejemplares y flujo solicitud → aprobación/rechazo → préstamo activo. Consulta [el estado del corte](ESTADO_DE_ESTA_VERSION.md) y [la entrega del 19 de noviembre](docs/entregas/01_19_noviembre.md).

# BookLoop — Préstamos de libros entre estudiantes

Proyecto 02 · Aplicaciones de Internet 2026. Preparado para Bryan Alessandro Peralta Gutierrez.

Los libros de los estudiantes suelen quedar subutilizados. BookLoop permite encontrar ejemplares, solicitar préstamos, registrar entregas y devoluciones y consultar disponibilidad e historial, sin cobros. Adaptación conceptual de LibraryFlow; implementación nueva compatible con la guía del curso.

## Ejecutar en Windows / PowerShell

Requisitos: PHP 8.2 o superior con PDO y pdo_sqlite. No requiere Composer ni framework. JavaScript moderno en navegador. Tailwind se carga por CDN para la demostración: no necesitas instalar Node, npm ni Tailwind. Se requiere internet para cargar Tailwind y Google Fonts.

Desde esta carpeta:

```powershell
php -v
php --ini
php -m
php scripts/init.php
php -S 127.0.0.1:8000 -t public
```

Abrir http://127.0.0.1:8000. Mantener la terminal abierta. Detener con Ctrl+C.

El inicializador crea SQLite en `storage/bookloop.sqlite`, fuera de `public/`, carga seis libros y siete ejemplares y genera claves aleatorias para estas cuentas de demostración:

| Cuenta sintética | Función |
| --- | --- |
| admin@bookloop.test | Administración del catálogo y préstamos |
| prestador@bookloop.test | Propietario de los ejemplares semilla |
| lector@bookloop.test | Solicitante |

**Las claves aparecen solo en tu terminal al inicializar por primera vez. Guárdalas localmente; no las subas a GitHub ni las incluyas en capturas.** Repetir init no reinicia ni sobrescribe la base. También puedes registrar estudiantes desde la interfaz; nunca se pueden registrar administradores desde el cliente.

### Si aparece “SQLite NO disponible” o “could not find driver”

1. Ejecutar `where.exe php` y `php --ini` para localizar el PHP y archivo de configuración que realmente utiliza PowerShell.
2. En ese `php.ini`, comprobar `extension_dir = "ext"` y activar `extension=pdo_sqlite` (quitar el `;` inicial). Si no hay configuración cargada, copiar `php.ini-development` a `php.ini` en la instalación de PHP.
3. Comprobar que la distribución contiene `ext/php_pdo_sqlite.dll` y `libsqlite3.dll` en su ubicación de instalación; usar una distribución oficial completa de PHP, sin mezclar versiones.
4. Reiniciar el servidor y comprobar `php -r "print_r(PDO::getAvailableDrivers());"`: debe incluir `sqlite`.

No abrir `index.html` con doble clic ni mediante Live Server: la API requiere PHP. Netlify y Sites estáticos no ejecutan este backend; la demostración local está permitida por la guía. Para hosting externo se necesita PHP compatible y HTTPS.

## Funciones de esta versión

- Catálogo público persistente, búsqueda por título/autor y filtros por género/disponibilidad.
- Ficha del libro con sus ejemplares y disponibilidad.
- Registro, inicio/cierre de sesión y persistencia de sesión.
- Alta y edición de fichas propias (o por administrador); altas, edición y bajas de ejemplares propios.
- Baja lógica de libros exclusiva del administrador; el historial se conserva.
- Solicitud de préstamos, aprobación/rechazo por prestador o administrador y registro de entrega.
- Panel “Mis préstamos” con solicitudes, préstamos activos y vencimientos.
- Exclusión de préstamos simultáneos con transacción y restricción SQLite.
- Autorización de operaciones y protección CSRF.

| Revisión | Alcance previsto | Estado en este repositorio |
| --- | --- | --- |
| 19/11/2026 | Catálogo, búsqueda, detalle, alta y acceso | Habilitado en `STAGE=1` |
| 26/11/2026 | Edición/bajas | Implementado en esta rama; pendiente de integrar |
| 26/11/2026 | Solicitudes, aprobación/rechazo y préstamo activo | Implementado en esta rama; pendiente de integrar |
| 03/12/2026 | Devolución, historial y exclusividad de préstamos | Pendiente de incorporar y verificar |

El esquema incluye desde ahora las entidades de solicitudes y préstamos para permitir la evolución de la base. Su presencia no significa que esos flujos estén habilitados. Las devoluciones corresponden a Semana 3 y su API devuelve 404. `STAGE` selecciona el alcance de las pruebas; las funciones se habilitan en el código, no modificando ese archivo.

## Tecnología y organización

HTML5, Tailwind CSS por CDN, Google Fonts, JavaScript sin framework, PHP puro y SQLite/PDO. No hay API externa obligatoria: se omite Open Library; este corte calcula la disponibilidad desde SQLite. Los indicadores de préstamos y vencimientos se calculan desde los datos locales. Los datos y la API funcionan localmente; el diseño Tailwind necesita acceso al CDN. Sin conexión a Google Fonts se usan fuentes de sistema. No se requiere ninguna clave de servicio.

| Carpeta | Contenido |
| --- | --- |
| public/ | Única raíz web: interfaz y API |
| app/ | Conexión, validaciones y reglas de negocio |
| database/ | Esquema y semilla reproducible |
| scripts/ | Inicialización de SQLite |
| tests/ | Pruebas HTTP con SQLite temporal |
| docs/ | Historias, modelo, planificación, entregas y evidencias |

`BOOKLOOP_DB` es una variable opcional para cambiar la ruta del archivo SQLite (las pruebas la usan para aislar sus datos). No se necesita `.env`. La base y las sesiones reales no se versionan.

## Verificación

```powershell
python tests/integration.py --php php
```

Requiere Python 3.10+ solo para las pruebas; no para usar el sistema. La suite inicia su propio servidor y elimina su base temporal al finalizar. Resultado de esta rama: **46 pruebas HTTP aprobadas, 0 fallos**, ejecutadas el 24/11/2026. Cubren CRUD, permisos, CSRF, solicitudes, fechas, rechazo, aprobación y persistencia tras reiniciar PHP. Registro: [préstamos de Semana 2](docs/evidencias/semana2-prestamos.md). La ejecución concurrente del cliente se procesa en un servidor PHP de un solo trabajador; no representa una prueba de carga multiproceso. Falta comprobar visualmente este avance y demostrarlo ante el docente.

Para modificar el diseño, edita las clases Tailwind en `public/index.html` y `public/assets/app.js`; usa `public/assets/style.css` solo para los ajustes propios del proyecto. El CDN está fijado a la versión 4.1.18. Se usa para desarrollo y demostración, tal como permite la guía; un despliegue público estable requiere CSS compilado.

El código fuente se mantiene con sangría y bloques legibles. Consulta [las convenciones](docs/FORMATO_CODIGO.md).

## Entregas y documentación

- [Historias y criterios](docs/HISTORIAS_USUARIO.md)
- [Modelo y reglas](docs/MODELO_DATOS.md)
- [Adaptación de LibraryFlow](docs/ADAPTACION_LIBRARYFLOW.md)
- [Backlog y calendario](docs/PLAN_SEMANAL.md)
- [Flujo de GitHub](docs/GITHUB.md)
- [Pruebas y revisión manual](docs/PRUEBAS.md)
- [Guion de demostración](docs/DEMO.md)
- [Revisión 1](docs/entregas/01_19_noviembre.md), [revisión 2](docs/entregas/02_26_noviembre.md), [revisión 3](docs/entregas/03_03_diciembre.md)

Repositorio privado: [lexuscruz/BookLoop](https://github.com/lexuscruz/BookLoop). Rama principal `master`; integración `develop`. El cierre de Semana 1 está documentado en el [PR #1](https://github.com/lexuscruz/BookLoop/pull/1), desde `feature/entrega-1-evidencias` hacia `develop`; allí se consultan la revisión técnica y el estado de integración. No modifica LibraryFlow. Las revisiones docentes del 19/11, 26/11 y 03/12 no se presentan como realizadas; `v1.0.0` corresponde al cierre final, todavía pendiente.

