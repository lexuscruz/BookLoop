# Código legible y entorno sencillo

- PHP y Python: cuatro espacios por nivel. HTML, CSS y JavaScript: dos espacios.
- Una instrucción por línea; bloques y funciones separados. Evitar archivos minificados escritos a mano.
- Las plantillas HTML dentro de JavaScript también usan saltos de línea y sangría.
- Mantener nombres claros y comentarios que expliquen reglas del negocio.
- `.editorconfig` permite que el editor conserve estos ajustes. No instala herramientas.

## Estilos para la revisión académica

Tailwind se carga desde el Play CDN oficial, fijado a 4.1.18. No hay dependencias npm,
CLI de Tailwind, archivo de entrada ni CSS generado en este corte. Basta con PHP y SQLite.
Conservar las clases utilitarias; `public/assets/style.css` contiene solo ajustes propios.

La demo necesita internet para el CDN. La API y SQLite se ejecutan localmente.
Si se publica en producción, preparar CSS compilado como indica la guía del profesor.
Documentación: https://tailwindcss.com/docs/installation/play-cdn

## Comprobar un cambio

```powershell
php -l app/actions.php
php -l app/bootstrap.php
php -l public/api.php
php -l scripts/init.php
python tests/integration.py --php php
git diff --check
```

Abrir además el catálogo y los formularios en el navegador. Python se necesita solo
para las pruebas; el arranque de la aplicación continúa con `php -S 127.0.0.1:8000 -t public`.
