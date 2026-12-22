from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from .linter import DeterministicLinter
from .markdown_formatter import format_audit_markdown
from .models import (
    AuditDecision,
    AuditResult,
    PromptSubmission,
    ScoreBreakdown,
    ViolationSeverity,
)


@dataclass(frozen=True)
class SemanticAssessment:
    """Optional Layer-2 semantic judge output (can be backed by Gemini or heuristic)."""

    clarity_ratio: float  # 0.0 to 1.0
    identity_ratio: float  # 0.0 to 1.0
    executability_ratio: float  # 0.0 to 1.0
    confidence: float  # 0.0 to 1.0
    notes: list[str]
    uncertainty_questions: list[str]


SemanticEvaluator = Callable[[PromptSubmission, dict[str, Any]], SemanticAssessment]


def default_semantic_evaluator(
    submission: PromptSubmission, ruleset: dict[str, Any]
) -> SemanticAssessment:
    """Deterministic fallback semantic evaluator when no external LLM judge is attached."""
    text = submission.prompt_text.strip()
    words = text.split()
    word_count = len(words)

    clarity = 1.0 if 20 <= word_count <= 220 else (0.7 if word_count >= 10 else 0.4)
    identity = 1.0 if any(k in text.lower() for k in ("intact", "misma pose", "mismo tamaño", "sin alterar")) else 0.65
    executability = 1.0 if any(k in text.lower() for k in ("fondo", "luz", "sombra", "nitidez")) else 0.7

    confidence = 0.92
    questions: list[str] = []
    if word_count < 10:
        confidence = 0.55
        questions.append("El prompt es demasiado corto (<10 palabras); falta contexto para validar intención.")

    return SemanticAssessment(
        clarity_ratio=clarity,
        identity_ratio=identity,
        executability_ratio=executability,
        confidence=confidence,
        notes=[],
        uncertainty_questions=questions,
    )


class PromptAuditorAgent:
    """Audits, scores, emits Markdown feedback, escalates uncertainty, and gates image processing."""

    def __init__(
        self,
        ruleset: dict[str, Any],
        semantic_evaluator: SemanticEvaluator | None = None,
    ) -> None:
        self.ruleset = ruleset
        self.linter = DeterministicLinter(ruleset)
        self.semantic_evaluator = semantic_evaluator or default_semantic_evaluator

    def audit(self, submission: PromptSubmission) -> AuditResult:
        thresholds = self.ruleset["thresholds"]
        weights = self.ruleset["scoring_weights"]
        min_score = float(thresholds["min_approval_score"])
        min_conf = float(thresholds["min_confidence"])
        max_iter = int(thresholds["max_iterations"])

        lint_report = self.linter.lint(submission.prompt_text, submission.context)
        semantic = self.semantic_evaluator(submission, self.ruleset)

        hard_count = len(lint_report.hard_failures)
        soft_total = max(lint_report.soft_rules_total, 1)
        soft_ratio = lint_report.soft_rules_passed / soft_total

        # Business rules score (penalize hard failures heavily)
        biz_weight = float(weights["business_rules_compliance"])
        biz_score = max(0.0, biz_weight * soft_ratio - hard_count * 15.0)
        if hard_count == 0 and soft_ratio == 1.0:
            biz_score = biz_weight

        breakdown = ScoreBreakdown(
            business_rules_compliance=round(biz_score, 2),
            physical_clarity=round(float(weights["physical_clarity"]) * semantic.clarity_ratio, 2),
            identity_preservation=round(float(weights["identity_preservation"]) * semantic.identity_ratio, 2),
            executability=round(float(weights["executability"]) * semantic.executability_ratio, 2),
        )
        total_score = breakdown.total

        # Calibrate confidence: uncertainty triggers reduce confidence
        confidence = semantic.confidence
        if lint_report.uncertainty_flags:
            confidence = min(confidence, float(thresholds["uncertainty_floor"]) - 0.05)

        all_questions = lint_report.uncertainty_questions + semantic.uncertainty_questions
        tags: list[str] = []
        can_process = False
        cert: dict[str, Any] | None = None

        if confidence < min_conf or lint_report.uncertainty_flags:
            decision = AuditDecision.NEEDS_HUMAN_REVIEW
            tags.append("HUMAN_REVIEW_REQUIRED")
            if confidence < min_conf:
                tags.append("LOW_CONFIDENCE")
            if lint_report.uncertainty_flags:
                tags.append("RULE_OR_CONTEXT_AMBIGUITY")
        elif submission.version >= max_iter and (hard_count > 0 or total_score < min_score):
            decision = AuditDecision.NEEDS_HUMAN_REVIEW
            tags.extend(["HUMAN_REVIEW_REQUIRED", "MAX_ITERATIONS_REACHED"])
            all_questions.append(
                f"Se alcanzó el máximo de {max_iter} iteraciones sin cumplir todas las reglas (score={total_score})."
            )
        elif hard_count == 0 and total_score >= min_score:
            decision = AuditDecision.APPROVED
            can_process = True
            cert = {
                "status": AuditDecision.APPROVED.value,
                "prompt_id": submission.prompt_id,
                "approved_version": submission.version,
                "prompt_hash": submission.content_hash,
                "ruleset_id": self.ruleset["ruleset_id"],
                "score": total_score,
                "confidence": round(confidence, 2),
                "api_config": self.ruleset.get("api_config", {}),
            }
        else:
            decision = AuditDecision.NEEDS_REVISION

        result = AuditResult(
            prompt_id=submission.prompt_id,
            version=submission.version,
            prompt_hash=submission.content_hash,
            decision=decision,
            score=total_score,
            confidence=round(confidence, 2),
            breakdown=breakdown,
            violations=lint_report.violations,
            human_review_tags=tags,
            uncertainty_questions=all_questions,
            can_process_images=can_process,
            approval_certificate=cert,
        )
        result.markdown_feedback = format_audit_markdown(result, max_iterations=max_iter)
        return result


def append_audit_csv(
    csv_path: str | Path,
    run_id: str,
    result: AuditResult,
    submission: PromptSubmission,
) -> None:
    """Append an audit record compatible with Colab V6.3 auditoria_prompts_linter.csv."""
    path = Path(csv_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    headers = [
        "run_id",
        "timestamp",
        "prompt_id",
        "prompt_version",
        "decision",
        "score",
        "confidence",
        "can_process_images",
        "violations",
        "human_review_tags",
        "prompt_hash",
    ]
    row = [
        run_id,
        result.audited_at,
        result.prompt_id,
        f"v{result.version}",
        result.decision.value,
        result.score,
        result.confidence,
        result.can_process_images,
        "; ".join(f"{v.rule_id}:{v.severity.value}" for v in result.violations) or "NINGUNA",
        "; ".join(result.human_review_tags) or "NINGUNA",
        submission.content_hash,
    ]
    with path.open("a", newline="", encoding="utf-8-sig") as fh:
        writer = csv.writer(fh)
        if not exists:
            writer.writerow(headers)
        writer.writerow(row)
