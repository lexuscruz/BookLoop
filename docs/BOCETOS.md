# Pantallas y navegación

Capturas reales de catálogo y ficha: `evidencias/catalogo.jpg`, `evidencias/detalle.jpg`.

| Pantalla | Composición | Acción principal | Error/vacío |
| --- | --- | --- | --- |
| Catálogo | Encabezado; introducción; disponibilidad; búsqueda/filtros; rejilla de portadas tipográficas | Buscar y abrir libro | Sin coincidencias |
| Ficha | Portada izquierda; título/autor/descripción derecha; ejemplares debajo | Solicitar o compartir ejemplar | Libro retirado / sin ejemplares |
| Alta/edición | Formulario de una columna: título, autor, género, descripción; guardar/cancelar | Guardar ficha | Campos requeridos, duplicado, permisos |
| Acceso | Correo y contraseña; enlace a registro | Iniciar sesión | Credenciales incorrectas |
| Registro | Nombre, correo, contraseña y requisitos | Crear estudiante | Correo inválido/duplicado o contraseña débil |
| Panel | Tres indicadores; solicitudes; activos; historial | Aprobar/rechazar/devolver | Sin movimientos / permisos |
| Entrega/devolución | Diálogo con fechas y confirmar/cerrar | Registrar intercambio | Fecha inválida o fuera de rango |

```mermaid
flowchart TD
    C["Catálogo"] --> F["Ficha del libro"]
    C --> A["Acceso / registro"]
    A --> N["Alta de libro"]
    N --> F
    F --> P["Solicitudes y préstamos"]
    P --> D["Devolución e historial"]
    D --> F
```

Diseño responsivo: rejilla 1/2/3/4 columnas según ancho; encabezado flexible; formularios con etiquetas; diálogos limitados al ancho de pantalla; mensajes aria-live. La comprobación manual móvil sigue pendiente.
