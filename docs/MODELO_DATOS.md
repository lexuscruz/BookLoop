# Modelo de datos y decisiones

Alcance: modelo preliminar del MVP completo. En Semana 1 están habilitados catálogo, acceso y altas. Las relaciones y reglas de solicitudes/préstamos/devoluciones se incluyen como diseño para las próximas etapas; no se afirma que esos flujos estén implementados en `STAGE=1`.

| Entidad | Campos y restricciones |
| --- | --- |
| users | id PK INTEGER, name TEXT, email TEXT UNIQUE NOCASE, password TEXT hash, role CHECK student/admin |
| books | id PK, title TEXT 1–100, author TEXT, genre TEXT, description TEXT, creator_id FK users, archived 0/1; UNIQUE título/autor |
| copies | id PK, book_id FK books, owner_id FK users, condition Nuevo/Bueno/Usado, status available/loaned/archived |
| requests | id PK, copy_id FK copies, borrower_id FK users, status pending/approved/rejected, created_at timestamp |
| loans | id PK, request_id FK UNIQUE, copy_id FK, borrower_id FK, delivered_at DATE, due_at DATE >= entrega, returned_at DATE nullable >= entrega |
| login_attempts | email PK, failures INTEGER, last_attempt INTEGER; limita cinco intentos fallidos durante cinco minutos |

Campos NOT NULL excepto returned_at. Fechas de negocio ISO YYYY-MM-DD en zona America/Mexico_City; created_at usa CURRENT_TIMESTAMP de SQLite (UTC). Índices parciales: una solicitud pendiente por usuario/ejemplar y un préstamo activo por ejemplar.

```mermaid
erDiagram
    USERS ||--o{ BOOKS : crea
    USERS ||--o{ COPIES : posee
    BOOKS ||--o{ COPIES : tiene
    USERS ||--o{ REQUESTS : solicita
    COPIES ||--o{ REQUESTS : recibe
    REQUESTS ||--o| LOANS : origina
    COPIES ||--o{ LOANS : conserva
    USERS ||--o{ LOANS : recibe
```

Un libro es la ficha bibliográfica; un ejemplar es una copia física con propietario. La disponibilidad se calcula de las copias activas, nunca de datos del navegador. Un libro sin ejemplares puede existir, pero no se puede prestar.

```mermaid
stateDiagram-v2
    [*] --> Pendiente: solicitud válida
    Pendiente --> Rechazada: rechazo o aprobación de otra solicitud
    Pendiente --> PrestamoActivo: aprobación y entrega
    PrestamoActivo --> Devuelto: recepción confirmada
```

La aprobación registra simultáneamente préstamo y entrega y marca el ejemplar como prestado. Se realiza en BEGIN IMMEDIATE para serializar escrituras; el índice único es una segunda barrera. Las otras solicitudes pendientes del ejemplar se rechazan automáticamente. La devolución actualiza préstamo y disponibilidad en una sola transacción. Si hay error, se revierte todo.

Para retirar una ficha no debe tener préstamos activos. Se archivan sus ejemplares y rechazan solicitudes pendientes. Para retirar una copia se exige disponible y propiedad o rol administrador. El historial conserva títulos y relaciones; no se eliminan filas referenciadas. La interfaz solicita confirmación.

Seguridad: PDO preparado; rol recuperado desde servidor; registro público solo student; sesiones HttpOnly, SameSite y Secure con HTTPS; regeneración de identificador; CSRF en todos los POST; escape de datos antes de HTML; hashes de contraseña; BD fuera de raíz web; no hay carga de archivos ni credenciales de terceros. El servidor integrado es solo para desarrollo académico.

Arquitectura: navegador → public/api.php (sesión/CSRF/respuesta) → app/actions.php (reglas/permisos) → app/bootstrap.php (PDO) → SQLite.
