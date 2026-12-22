from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Protocol

from .auditor_agent import PromptAuditorAgent
from .models import AuditDecision, AuditResult, PromptSubmission


class PromptAuthorAgent(Protocol):
    """Any external or LLM agent capable of revising a prompt from Markdown feedback."""

    def revise_prompt(
        self, previous_prompt: str, markdown_feedback: str, next_version: int
    ) -> str | None:
        """Return the revised prompt text, or None if waiting asynchronously."""
        ...


@dataclass
class PipelineOutcome:
    prompt_id: str
    final_decision: AuditDecision
    can_process_images: bool
    final_prompt: str
    final_version: int
    approval_certificate: dict[str, Any] | None
    human_review_tags: list[str]
    history: list[AuditResult] = field(default_factory=list)
    image_processing_result: Any = None


def load_ruleset(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as fh:
        return json.load(fh)


class PromptAuditOrchestrator:
    """Coordinates Author <-> Auditor Markdown loop, HITL escalation, and image-processing gate."""

    def __init__(
        self,
        auditor: PromptAuditorAgent,
        image_processor: Callable[[str, dict[str, Any]], Any] | None = None,
    ) -> None:
        self.auditor = auditor
        self.image_processor = image_processor

    def run(
        self,
        prompt_id: str,
        initial_prompt: str,
        author_agent: PromptAuthorAgent,
        context: dict[str, Any] | None = None,
    ) -> PipelineOutcome:
        max_iterations = int(self.auditor.ruleset["thresholds"]["max_iterations"])
        history: list[AuditResult] = []
        current_prompt = initial_prompt
        version = 1

        while version <= max_iterations:
            submission = PromptSubmission(
                prompt_id=prompt_id,
                version=version,
                prompt_text=current_prompt,
                context=context or {},
            )
            result = self.auditor.audit(submission)
            history.append(result)

            if result.decision == AuditDecision.APPROVED:
                proc_output = None
                if self.image_processor and result.approval_certificate:
                    proc_output = self.image_processor(
                        current_prompt, result.approval_certificate
                    )
                return PipelineOutcome(
                    prompt_id=prompt_id,
                    final_decision=result.decision,
                    can_process_images=True,
                    final_prompt=current_prompt,
                    final_version=version,
                    approval_certificate=result.approval_certificate,
                    human_review_tags=[],
                    history=history,
                    image_processing_result=proc_output,
                )

            if result.decision == AuditDecision.NEEDS_HUMAN_REVIEW:
                return PipelineOutcome(
                    prompt_id=prompt_id,
                    final_decision=result.decision,
                    can_process_images=False,
                    final_prompt=current_prompt,
                    final_version=version,
                    approval_certificate=None,
                    human_review_tags=result.human_review_tags,
                    history=history,
                )

            # NEEDS_REVISION -> deliver Markdown feedback and wait for next prompt version
            next_version = version + 1
            revised = author_agent.revise_prompt(
                previous_prompt=current_prompt,
                markdown_feedback=result.markdown_feedback,
                next_version=next_version,
            )
            if revised is None:
                return PipelineOutcome(
                    prompt_id=prompt_id,
                    final_decision=AuditDecision.NEEDS_HUMAN_REVIEW,
                    can_process_images=False,
                    final_prompt=current_prompt,
                    final_version=version,
                    approval_certificate=None,
                    human_review_tags=["HUMAN_REVIEW_REQUIRED", "AUTHOR_TIMEOUT_OR_PAUSED"],
                    history=history,
                )
            current_prompt = revised
            version = next_version

        last = history[-1]
        return PipelineOutcome(
            prompt_id=prompt_id,
            final_decision=AuditDecision.NEEDS_HUMAN_REVIEW,
            can_process_images=False,
            final_prompt=current_prompt,
            final_version=last.version,
            approval_certificate=None,
            human_review_tags=["HUMAN_REVIEW_REQUIRED", "MAX_ITERATIONS_REACHED"],
            history=history,
        )
