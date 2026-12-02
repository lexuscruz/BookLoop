# BookLoop — Préstamos de libros entre estudiantes

Proyecto 02 · Aplicaciones de Internet 2026.
Responsable: Bryan Alessandro Peralta Gutierrez.
Repositorio: https://github.com/lexuscruz/BookLoop (privado).

BookLoop permite compartir libros físicos, conocer su disponibilidad y registrar
solicitudes, entregas y devoluciones. No procesa cobros. El MVP de Semana 3 está
implementado (`STAGE=3`); el cierre oficial se prepara mediante `release/1.0.0`.

## Ejecutar en Windows

Necesitas PHP 8.2 o superior, PDO y pdo_sqlite, un navegador moderno e internet para
Tailwind por CDN y Google Fonts. No necesitas Node, npm, Composer ni un framework.

Desde la carpeta del proyecto en PowerShell:

```powershell
php -v
php --ini
php -r "print_r(PDO::getAvailableDrivers());"
php scripts/init.php
php -S 127.0.0.1:8000 -t public
```

Abrir http://127.0.0.1:8000. Mantener esa terminal abierta; detener con Ctrl+C.
También puedes ejecutar `INICIAR_WINDOWS.bat`. No abrir index.html con doble clic
ni Live Server: el backend necesita PHP. Netlify no ejecuta este backend PHP.

El inicializador crea `storage/bookloop.sqlite`, seis fichas y siete ejemplares.
**Repetirlo conserva los datos existentes**. No borres storage al actualizar.
En una base nueva muestra una sola vez claves aleatorias para estas cuentas:

| Cuenta de demostración | Permiso |
| --- | --- |
| admin@bookloop.test | Administrar catálogo y préstamos |
| prestador@bookloop.test | Propietario de los ejemplares semilla |
| lector@bookloop.test | Solicitar ejemplares ajenos |

Guarda las claves localmente; no las subas a GitHub ni las muestres en evidencias.
El registro público solo crea estudiantes. Prestador y solicitante son funciones
del mismo rol student, según quién sea dueño del ejemplar.

### Si SQLite no aparece

En Windows, ejecutar `where.exe php` y `php --ini`. En el php.ini de esa instalación,
activar `extension=pdo_sqlite` y comprobar `extension_dir="ext"`. Si no existe
php.ini, copiar php.ini-development de la distribución oficial. Reiniciar PHP y
volver a comprobar PDO::getAvailableDrivers(). No mezclar DLL de otras versiones.

## Funcionalidad completa

- Catálogo persistente, búsqueda por título/autor y filtros por género/disponibilidad.
- Alta y edición de fichas por su creador o administrador.
- Alta de ejemplares y edición/baja de copias propias disponibles; admin también puede gestionarlas.
- Baja lógica de libros exclusiva del administrador, sin préstamos activos.
- Solicitud de ejemplares ajenos y disponibles; no permite duplicar una solicitud pendiente.
- Aprobación/rechazo por el dueño o administrador. Aprobar registra entrega y fecha prevista.
- Mis préstamos: solicitudes, préstamos activos, vencimientos e historial de devoluciones.
- Devolución confirmada por dueño/admin: registra fecha real y libera el ejemplar en una transacción.
- No admite dos préstamos activos del mismo ejemplar. Una copia devuelta puede prestarse otra vez.

La fecha de entrega no puede ser futura y la prevista no puede ser anterior a ella.
La fecha real de devolución debe estar entre entrega y hoy. Las operaciones se
validan en PHP aunque se intente saltar los controles de la interfaz.

## Arquitectura y datos

HTML5, Tailwind por CDN 4.1.18, Google Fonts, JavaScript, PHP puro y SQLite/PDO.
El navegador llama a `public/api.php`; `app/actions.php` comprueba las reglas y
`app/bootstrap.php` ejecuta consultas preparadas en SQLite. Un libro es una ficha;
un ejemplar es una copia física con dueño, condición y estado.

| Ruta | Contenido |
| --- | --- |
| public/ | Raíz web, interfaz y API JSON |
| app/ | Conexión, permisos, validaciones y transacciones |
| database/ | schema.sql y seed.sql sin información personal real |
| scripts/init.php | Inicialización que conserva bases existentes |
| tests/integration.py | Pruebas HTTP con SQLite temporal |
| docs/ | Historias, modelo, evidencias y guía para defender la entrega |

`BOOKLOOP_DB` es opcional y permite cambiar la ruta de SQLite. No necesitas .env
ni claves de servicios externos. No se integra Open Library porque es opcional:
el catálogo y su disponibilidad se resuelven localmente. El CDN de Tailwind se usa
para la demo académica; un despliegue público estable requiere CSS compilado y un
hosting PHP con HTTPS. El diseño necesita internet; la API no depende del CDN.

Seguridad: sesiones, password_hash/password_verify, registro sin elevación de rol,
CSRF en POST, autorización en servidor, escape de salida y consultas preparadas.
La base queda fuera de public. Las bajas conservan relaciones e historial.

## Pruebas

Python 3.10+ solo es necesario para ejecutar la suite, no para usar BookLoop:

```powershell
python tests/integration.py --php php
```

Última verificación local: **65 aprobadas, 0 fallos** con PHP 8.4.28/PDO_SQLite.
Incluye 20 casos de devoluciones, permisos, fechas, historial y nuevos préstamos.
Las pruebas crean/eliminan su propia base temporal y no alteran la base de usuario.
La aprobación competidora se prueba con dos clientes sobre un servidor PHP de un
trabajador; no se presenta como prueba de carga multiproceso.

GitHub Actions tiene una comprobación reproducible de sintaxis y de esa suite.
Su resultado remoto debe consultarse en Actions. La comprobación visual local y
móvil queda pendiente: este entorno no pudo abrir la aplicación en el navegador.
No se atribuyen las pruebas automatizadas a una revisión manual del docente.

## Preparar la entrega

- [Arranque, recorrido y preguntas para Bryan](docs/GUIA_ENTREGA.md)
- [Guion de 9 minutos](docs/DEMO.md)
- [Pruebas y límites](docs/PRUEBAS.md)
- [Matriz de resultados obtenidos](docs/MATRIZ_PRUEBAS_FINAL.md)
- [Historias de usuario](docs/HISTORIAS_USUARIO.md)
- [Modelo y relaciones](docs/MODELO_DATOS.md)
- [Entrega final](docs/entregas/03_03_diciembre.md)
- [Flujo de ramas y release](docs/GITHUB.md)

Los PR #2 al #5 están integrados en develop. El cierre estable se gestiona mediante
[PR #6: release/1.0.0 hacia master](https://github.com/lexuscruz/BookLoop/pull/6).
Consultar allí el estado de integración y en Tags la existencia de v1.0.0; VERSION
no crea una etiqueta de Git. El cierre técnico no acredita aprobación docente ni
el ensayo visual/manual que debe realizarse en la computadora de entrega.
