# Pantallas y navegación — Semana 1

Verificación de interfaz: 18/11/2026, Chromium Headless; viewport de escritorio 1440 × 1000 y móvil 390 × 844. Catálogo, ficha y formulario revisados sin desbordamiento horizontal. Se usan fuentes de sistema para comprobar que la app siga legible sin Google Fonts. No se afirma prueba en teléfono físico.

| Pantalla habilitada | Acción principal | Estado de error / protección | Evidencia |
| --- | --- | --- | --- |
| Catálogo | Buscar por título/autor, filtrar y abrir ficha | Mensaje sin coincidencias | [Escritorio](evidencias/semana1-catalogo-escritorio.png), [móvil](evidencias/semana1-catalogo-movil.png) |
| Detalle | Consultar libro, ejemplares y disponibilidad | Libro inexistente; sin ejemplares; alta requiere sesión | [Móvil](evidencias/semana1-detalle-movil.png); [captura previa](evidencias/detalle.jpg) |
| Alta de ficha | Capturar título, autor, género y descripción | Campos obligatorios y título/autor duplicados | [Escritorio](evidencias/semana1-alta-escritorio.png), [móvil](evidencias/semana1-alta-movil.png) |
| Acceso / registro | Iniciar sesión o crear estudiante | Credenciales incorrectas; correo inválido/duplicado; contraseña débil | Casos HTTP T03/T06 y de interfaz UI05 |
| Alta de ejemplar | Agregar una copia propia a una ficha | Requiere sesión; condición validada | Implementada en ficha; no se presenta como edición/baja |

Las capturas originales del 17/11, `catalogo.jpg` y `detalle.jpg`, se conservan. Las nuevas capturas muestran la app real con datos sintéticos, sin contraseñas ni claves.

## Recorrido actual

Catálogo → búsqueda → ficha. Acceso/registro → alta de libro → ficha → alta de ejemplar. Salir vuelve al acceso público.

## Pantallas de etapas posteriores

Edición/bajas, panel de solicitudes/préstamos y diálogos de aprobación/devolución corresponden a las revisiones del 26/11 y 03/12. Sus objetivos están en las historias y el modelo; todavía no se presentan como vistas habilitadas en Semana 1.

Para pasos y resultados reales, consultar [la verificación](evidencias/semana1-verificacion.md).
