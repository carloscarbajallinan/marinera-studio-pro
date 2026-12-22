from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any


class AuditDecision(str, Enum):
    APPROVED = "APPROVED_FOR_IMAGE_PROCESSING"
    NEEDS_REVISION = "NEEDS_REVISION"
    NEEDS_HUMAN_REVIEW = "NEEDS_HUMAN_REVIEW"


class ViolationSeverity(str, Enum):
    HARD = "HARD"
    SOFT = "SOFT"
    UNCERTAINTY = "UNCERTAINTY"


@dataclass(frozen=True)
class PromptSubmission:
    prompt_id: str
    version: int
    prompt_text: str
    author_agent: str = "prompt-author-agent"
    context: dict[str, Any] = field(default_factory=dict)
    submitted_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    @property
    def content_hash(self) -> str:
        return hashlib.sha256(self.prompt_text.strip().encode("utf-8")).hexdigest()[:16]


@dataclass(frozen=True)
class RuleViolation:
    rule_id: str
    rule_name: str
    severity: ViolationSeverity
    evidence: str
    remediation: str


@dataclass(frozen=True)
class ScoreBreakdown:
    business_rules_compliance: float
    physical_clarity: float
    identity_preservation: float
    executability: float

    @property
    def total(self) -> float:
        return round(
            self.business_rules_compliance
            + self.physical_clarity
            + self.identity_preservation
            + self.executability,
            2,
        )


@dataclass
class AuditResult:
    prompt_id: str
    version: int
    prompt_hash: str
    decision: AuditDecision
    score: float
    confidence: float
    breakdown: ScoreBreakdown
    violations: list[RuleViolation] = field(default_factory=list)
    human_review_tags: list[str] = field(default_factory=list)
    uncertainty_questions: list[str] = field(default_factory=list)
    can_process_images: bool = False
    markdown_feedback: str = ""
    approval_certificate: dict[str, Any] | None = None
    audited_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
