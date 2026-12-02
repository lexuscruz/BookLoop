# Evidencia técnica — preparación final

Preparación: 01/12/2026. PHP 8.4.28, Python 3.12 y PDO_SQLite.
Comando real: `python tests/integration.py --php php`.
Resultado: **65 aprobadas, 0 fallos**. Salida en semana3-pruebas-http.txt.

- Devolución por prestador y administrador: aprobada.
- Devolución por lector u otro estudiante: rechazada (403).
- Fecha inválida, futura o anterior a la entrega: rechazada; copia sigue prestada.
- Devolución repetida: rechazada (409).
- Devolución válida: fecha persistida, ejemplar disponible e historial conservado.
- Nuevo préstamo del mismo ejemplar devuelto: aprobado sin sobrescribir el historial.
- Archivo de ejemplar devuelto: conserva los préstamos anteriores.
- Salida de sesión: panel privado protegido de nuevo.
- PHP lint: cuatro archivos aprobados. JavaScript: comprobación de sintaxis aprobada.
- Whitespace: `git diff --check` aprobado.

La base de pruebas es temporal. No se guardan claves ni bases en Git. La transacción
BEGIN IMMEDIATE confirma fecha y disponibilidad juntas; el índice parcial de préstamos
activos permanece en el esquema. Los datos de la instalación de Bryan no se tocaron.

La suite histórica de Semana 2 también volvió a pasar sus 46 casos antes de integrar
los PR #2, #3 y #4 en develop. Cada PR conserva sus commits y su historial de revisión.

## Límites

La prueba de competidores usa un servidor PHP de un solo trabajador. No se presenta
como ensayo de carga multiproceso. La aplicación no pudo abrirse en el navegador de
este entorno: no hay verificación visual nueva ni capturas nuevas de esta etapa.
El archivo PRUEBAS.md contiene los pasos manuales todavía pendientes.
La ejecución de GitHub Actions y el estado del release se consultan en GitHub.
