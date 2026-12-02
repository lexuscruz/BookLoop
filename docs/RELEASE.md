# Cierre de BookLoop 1.0.0

Responsable: Bryan Alessandro Peralta Gutierrez.

## Contenido del candidato

MVP completo: catálogo, CRUD, solicitud, aprobación/rechazo, entrega, devolución,
disponibilidad e historial. VERSION indica 1.0.0. No hay secretos ni bases versionadas.

| Evidencia | Resultado |
| --- | --- |
| Suite HTTP y SQLite local | 65 aprobadas, 0 fallos |
| PHP lint | Cuatro archivos aprobados |
| JavaScript | Sintaxis válida |
| GitHub Actions | Consultar estado remoto del commit del release |
| Visual y móvil en la computadora de Bryan | Pendiente de ejecutar |
| Demostración docente | Pendiente de presentar |

## Secuencia de integración

1. PR #2, #3 y #4 a develop: integrados.
2. PR #5 (feature/returns-history) a develop: integrado.
3. [PR #6 release/1.0.0 a master](https://github.com/lexuscruz/BookLoop/pull/6): consultar integración y checks.
4. Tras aceptar y fusionar, crear v1.0.0 sobre el commit estable de master.
5. Sincronizar master de vuelta a develop mediante PR y conservar el historial.

La aprobación del código, el ensayo manual y la aprobación docente son hechos distintos.
Usar docs/GUIA_ENTREGA.md para arrancar y preparar la defensa. No presentar la ejecución
automatizada como ensayo manual. El servidor PHP integrado es para la demo local.
