@echo off
cd /d "%~dp0"
where php >nul 2>nul
if errorlevel 1 (
 echo PHP no esta en PATH. Consulta README.md.
 pause
 exit /b 1
)
php scripts/init.php
if errorlevel 1 (
 pause
 exit /b 1
)
echo.
echo Guarda las claves mostradas si esta es tu primera inicializacion.
echo Abre http://127.0.0.1:8000 en tu navegador.
echo Para detener: Ctrl+C. No cierres esta ventana mientras uses BookLoop.
php -S 127.0.0.1:8000 -t public
pause
