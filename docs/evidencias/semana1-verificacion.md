# Verificación técnica — Semana 1

Fecha: 18 de noviembre de 2026 (America/Mexico_City).
Repositorio: https://github.com/lexuscruz/BookLoop. Código funcional verificado: `f677003a9fe6eb3198b1a40e3e842edd8650e460` (`STAGE=1`).
Revisión técnica asistida en Work; no representa revisión de otra persona ni aprobación docente.

## Pruebas HTTP ejecutadas

Entorno: Linux, PHP 8.4.24, Python 3.12 y PDO SQLite. Comando equivalente reproducible desde la raíz:

```powershell
python tests/integration.py --php php
```

Resultado observado: **8 aprobadas, 0 fallos**. La salida coincide con [pruebas-http.txt](pruebas-http.txt). Casos: búsqueda persistida, sin resultados, credenciales incorrectas, CSRF ausente, escritura anónima, correo duplicado, alta válida y límite de API de préstamos de Semana 1. No se ejecutan aquí las pruebas de etapas posteriores.

Las cuentas y bases de prueba son sintéticas y temporales. Los binarios del entorno, las sesiones y SQLite no forman parte del commit.

## Comprobación de interfaz

Se ejecutaron **8 comprobaciones de interfaz, 0 fallos**, mediante Playwright y Chromium Headless 150.0.7871.181. Salida completa: [semana1-pruebas-interfaz.txt](semana1-pruebas-interfaz.txt).

| ID | Acción y resultado observado |
| --- | --- |
| UI01 | Catálogo con seis libros semilla; sin desbordamiento horizontal en escritorio y móvil |
| UI02 | Buscar `principito`: una coincidencia; ficha y ejemplares visibles en móvil |
| UI03 | Búsqueda inexistente: mensaje explícito y cero resultados |
| UI04 | Alta sin sesión: acceso protegido, formulario no disponible |
| UI05 | Registro sintético: sesión iniciada y conservada tras recargar |
| UI06 | Alta vacía bloqueada; alta válida guardada y visible tras recargar; formulario sin desbordamiento |
| UI07 | Título/autor duplicados rechazados con mensaje comprensible |
| UI08 | Salir retira el acceso a alta; cero errores JavaScript no capturados |

Resoluciones: escritorio **1440 × 1000** y móvil **390 × 844** (viewport). Las capturas de página completa pueden tener mayor altura. La comprobación móvil usa un viewport estrecho en Chromium de escritorio, no un dispositivo físico ni una prueba táctil. Google Fonts se bloqueó deliberadamente para verificar la alternativa con fuentes de sistema.

Capturas nuevas del 18/11/2026, obtenidas de la aplicación real y una base SQLite temporal:

- [Catálogo de escritorio](semana1-catalogo-escritorio.png).
- [Catálogo móvil](semana1-catalogo-movil.png).
- [Detalle móvil](semana1-detalle-movil.png).
- [Alta de escritorio](semana1-alta-escritorio.png).
- [Alta móvil](semana1-alta-movil.png).

Los datos del formulario son sintéticos. Las capturas se tomaron antes de enviar la ficha de prueba; UI06 comprobó después su guardado y persistencia. Las capturas anteriores [catalogo.jpg](catalogo.jpg) y [detalle.jpg](detalle.jpg) se conservan como evidencia de preparación del 17/11.

Estas verificaciones de interfaz son automatizadas. No se atribuyen a Bryan como pruebas manuales individuales ni se presentan como revisión docente. Los resultados manuales previos reportados por Bryan no se reconstruyen sin sus pasos y resultados individuales.

## Comprobación de sintaxis

`php -l` pasó en `app/actions.php`, `app/bootstrap.php`, `public/api.php` y `scripts/init.php`. `node --check public/assets/app.js` pasó sin errores. No fue necesario modificar el código funcional.

## Revisión del cambio

Se revisa que el diff de este cierre contenga documentación y evidencias del corte vigente, sin activar préstamos ni publicar secretos. La revisión de Semana 2 y el release final permanecen pendientes. La revisión técnica y el estado de integración se consultan en el [PR #1](https://github.com/lexuscruz/BookLoop/pull/1).
