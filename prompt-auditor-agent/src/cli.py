"""CLI entrypoint for PromptAuditorAgent (Quality Gate for Marinera Power)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .auditor_agent import PromptAuditorAgent, append_audit_csv
from .models import PromptSubmission
from .orchestrator import load_ruleset

DEFAULT_RULES = Path(__file__).resolve().parent.parent / "rules" / "business_rules.json"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit and score a Marinera Power image prompt.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--prompt", help="Prompt text to audit.")
    group.add_argument("--prompt-file", help="Path to UTF-8 text file containing the prompt.")
    parser.add_argument("--prompt-id", default="marinera-prompt", help="Identifier for the prompt.")
    parser.add_argument("--version", type=int, default=1, help="Prompt version number.")
    parser.add_argument("--rules", default=str(DEFAULT_RULES), help="Path to business_rules.json.")
    parser.add_argument("--csv", help="Optional CSV path to append audit log.")
    parser.add_argument("--run-id", default="cli-run", help="Run identifier for CSV logging.")
    parser.add_argument("--markdown", action="store_true", help="Print Markdown feedback instead of JSON.")
    args = parser.parse_args(argv)

    prompt_text = (
        Path(args.prompt_file).read_text(encoding="utf-8")
        if args.prompt_file
        else args.prompt
    )
    ruleset = load_ruleset(args.rules)
    auditor = PromptAuditorAgent(ruleset)
    submission = PromptSubmission(
        prompt_id=args.prompt_id,
        version=args.version,
        prompt_text=prompt_text,
    )
    result = auditor.audit(submission)

    if args.csv:
        append_audit_csv(args.csv, args.run_id, result, submission)

    if args.markdown:
        print(result.markdown_feedback)
    else:
        payload = {
            "prompt_id": result.prompt_id,
            "version": result.version,
            "decision": result.decision.value,
            "can_process_images": result.can_process_images,
            "score": result.score,
            "confidence": result.confidence,
            "violations": [
                {
                    "rule_id": v.rule_id,
                    "rule_name": v.rule_name,
                    "severity": v.severity.value,
                    "evidence": v.evidence,
                    "remediation": v.remediation,
                }
                for v in result.violations
            ],
            "human_review_tags": result.human_review_tags,
            "markdown_feedback": result.markdown_feedback,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))

    return 0 if result.can_process_images else 2


if __name__ == "__main__":
    sys.exit(main())
