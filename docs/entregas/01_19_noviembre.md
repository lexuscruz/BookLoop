# Entrega 1 — BookLoop

Proyecto: 02 — BookLoop.
Responsable confirmado: Bryan Alessandro Peralta Gutierrez.
Equipo adicional: pendiente de confirmar.
Fecha de revisión: 19 de noviembre de 2026.
Fecha de preparación del paquete: 17/11/2026.
Repositorio GitHub: PENDIENTE.
Rama de integración: develop.
URL de demo: ejecución local http://127.0.0.1:8000; sin hosting público.

## 1. Objetivo

Catálogo, búsqueda local, ficha de alta y autenticación.

## 2. Funcionalidades y responsables

Consultar PLAN_SEMANAL.md e HISTORIAS_USUARIO.md. Implementación preparada; responsable de defensa Bryan. Incorporar enlaces reales de rama/PR/commit después de publicar. Estado GitHub: pendiente.

## 3. Ejecución

PHP 8.2+ con pdo_sqlite; clonar el repo nuevo cuando exista; ejecutar `php scripts/init.php`, guardar claves locales y `php -S 127.0.0.1:8000 -t public`. No se requieren secretos de servicios externos. Ver README para Windows.

## 4. Modelo

Ver MODELO_DATOS.md y database/schema.sql. Entidades: usuarios, libros, ejemplares, solicitudes y préstamos; tabla auxiliar de intentos de acceso. Los cortes comparten esquema para actualizar sin perder datos.

## 5. Pruebas

Ver PRUEBAS.md. Suite de 34 casos ejecutada sobre la versión completa el 17/11/2026. Las pruebas de funciones no incluidas aún en el corte semanal no aplican a ese corte. Completar resultados manuales y adjuntar evidencia capturada durante esta revisión, con al menos búsqueda real y navegación.

## 6. GitHub

Commit: PENDIENTE. PR: PENDIENTE. Revisión externa: PENDIENTE. Merge: PENDIENTE.  No inventar enlaces ni marcar estas tareas como completas antes de realizarlas.

## 7. Problemas y pendientes

Publicar en repositorio nuevo, confirmar equipo, probar en computadora de entrega y completar revisión manual. Ver límites en PRUEBAS.md. Open Library no se integra por ser opcional; el cálculo propio de disponibilidad y préstamos vencidos cubre enriquecimiento funcional.

## 8. Participación

Registrar por integrante: tarea realizada, commit, PR y evidencia. No atribuir automáticamente el trabajo de compañeros de LibraryFlow a este proyecto.

## 9. Demostración

Mostrar en vivo las funciones del objetivo, recargar para comprobar persistencia y explicar una función del código.
