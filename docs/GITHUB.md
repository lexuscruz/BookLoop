# GitHub: estado y flujo de trabajo

Repositorio privado: https://github.com/lexuscruz/BookLoop.
Responsable único: Bryan Alessandro Peralta Gutierrez.

`master` es la rama principal y `develop` la rama de integración. Ambas se publicaron con el código inicial `f677003a9fe6eb3198b1a40e3e842edd8650e460`. El cierre de Semana 1 parte de esa base en `feature/entrega-1-evidencias`. El [PR #1](https://github.com/lexuscruz/BookLoop/pull/1) contiene actualización documental y evidencia de verificación; la funcionalidad inicial ya existía en el commit base.

## Actualizar el proyecto local después del PR

Ejecutar desde PowerShell con el trabajo local guardado y sin cambios sin confirmar:

```powershell
Set-Location "C:\Users\mazva\OneDrive\Documentos\BookLoop"
git fetch origin
git switch develop
git pull --ff-only origin develop
```

El proyecto ya está inicializado y conectado; no repetir `git init`, crear otro remoto ni reemplazar `.git`.

## Revisar e integrar un PR

1. Comprobar que la base sea `develop` y la rama origen la feature correspondiente.
2. Revisar archivos cambiados, evidencia, resultados y alcance; resolver observaciones reales.
3. Registrar la revisión técnica y fusionar con un commit de merge para conservar el contexto.
4. Actualizar el checkout local desde `develop` antes de crear otra feature.

La guía mantiene el PR aun trabajando solo. La revisión por un integrante distinto aplica cuando el equipo tiene varias personas. La autorrevisión asistida no se presenta como aprobación externa.

## Próximas revisiones

Para el 26/11 se prepararon tres PR dependientes con commits separados:

| Orden | Rama | Base inicial | Contenido |
| --- | --- | --- | --- |
| 1 | feature/readable-code-cdn | develop | Formato y Tailwind por CDN |
| 2 | feature/catalog-crud | feature/readable-code-cdn | CRUD con permisos |
| 3 | feature/loan-requests | feature/catalog-crud | Solicitudes y préstamos activos |

Se encadenan para que cada diff muestre solo su alcance. Revisar e integrar primero
el PR 1 en develop; después cambiar la base del PR 2 a develop y verificarlo antes
de integrarlo. Repetir con el PR 3. Usar merge commit para conservar las dependencias;
si se usa squash, habrá que actualizar las ramas dependientes y revisar el diff.
La publicación no representa aprobación ni merge. Conservar ramas mientras haya PR
que dependan de ellas. Para cumplir la revisión 2, CRUD y préstamos deben terminar
integrados a develop. No se modifica master con estos PR.

Para el 03/12, incorporar devoluciones e historial en `feature/returns-history`, verificar negativos y permisos y cerrar su PR. Después crear `release/1.0.0` desde `develop`, estabilizar, abrir PR hacia `master`, etiquetar allí `v1.0.0` tras la aceptación y reintegrar los ajustes a `develop` mediante PR. No publicar la etiqueta final ahora ni hacer commits directos a `master`.

Revisar siempre la selección de archivos: se versionan código, esquema/semilla y evidencias sin secretos. Las bases SQLite, sesiones, credenciales y datos privados permanecen locales.

