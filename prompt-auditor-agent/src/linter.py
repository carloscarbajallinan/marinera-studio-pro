from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from .models import RuleViolation, ViolationSeverity


@dataclass
class LinterReport:
    violations: list[RuleViolation]
    uncertainty_questions: list[str]
    soft_rules_passed: int
    soft_rules_total: int

    @property
    def hard_failures(self) -> list[RuleViolation]:
        return [v for v in self.violations if v.severity == ViolationSeverity.HARD]

    @property
    def soft_failures(self) -> list[RuleViolation]:
        return [v for v in self.violations if v.severity == ViolationSeverity.SOFT]

    @property
    def uncertainty_flags(self) -> list[RuleViolation]:
        return [
            v for v in self.violations if v.severity == ViolationSeverity.UNCERTAINTY
        ]


class DeterministicLinter:
    """Layer 1 zero-cost deterministic business-rule linter (Colab V6.3 aligned)."""

    def __init__(self, ruleset: dict[str, Any]) -> None:
        self.ruleset = ruleset

    def lint(
        self, prompt_text: str, context: dict[str, Any] | None = None
    ) -> LinterReport:
        ctx = context or {}
        violations: list[RuleViolation] = []
        uncertainty_questions: list[str] = []
        lowered = prompt_text.lower()

        for rule in self.ruleset.get("hard_rules", []):
            if self._is_rule_active_for_context(rule, ctx):
                self._check_rule(
                    rule, prompt_text, lowered, ViolationSeverity.HARD, violations
                )

        category_text = str(ctx.get("categoria", "")).lower()
        for rule in self.ruleset.get("conditional_rules", []):
            triggers = [t.lower() for t in rule.get("when_category_matches", [])]
            if category_text and any(t in category_text for t in triggers):
                sev = ViolationSeverity(rule.get("severity", "HARD"))
                self._check_rule(rule, prompt_text, lowered, sev, violations)

        soft_rules = self.ruleset.get("soft_rules", [])
        soft_passed = 0
        for rule in soft_rules:
            if self._check_soft_rule(rule, prompt_text, violations):
                soft_passed += 1

        for trigger in self.ruleset.get("uncertainty_triggers", []):
            self._check_uncertainty(trigger, lowered, violations, uncertainty_questions)

        return LinterReport(
            violations=violations,
            uncertainty_questions=uncertainty_questions,
            soft_rules_passed=soft_passed,
            soft_rules_total=len(soft_rules),
        )

    @staticmethod
    def _is_rule_active_for_context(
        rule: dict[str, Any], ctx: dict[str, Any]
    ) -> bool:
        flag = rule.get("requires_context_flag")
        if flag and not bool(ctx.get(flag, rule.get("default_when_missing", True))):
            return False
        proc = str(ctx.get("proceso", "")).lower()
        include_procs = [p.lower() for p in rule.get("when_process_matches", [])]
        if include_procs and not (proc and any(p in proc for p in include_procs)):
            return False
        exclude_procs = [p.lower() for p in rule.get("exclude_when_process_matches", [])]
        if exclude_procs and proc and any(p in proc for p in exclude_procs):
            return False
        return True

    def _check_rule(
        self,
        rule: dict[str, Any],
        prompt_text: str,
        lowered: str,
        severity: ViolationSeverity,
        violations: list[RuleViolation],
    ) -> None:
        rid = rule["id"]
        rname = rule["name"]
        remediation = rule["remediation"]

        for term in rule.get("forbidden_terms", []):
            if re.search(rf"\b{re.escape(term.lower())}\b", lowered):
                violations.append(
                    RuleViolation(
                        rule_id=rid,
                        rule_name=rname,
                        severity=severity,
                        evidence=f"Término prohibido detectado: '{term}'",
                        remediation=remediation,
                    )
                )

        for pattern in rule.get("forbidden_regex", []):
            match = re.search(pattern, prompt_text, flags=re.IGNORECASE)
            if match:
                violations.append(
                    RuleViolation(
                        rule_id=rid,
                        rule_name=rname,
                        severity=severity,
                        evidence=f"Patrón prohibido detectado: '{match.group(0)}'",
                        remediation=remediation,
                    )
                )

        max_occ = rule.get("max_occurrences")
        if max_occ:
            term = max_occ["term"]
            limit = int(max_occ["max_count"])
            count = len(re.findall(rf"\b{re.escape(term)}\b", prompt_text, flags=re.IGNORECASE))
            if count > limit:
                violations.append(
                    RuleViolation(
                        rule_id=rid,
                        rule_name=rname,
                        severity=severity,
                        evidence=f"Uso excesivo de '{term}': {count} ocurrencias (máximo permitido: {limit})",
                        remediation=remediation,
                    )
                )

        for group_pattern in rule.get("required_any_regex", []):
            if not re.search(group_pattern, prompt_text, flags=re.IGNORECASE):
                violations.append(
                    RuleViolation(
                        rule_id=rid,
                        rule_name=rname,
                        severity=severity,
                        evidence=f"Falta requisito obligatorio (patrón esperado: `{group_pattern}`)",
                        remediation=remediation,
                    )
                )

    def _check_soft_rule(
        self,
        rule: dict[str, Any],
        prompt_text: str,
        violations: list[RuleViolation],
    ) -> bool:
        for pattern in rule.get("recommended_regex", []):
            if not re.search(pattern, prompt_text, flags=re.IGNORECASE):
                violations.append(
                    RuleViolation(
                        rule_id=rule["id"],
                        rule_name=rule["name"],
                        severity=ViolationSeverity.SOFT,
                        evidence=f"No se encontró referencia recomendada (`{pattern}`)",
                        remediation=rule["remediation"],
                    )
                )
                return False
        return True

    def _check_uncertainty(
        self,
        trigger: dict[str, Any],
        lowered: str,
        violations: list[RuleViolation],
        questions: list[str],
    ) -> None:
        tid = trigger["id"]
        tname = trigger["name"]
        reason = trigger["reason"]

        for pair in trigger.get("conflict_pairs", []):
            if all(p.lower() in lowered for p in pair):
                violations.append(
                    RuleViolation(
                        rule_id=tid,
                        rule_name=tname,
                        severity=ViolationSeverity.UNCERTAINTY,
                        evidence=f"Coexistencia conflictiva de términos: {pair}",
                        remediation="Requiere confirmación humana para resolver la ambigüedad de encuadre/sujeto.",
                    )
                )
                questions.append(
                    f"[{tid}] Se detectaron términos potencialmente contradictorios {pair}. ¿Cuál debe prevalecer para este lote?"
                )

        for term in trigger.get("ambiguous_terms", []):
            if term.lower() in lowered:
                violations.append(
                    RuleViolation(
                        rule_id=tid,
                        rule_name=tname,
                        severity=ViolationSeverity.UNCERTAINTY,
                        evidence=f"Instrucción vaga o subjetiva: '{term}' ({reason})",
                        remediation="Reemplazar por criterios físicos observables o solicitar validación humana.",
                    )
                )
                questions.append(
                    f"[{tid}] El prompt usa '{term}'. ¿Qué criterio visual exacto espera el negocio?"
                )
