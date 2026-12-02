# GitHub y cierre de versión

Repositorio privado: https://github.com/lexuscruz/BookLoop.
Responsable único: Bryan Alessandro Peralta Gutierrez.

| PR | Cambio | Estado |
| --- | --- | --- |
| [#1](https://github.com/lexuscruz/BookLoop/pull/1) | Evidencias de Semana 1 | Integrado en develop |
| [#2](https://github.com/lexuscruz/BookLoop/pull/2) | Formato y Tailwind por CDN | Integrado en develop |
| [#3](https://github.com/lexuscruz/BookLoop/pull/3) | CRUD y permisos | Integrado en develop |
| [#4](https://github.com/lexuscruz/BookLoop/pull/4) | Solicitudes y préstamos activos | Integrado en develop |

Los PR #3 y #4 se cambiaron de su base temporal a develop antes de fusionarlos.
Se conservaron sus commits mediante merge. No hubo push forzado ni borrado de ramas.
La verificación HTTP de Semana 2 volvió a pasar 46 casos antes de integrarlos.

## Devoluciones y preparación final

feature/returns-history parte del develop que contiene los PR anteriores.
Contiene commits separados para devolución, pruebas, controles CI y documentación.
Su PR vuelve a develop. La prueba final tiene 65 casos, incluidos 20 de devolución,
historial y permisos; la comprobación visual de este entorno no se pudo ejecutar.

El siguiente PR sale de release/1.0.0 hacia master. Antes de fusionarlo, revisar
código/evidencia y ejecutar el guion de demo. No hacer commits directos a master.
Tras aceptar y fusionar el release, actualizar master y crear la etiqueta:

```powershell
git fetch origin
git switch master
git pull --ff-only origin master
git tag -a v1.0.0 -m "BookLoop 1.0.0"
git push origin v1.0.0
```

Ejecutar esos comandos de etiqueta solo si v1.0.0 no existe y el release ya se integró.
Después abrir un PR master → develop para sincronizar el cierre. Si no hay diferencias
de contenido, registrar la comparación; no inventar un cambio funcional.

Trabajando solo, la verificación técnica asistida no representa aprobación de otra
persona. La aprobación docente y el ensayo de Bryan se registran cuando ocurran.
No publicar storage, sesiones, archivos .env ni contraseñas generadas.
