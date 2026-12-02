# Entrega final — BookLoop

Proyecto 02 · Aplicaciones de Internet 2026.
Responsable único: Bryan Alessandro Peralta Gutierrez.
Fecha de la guía: 03/12/2026. Preparación anticipada: 01/12/2026.
Repositorio privado: https://github.com/lexuscruz/BookLoop.
Demo: http://127.0.0.1:8000 con PHP/PDO_SQLite.

## Producto implementado

Catálogo y búsqueda local, CRUD de fichas y ejemplares, registro/acceso, permisos,
solicitudes, aprobación/rechazo, entrega, préstamo activo, devolución que restaura
disponibilidad e historial. Los datos persisten y las bajas son lógicas.
La aprobación rechaza pendientes competidoras y un índice parcial impide dos
préstamos activos del mismo ejemplar. La devolución guarda fecha y disponibilidad
en una sola transacción. No se requieren cambios destructivos del esquema existente.

## Instalación y defensa

Seguir README.md y docs/GUIA_ENTREGA.md. El inicializador conserva datos y solo muestra
claves de demostración al crear una base nueva. No necesita npm ni servicios externos
de datos; el diseño Tailwind por CDN sí necesita internet. Open Library es opcional
y se omite con catálogo, disponibilidad y vencimientos calculados localmente.

## Evidencias

- 65 pruebas HTTP con SQLite temporal aprobadas, 0 fallos.
- Cuatro archivos PHP sin errores de sintaxis y JavaScript válido.
- Salida y alcance: docs/evidencias/semana3-verificacion.md y semana3-pruebas-http.txt.
- Esquema, semilla y relaciones: database/ y docs/MODELO_DATOS.md.
- Historias y estado: docs/HISTORIAS_USUARIO.md y docs/PLAN_SEMANAL.md.
- Guion de 9 minutos: docs/DEMO.md.
- PR #2, #3 y #4 integrados a develop con sus commits separados.

## Pendientes para afirmar aceptación total

Ejecutar el ensayo visual/manual de ocho casos (tres negativos), comprobar acceso del
profesor al repositorio privado, presentar la demo y aceptar el release por PR.
La etiqueta v1.0.0 y sincronización master/develop se ejecutan después de la aceptación.
No se atribuye aprobación docente ni prueba manual a una ejecución automatizada.
La revisión del navegador del entorno estuvo bloqueada; sus límites están documentados.
