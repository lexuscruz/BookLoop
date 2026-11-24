# Limpieza y formato — 24/11/2026

Base: `develop` en `dd4eeeda38e8bdf3b3d0949b6d551b63b79b3e2b`.

Se separaron las instrucciones PHP/JavaScript, reglas CSS, SQL y pruebas Python
en líneas y bloques legibles. Las plantillas HTML también tienen sangría.
Se retiraron las dependencias y compilación npm de Tailwind; la demo usa su CDN 4.1.18.

## Verificación ejecutada

- PHP 8.4.27 y PDO_SQLite: cuatro archivos pasan `php -l`.
- `node --check public/assets/app.js`: aprobado.
- `python tests/integration.py --php php`: 8 aprobadas, 0 fallos en SQLite temporal.
- `git diff --check`: aprobado.

El ejecutable PHP del entorno de pruebas usa una carpeta temporal para sesiones.
Las claves demo se generaron en una base aislada y no se versionaron.

La prueba visual automatizada no pudo iniciarse: Chromium fue bloqueado por las
restricciones del entorno al crear su socket. Queda pendiente comprobar el diseño
y la carga del CDN en el navegador de Bryan. No se afirma aprobación visual ni docente.
