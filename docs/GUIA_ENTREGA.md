# Guía de entrega y defensa — Bryan

## Actualizar y arrancar

En PowerShell, dentro de tu carpeta BookLoop:

```powershell
git status --short
```

Si hay cambios tuyos pendientes, guardarlos antes de cambiar de rama; no descartarlos.
Con el trabajo guardado y la rama develop remota actualizada:

```powershell
git fetch origin
git switch develop
git pull --ff-only origin develop
php scripts/init.php
php -S 127.0.0.1:8000 -t public
```

Abrir http://127.0.0.1:8000. No usar npm ni Live Server. Mantener esa terminal abierta.
La inicialización no borra tus datos ni cambia claves existentes. Ten conexión a
internet para Tailwind y las claves demo que guardaste en la primera inicialización.

Si necesitas una demostración con datos nuevos sin tocar tu base habitual, antes
de inicializar puedes elegir otro archivo en esa misma terminal:

```powershell
$env:BOOKLOOP_DB = "$PWD\storage\demo_entrega.sqlite"
php scripts/init.php
php -S 127.0.0.1:8000 -t public
```

Si ese archivo ya existe, conserva sus datos y claves. Para volver a la ruta habitual,
detener PHP y ejecutar `Remove-Item Env:BOOKLOOP_DB` en esa terminal.
No publicar las claves ni el archivo SQLite.

## Recorrido para ensayar

1. Ventana normal: acceder como prestador. Ventana de incógnito: acceder como lector.
   No usar dos pestañas normales para identidades distintas: comparten sesión.
2. Mostrar catálogo, buscar por título y abrir detalle.
3. Como prestador, crear una ficha, agregar un ejemplar y editar su condición.
4. Como lector, solicitar un ejemplar del prestador; recargar Mis préstamos.
5. Repetir solicitud para mostrar el error validado.
6. Como prestador, aprobar con entrega de hoy y fecha prevista igual o posterior.
7. Mostrar el préstamo activo y el ejemplar prestado. No se puede solicitar otra vez.
8. Como prestador, registrar devolución de hoy. Mostrar historial y disponibilidad.
9. Como lector, recargar y comprobar la fecha; volver a solicitar esa misma copia.
10. Mostrar GitHub, los PR/commits y ejecutar las pruebas si hay tiempo.

Antes de la exposición: completar la matriz de docs/PRUEBAS.md y comprobar el diseño
en escritorio y móvil. Los 65 casos automáticos no sustituyen este ensayo.

## Preguntas que debes poder contestar

| Pregunta | Respuesta breve |
| --- | --- |
| ¿Qué problema resuelve? | Registra préstamos físicos entre estudiantes y su disponibilidad, sin cobros. |
| ¿Qué es libro y qué es ejemplar? | Libro: ficha de título/autor. Ejemplar: copia física con dueño, condición y estado. |
| ¿Dónde se guardan los datos? | En storage/bookloop.sqlite, fuera de la carpeta pública. |
| ¿Cómo se comunica la página con PHP? | JavaScript usa fetch hacia public/api.php y recibe JSON. |
| ¿Dónde están las reglas? | En app/actions.php; permisos y validación se comprueban en servidor. |
| ¿Qué pasa al aprobar? | Se crea el préstamo, se guarda la entrega, se marca prestado y se rechazan pendientes competidoras. |
| ¿Qué pasa al devolver? | Se guarda returned_at y se marca available en una sola transacción. |
| ¿Por qué una transacción? | Si una parte falla, ROLLBACK revierte todo; no quedan fecha y disponibilidad contradictorias. |
| ¿Cómo impides dos préstamos activos? | BEGIN IMMEDIATE y el índice único parcial one_active_loan. |
| ¿Por qué no borra las filas? | Las bajas lógicas conservan referencias e historial. |
| ¿Cómo proteges contraseñas? | password_hash para guardarlas y password_verify al entrar; nunca texto plano. |
| ¿Qué es CSRF? | Un token ligado a la sesión que se valida antes de aceptar operaciones POST. |
| ¿Por qué Tailwind por CDN? | La demo permitida por la guía no necesita instalación npm; para producción se compilaría CSS. |
| ¿Por qué no Open Library? | Es opcional; el catálogo local y la disponibilidad cubren el MVP. |
| ¿Qué probaste? | 65 casos HTTP con SQLite temporal; incluyen permisos, fechas, duplicados, devoluciones y persistencia. |
| ¿Qué diferencia hay entre PR y commit? | Commit: cambio guardado. PR: propuesta para revisar e integrar una rama. |

## Archivos para mostrar

- app/actions.php: buscar `if ($action === 'return')` y explicar sus validaciones y transacción.
- database/schema.sql: tabla loans e índice one_active_loan.
- public/api.php: consultas con JOIN y filtros del usuario.
- public/assets/app.js: dashboard, botones y llamada a la API.
- tests/integration.py: casos R01–R20 de devolución e historial.

## Cierre oficial

El trabajo funcional se integra por PR en develop. release/1.0.0 se propone hacia
master; tras aprobar y fusionar el release se crea v1.0.0 en el commit estable y
se sincroniza master de vuelta a develop por PR. Comprobar el estado real de esos
pasos en GitHub; no presentar una etiqueta o aprobación como existente si está pendiente.
