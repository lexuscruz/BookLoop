# Adaptación de LibraryFlow a BookLoop

Consulta realizada el 17/11/2026. Se revisaron estructura y README de `CSGLMZBA/LibraryFlow`, historias de lectores/publicadores/moderadores y la implementación de autenticación de Bryan. No se copiaron nombres de compañeros como participantes de este nuevo proyecto ni se modificaron sus ramas.

Referencias de estado: main `fa557fb7e18eae4139f4529987af8e5c77d79fed`; rama de Bryan `feature/S1-AUTH-01-bryan-clean`, commit `9ac8126da3021373ef3b479de3d356de04bd27f5`. La rama develop existía con `8253bdab3761cd93534042864026bfc4145bf529`; no se presume que todo el trabajo de las features esté integrado.

| Fuente revisada en LibraryFlow | Adaptación en BookLoop |
| --- | --- |
| US-REA-010 Register and log in | HU-01: registro, validación, hash y sesión PHP real |
| US-REA-001 Search books with filters | HU-02: título/autor, género y disponibilidad |
| US-PUB-001 Share books | HU-03/04: ficha bibliográfica y ejemplares físicos, con propietario |
| US-PUB-004 Update book details | HU-05: editar metadatos conservando identificadores y permisos |
| US-MOD-008 Delete books | HU-06: retiro de catálogo por administrador, sin borrar historial |
| auth-service.ts de Bryan | Separación de identidad y autorización; password_hash/password_verify y sesión en servidor reemplazan IndexedDB/PBKDF2 cliente |
| Estructura por responsabilidades y sprints | app/public/database/tests/docs y entregas semanales |

Nuevas historias del dominio: solicitud, aprobación/rechazo, entrega, devolución, historial y préstamo exclusivo. Son necesarias por la ficha BookLoop; no se afirma que ya existieran en LibraryFlow.

Reader y Publisher se reúnen en estudiante: la misma persona puede prestar y solicitar. Moderator pasa a administrador de catálogo. Se excluyen pagos, créditos, descargas PDF/EPUB, favoritos, comentarios y aprobación de publicadores porque no son parte del MVP BookLoop. No se traslada React/Express: la guía los prohíbe. Los límites de contraseña se adaptaron a 8–64 caracteres en PHP. Las bajas lógicas preservan operaciones históricas.

Fuentes consultadas:

- https://github.com/CSGLMZBA/LibraryFlow/blob/main/README.md
- https://github.com/CSGLMZBA/LibraryFlow/blob/main/docs/user_stories/REA/US-REA-010-RegisterAndLogin.md
- https://github.com/CSGLMZBA/LibraryFlow/blob/main/docs/user_stories/REA/US-REA-001-SearchWithFilters.md
- https://github.com/CSGLMZBA/LibraryFlow/blob/main/docs/user_stories/PUB/US-PUB-001-ShareBooks.md
- https://github.com/CSGLMZBA/LibraryFlow/blob/main/docs/user_stories/PUB/US-PUB-004-UpdateBookDetails.md
- https://github.com/CSGLMZBA/LibraryFlow/blob/main/docs/user_stories/MOD/US-MOD-008-DeleteBooks.md
- https://github.com/CSGLMZBA/LibraryFlow/blob/feature/S1-AUTH-01-bryan-clean/apps/frontend/src/services/auth-service.ts
- Guía del alumno adjunta: bases pp. 6–8, rúbrica pp. 9–10, BookLoop pp. 14–15, plantillas pp. 32–33.
- https://www.php.net/manual/es/ref.pdo-sqlite.php
- https://www.php.net/manual/es/function.password-hash.php
- https://www.php.net/manual/es/pdo.transactions.php
