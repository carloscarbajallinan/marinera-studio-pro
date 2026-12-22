from __future__ import annotations

from .models import AuditDecision, AuditResult, ViolationSeverity


def format_audit_markdown(result: AuditResult, max_iterations: int) -> str:
    """Render structured Markdown feedback for the Author Agent or Human Reviewer."""
    lines: list[str] = [
        f"# Auditoría de Prompt `{result.prompt_id}` (v{result.version})",
        "",
        f"- **Decisión:** `{result.decision.value}`",
        f"- **Calificación Total:** **{result.score}/100**",
        f"- **Certeza del Auditor:** `{result.confidence:.2f}`",
        f"- **Hash del Prompt:** `{result.prompt_hash}`",
        f"- **Autorizado para Procesar Imágenes:** {'SI' if result.can_process_images else 'NO'}",
        "",
        "## Desglose de Calificación",
        "",
        "| Dimensión | Puntaje |",
        "| :--- | :---: |",
        f"| Cumplimiento de Reglas de Negocio | {result.breakdown.business_rules_compliance:.1f} |",
        f"| Claridad Física (Sin Tecnicismos) | {result.breakdown.physical_clarity:.1f} |",
        f"| Preservación de Identidad / Anti-Alucinación | {result.breakdown.identity_preservation:.1f} |",
        f"| Ejecutabilidad para Modelo de Imagen | {result.breakdown.executability:.1f} |",
        "",
    ]

    if result.violations:
        lines.extend(
            [
                "## Hallazgos y Violaciones Detectadas",
                "",
                "| Regla | Severidad | Evidencia | Acción Correctiva |",
                "| :--- | :---: | :--- | :--- |",
            ]
        )
        for v in result.violations:
            lines.append(
                f"| `{v.rule_id}` {v.rule_name} | **{v.severity.value}** | {v.evidence} | {v.remediation} |"
            )
        lines.append("")

    if result.decision == AuditDecision.NEEDS_REVISION:
        next_v = result.version + 1
        lines.extend(
            [
                f"## Instrucciones para el Agente Redactor (Esperando v{next_v} de {max_iterations})",
                "",
                "Corrige todos los hallazgos **HARD** y atiende las mejoras **SOFT** listadas arriba.",
                "No cambies el objetivo comercial del prompt ni agregues adjetivos subjetivos.",
                "",
                f"> **ESTADO:** `WAITING_FOR_PROMPT_V{next_v}` — Envía la nueva versión para re-auditoría.",
            ]
        )
    elif result.decision == AuditDecision.NEEDS_HUMAN_REVIEW:
        tags = ", ".join(f"`{t}`" for t in result.human_review_tags)
        lines.extend(
            [
                "## Escalación a Revisión Humana (HITL)",
                "",
                f"- **Etiquetas:** {tags}",
                "- **Motivo:** El auditor no tiene certeza suficiente o se alcanzó el límite de iteraciones sin convergencia.",
                "- **Acción:** Procesamiento de imágenes **BLOQUEADO** hasta visto bueno humano.",
                "",
                "### Preguntas para el Revisor Humano",
                "",
            ]
        )
        for q in result.uncertainty_questions or [
            "Confirmar si el prompt actual refleja fielmente la intención del negocio."
        ]:
            lines.append(f"- [ ] {q}")
    else:
        lines.extend(
            [
                "## Visto Bueno Emitido",
                "",
                "El prompt cumple con todas las reglas de negocio definidas, supera el umbral de calidad y tiene alta certeza.",
                "",
                "> **GATEKEEPER:** `APPROVED_FOR_IMAGE_PROCESSING` — Autorizado para ejecutar el pipeline de imágenes.",
            ]
        )

    return "\n".join(lines)
