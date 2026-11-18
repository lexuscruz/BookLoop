> **Corte incluido: 01_Semana_1.** Lee ESTADO_DE_ESTA_VERSION.md antes de revisar funciones y pruebas. El README describe el objetivo completo; solo las funciones habilitadas en este corte se presentan como avance.

# BookLoop — Préstamos de libros entre estudiantes

Proyecto 02 · Aplicaciones de Internet 2026. Preparado para Bryan Alessandro Peralta Gutierrez.

Los libros de los estudiantes suelen quedar subutilizados. BookLoop permite encontrar ejemplares, solicitar préstamos, registrar entregas y devoluciones y consultar disponibilidad e historial, sin cobros. Adaptación conceptual de LibraryFlow; implementación nueva compatible con la guía del curso.

## Ejecutar en Windows / PowerShell

Requisitos: PHP 8.2 o superior con PDO y pdo_sqlite. No requiere Composer ni framework. JavaScript moderno en navegador. Node es opcional para recompilar CSS; el CSS compilado ya está incluido.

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

## Funciones

- Catálogo público, búsqueda por título/autor, filtros por género/disponibilidad y ficha detallada.
- Registro, inicio y cierre de sesión con autorización del servidor.
- CRUD de libros y ejemplares; bajas lógicas para preservar el historial.
- Solicitud, aprobación con entrega y fecha prevista, rechazo y devolución.
- Disponibilidad persistente y restricción de un préstamo activo por ejemplar.
- Panel con pendientes, préstamos activos, historial y cálculo de vencidos.

El administrador retira libros; el creador o administrador edita metadatos. Cada estudiante administra sus ejemplares. Propietario o administrador aprueba, rechaza y confirma devoluciones. Los solicitantes consultan sus operaciones, pero no pueden aprobarse a sí mismos ni marcar una devolución unilateralmente.

## Tecnología y organización

HTML5, Tailwind CSS compilado, Google Fonts, JavaScript sin framework, PHP puro y SQLite/PDO. No hay API externa obligatoria: se omite Open Library y se implementan estadísticas de disponibilidad y vencimientos como enriquecimiento funcional. El catálogo y los préstamos funcionan sin servicios externos; sin conexión a Google Fonts se usan fuentes de sistema. No se requiere ninguna clave de servicio.

| Carpeta | Contenido |
| --- | --- |
| public/ | Única raíz web: interfaz y API |
| app/ | Conexión, validaciones y reglas de negocio |
| database/ | Esquema y semilla reproducible |
| scripts/ | Inicialización y arranque opcional con Node |
| tests/ | Pruebas HTTP con SQLite temporal |
| docs/ | Historias, modelo, planificación, entregas y evidencias |

`BOOKLOOP_DB` es una variable opcional para cambiar la ruta del archivo SQLite (las pruebas la usan para aislar sus datos). No se necesita `.env`. La base y las sesiones reales no se versionan.

## Verificación

```powershell
python tests/integration.py --php php
```

Requiere Python 3.10+ solo para las pruebas; no para usar el sistema. La suite inicia su propio servidor y elimina su base temporal al finalizar. Resultado registrado: `docs/evidencias/pruebas-http.txt`. Las pruebas automatizadas no sustituyen la demostración manual del equipo ni las revisiones de PR.

Para modificar los estilos:

```powershell
npm ci
npm run css
```

## Entregas y documentación

- [Historias y criterios](docs/HISTORIAS_USUARIO.md)
- [Modelo y reglas](docs/MODELO_DATOS.md)
- [Adaptación de LibraryFlow](docs/ADAPTACION_LIBRARYFLOW.md)
- [Backlog y calendario](docs/PLAN_SEMANAL.md)
- [Flujo de GitHub](docs/GITHUB.md)
- [Pruebas y revisión manual](docs/PRUEBAS.md)
- [Guion de demostración](docs/DEMO.md)
- [Revisión 1](docs/entregas/01_19_noviembre.md), [revisión 2](docs/entregas/02_26_noviembre.md), [revisión 3](docs/entregas/03_03_diciembre.md)

Estado de entrega: implementación funcional preparada y probada el 17/11/2026. **Repositorio nuevo, PR revisados, merges y release público pendientes.** No se modificó LibraryFlow. Las futuras revisiones no se presentan como realizadas y `v1.0.0` se debe crear solo tras la aceptación final.
