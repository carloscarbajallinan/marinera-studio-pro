---
description: Reglas operativas obligatorias siempre activas para este proyecto.
---

# Reglas Core del Proyecto (Always-On)

1. **Delegación automática:** Toda auditoría de >10 archivos o >2 carpetas debe delegarse a `invoke_subagent` (`research` / `flash`) o `run_workflow`.
2. **QA Read-Only obligatorio:** Ninguna tarea masiva se da por terminada sin verificación independiente de conteos, archivos y `exit_code === 0`.
3. **Anti-Complacencia:** Ante cualquier corrección humana, ejecutar primero verificación física en disco/Drive y responder con datos literales.
4. **Cero scripts desechables:** Toda lógica recurrente vive en `scripts/`; `scratch/` se limpia al cerrar cada hito.
5. **Encoding y Rutas:** Usar UTF-8 y normalización Unicode (`NFC`) en nombres de carpetas, JSON y CSVs.
6. **Entrega Visual HTML:** Todo dashboard o reporte HTML se sirve en `http://127.0.0.1:<puerto>/` y se verifica con el subagente `browser`.
