# GitHub: publicación y revisiones reales

Este paquete no ha sido publicado. LibraryFlow permanece intacto. Hace falta la URL de un repositorio nuevo llamado, por ejemplo, BookLoop; no usar el remoto compartido de LibraryFlow. GitHub es el entregable oficial: este ZIP es un paquete de preparación, no sustituye el repositorio.

## Primera revisión

Crear un repositorio vacío y copiar únicamente el contenido de semana_1 al directorio local BookLoop. Desde PowerShell en ese directorio:

```powershell
git init -b master
git add .gitignore README.md docs database .github
git commit -m "docs: define BookLoop scope, stories and data model"
git branch develop
git switch develop
git switch -c feature/catalog-foundation
git add .
git commit -m "feat: implement searchable catalog and authentication"
git remote add origin URL_DEL_REPOSITORIO_NUEVO
git push -u origin master
git push -u origin develop
git push -u origin feature/catalog-foundation
```

Reemplazar URL_DEL_REPOSITORIO_NUEVO por la URL real; no ejecutar ese marcador literalmente. Abrir PR feature/catalog-foundation → develop. Añadir capturas y resultado de pruebas, solicitar revisión a un integrante real e integrar después de su revisión. No inventar aprobación ni revisar el propio PR como si fuera otra persona. Proteger ramas si el plan lo permite.

## Segunda revisión

Actualizar develop después del merge:

```powershell
git switch develop
git pull --ff-only origin develop
git switch -c feature/catalog-crud
```

Incorporar el contenido de `02A_CRUD_para_PR` conservando `.git` y `storage`. Este corte habilita edición y bajas de libros/ejemplares que no están disponibles en Semana 1. Revisar el diff, ejecutar pruebas, registrar capturas, commit, push y PR a develop. Después de revisión y merge, crear `feature/loan-requests` desde develop actualizado e incorporar `02B_Semana_2`. Este segundo corte añade solicitudes y aprobación/rechazo con préstamo activo. Probar y abrir el segundo PR. Ambos deben tener revisión y cambios reales.

## Tercera revisión

Crear feature/returns-history desde develop actualizado; incorporar semana_3, probar devoluciones y negativos, registrar resultados y PR. Después de su revisión y merge:

```powershell
git switch develop
git pull --ff-only origin develop
git switch -c release/1.0.0
git push -u origin release/1.0.0
```

Abrir PR release/1.0.0 → master. Solo tras aceptación y merge:

```powershell
git fetch origin
git switch master
git pull --ff-only origin master
git tag -a v1.0.0 -m "BookLoop 1.0.0"
git push origin v1.0.0
```

Reintegrar ajustes de release a develop mediante PR. Si no hay diferencias, dejar evidencia de la comparación y seguir la indicación docente para registrar sincronización. Nunca fingir un merge sin cambios ni commits fechados retroactivamente.

## Texto sugerido de PR (en inglés)

Title: feat(catalog): implement BookLoop catalog and authentication

Implements a searchable local catalog, book details, book creation and session-based authentication. Adapts LibraryFlow user-story concepts to physical student loans using plain PHP and SQLite as required by the course.

Verification: attach the actual test command/output and screenshots for this branch. Database data persists after reload. No personal data or generated credentials are committed.

Pending: record reviewer feedback, integrate subsequent loan and return milestones, and publish the final release after acceptance.
