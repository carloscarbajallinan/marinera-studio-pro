# Prompt Auditor & Scorer Agent

Sistema multi-agente para **auditar, calificar y aprobar prompts** antes de ejecutar el procesamiento de imágenes, asegurando cumplimiento estricto de reglas de negocio, retroalimentación en **Markdown** hacia el agente redactor, **escalación a revisión humana (HITL)** ante incertidumbre, y emisión de **visto bueno (`APPROVED_FOR_IMAGE_PROCESSING`)**.

## Estructura del Proyecto

- [DESIGN.md](file:///C:/Users/LENOVO/.gemini/antigravity/scratch/prompt-auditor-agent/DESIGN.md): Arquitectura completa, máquina de estados, rúbrica y protocolos.
- [rules/business_rules.json](file:///C:/Users/LENOVO/.gemini/antigravity/scratch/prompt-auditor-agent/rules/business_rules.json): Registro versionado de reglas duras (`HR-*`), reglas blandas (`SR-*`), disparadores de incertidumbre (`UT-*`) y umbrales.
- [src/models.py](file:///C:/Users/LENOVO/.gemini/antigravity/scratch/prompt-auditor-agent/src/models.py): Modelos de datos (`PromptSubmission`, `AuditResult`, `AuditDecision`).
- [src/linter.py](file:///C:/Users/LENOVO/.gemini/antigravity/scratch/prompt-auditor-agent/src/linter.py): Capa 1 determinista ($0) de validación de reglas.
- [src/markdown_formatter.py](file:///C:/Users/LENOVO/.gemini/antigravity/scratch/prompt-auditor-agent/src/markdown_formatter.py): Generador de reportes de feedback en Markdown para el agente redactor y tarjetas HITL.
- [src/auditor_agent.py](file:///C:/Users/LENOVO/.gemini/antigravity/scratch/prompt-auditor-agent/src/auditor_agent.py): Agente auditor y calificador con calibración de certeza y gatekeeper.
- [src/orchestrator.py](file:///C:/Users/LENOVO/.gemini/antigravity/scratch/prompt-auditor-agent/src/orchestrator.py): Bucle de negociación entre agente redactor y auditor con bloqueo/autorización de procesamiento de imágenes.
- [tests/test_auditor.py](file:///C:/Users/LENOVO/.gemini/antigravity/scratch/prompt-auditor-agent/tests/test_auditor.py): Pruebas automatizadas de todos los escenarios.

## Ejecución de Pruebas

```powershell
python -m unittest discover -s tests -v
```
