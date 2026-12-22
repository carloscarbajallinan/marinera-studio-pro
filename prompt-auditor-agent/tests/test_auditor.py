from __future__ import annotations

import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.auditor_agent import (
    PromptAuditorAgent,
    SemanticAssessment,
    append_audit_csv,
)
from src.models import AuditDecision, PromptSubmission
from src.orchestrator import PromptAuditOrchestrator, load_ruleset


RULES_PATH = ROOT / "rules" / "business_rules.json"


class MockAuthorAgent:
    def __init__(self, responses: list[str]) -> None:
        self._responses = list(responses)
        self.received_feedback: list[str] = []

    def revise_prompt(
        self, previous_prompt: str, markdown_feedback: str, next_version: int
    ) -> str | None:
        self.received_feedback.append(markdown_feedback)
        if not self._responses:
            return None
        return self._responses.pop(0)


class TestPromptAuditorAgent(unittest.TestCase):
    def setUp(self) -> None:
        self.ruleset = load_ruleset(RULES_PATH)
        self.auditor = PromptAuditorAgent(self.ruleset)

    def test_compliant_v63_prompt_gets_approved_with_api_config(self) -> None:
        good_prompt = (
            "Imagen 1: Conserva exactamente la misma proporción, tamaño, postura, pose y encuadre original, sin inventar partes. "
            "Imagen 2: Copia el fondo gris claro liso #E5E1DE sin degradados ni viñetas. "
            "Sujeto intacto con sombra de contacto suave en la base y preserva la nitidez y textura del bordado."
        )
        called_with = []

        def fake_image_processor(prompt: str, cert: dict) -> str:
            called_with.append((prompt, cert))
            return "PROCESSED_OK"

        orchestrator = PromptAuditOrchestrator(
            self.auditor, image_processor=fake_image_processor
        )
        outcome = orchestrator.run(
            prompt_id="p-001",
            initial_prompt=good_prompt,
            author_agent=MockAuthorAgent([]),
            context={"categoria": "vestido", "usar_referencia": True},
        )

        self.assertEqual(outcome.final_decision, AuditDecision.APPROVED)
        self.assertTrue(outcome.can_process_images)
        self.assertIsNotNone(outcome.approval_certificate)
        self.assertEqual(
            outcome.approval_certificate["api_config"]["model"],
            "gemini-2.5-flash-image",
        )
        self.assertTrue(outcome.approval_certificate["api_config"]["canary_required"])
        self.assertEqual(outcome.image_processing_result, "PROCESSED_OK")
        self.assertEqual(len(called_with), 1)

    def test_real_colab_v6_prompt_violations_fixed_in_v2(self) -> None:
        # Mirrors actual Nuevo_Prompt_V6 issues found in Control_Total_Drive_V2
        v1_from_sheets = (
            "La prenda debe ocupar entre el 85% y 90% de la altura. "
            "Cambia el fondo por gris neutro cálido / arena suave (#E5E1DE). "
            "PROHIBIDO fondos blancos. PROHIBIDO estampar textos."
        )
        fixed_v2 = (
            "Imagen 1: Conserva la prenda intacta, misma postura y mismo encuadre original sin inventar partes. "
            "Imagen 2: Usa exactamente el fondo gris claro liso #E5E1DE. "
            "Agrega sombra suave en la base y preserva la nitidez y textura del bordado."
        )
        author = MockAuthorAgent([fixed_v2])
        orchestrator = PromptAuditOrchestrator(self.auditor)

        outcome = orchestrator.run(
            prompt_id="ID-163",
            initial_prompt=v1_from_sheets,
            author_agent=author,
            context={"categoria": "manto", "usar_referencia": True},
        )

        self.assertEqual(len(outcome.history), 2)
        self.assertEqual(outcome.history[0].decision, AuditDecision.NEEDS_REVISION)
        fb = author.received_feedback[0]
        self.assertIn("HR-01", fb)
        self.assertIn("HR-02", fb)
        self.assertIn("HR-05", fb)
        self.assertIn("HR-06", fb)
        self.assertIn("WAITING_FOR_PROMPT_V2", fb)
        self.assertEqual(outcome.final_decision, AuditDecision.APPROVED)
        self.assertTrue(outcome.can_process_images)

    def test_mannequin_de_pie_is_rejected_by_conditional_rule(self) -> None:
        mannequin_prompt = (
            "Imagen 1: Maniquí de pie con la misma pose, tamaño y encuadre original intacto. "
            "Imagen 2: Fondo #E5E1DE liso, sombra suave en la base y alta nitidez."
        )
        result = self.auditor.audit(
            PromptSubmission(
                prompt_id="ID-62",
                version=1,
                prompt_text=mannequin_prompt,
                context={"categoria": "maniquí", "usar_referencia": True},
            )
        )

        self.assertEqual(result.decision, AuditDecision.NEEDS_REVISION)
        self.assertFalse(result.can_process_images)
        self.assertTrue(any(v.rule_id == "CR-01" for v in result.violations))

    def test_uncertainty_triggers_human_review_tag_and_blocks_images(self) -> None:
        ambiguous_prompt = (
            "Imagen 1: Edita este maniquí mejorando su rostro, misma pose y mismo encuadre, hazlo bonito. "
            "Imagen 2: Fondo #E5E1DE liso con sombra y nitidez."
        )
        image_called = False

        def fake_processor(prompt: str, cert: dict) -> str:
            nonlocal image_called
            image_called = True
            return "SHOULD_NOT_RUN"

        orchestrator = PromptAuditOrchestrator(
            self.auditor, image_processor=fake_processor
        )
        outcome = orchestrator.run(
            prompt_id="p-003",
            initial_prompt=ambiguous_prompt,
            author_agent=MockAuthorAgent([]),
        )

        self.assertEqual(outcome.final_decision, AuditDecision.NEEDS_HUMAN_REVIEW)
        self.assertFalse(outcome.can_process_images)
        self.assertFalse(image_called)
        self.assertIn("HUMAN_REVIEW_REQUIRED", outcome.human_review_tags)
        self.assertIn("RULE_OR_CONTEXT_AMBIGUITY", outcome.human_review_tags)

    def test_low_confidence_and_csv_audit_logging(self) -> None:
        def uncertain_judge(submission: PromptSubmission, ruleset: dict) -> SemanticAssessment:
            return SemanticAssessment(
                clarity_ratio=0.9,
                identity_ratio=0.9,
                executability_ratio=0.9,
                confidence=0.62,
                notes=["Caso límite en categoría no cubierta."],
                uncertainty_questions=["¿Se permite cambiar la iluminación lateral en este SKU?"],
            )

        auditor = PromptAuditorAgent(self.ruleset, semantic_evaluator=uncertain_judge)
        sub = PromptSubmission(
            prompt_id="p-004",
            version=1,
            prompt_text="Imagen 1: Sujeto intacto, misma pose y mismo encuadre. Imagen 2: Fondo #E5E1DE, sombra y nitidez.",
        )
        result = auditor.audit(sub)
        self.assertEqual(result.decision, AuditDecision.NEEDS_HUMAN_REVIEW)
        self.assertIn("LOW_CONFIDENCE", result.human_review_tags)

        with tempfile.TemporaryDirectory() as tmp:
            csv_file = Path(tmp) / "auditoria_prompts_linter.csv"
            append_audit_csv(csv_file, "RUN_TEST_01", result, sub)
            with csv_file.open("r", encoding="utf-8-sig") as fh:
                rows = list(csv.DictReader(fh))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["prompt_id"], "p-004")
            self.assertEqual(rows[0]["decision"], "NEEDS_HUMAN_REVIEW")

    def test_hr07_blocks_ambiguous_1_to_1_and_hr08_blocks_img2_in_retoque(self) -> None:
        retoque_con_1a1_y_img2 = (
            "INSTRUCCIÓN MULTIMODAL DE REFERENCIA (1:1): "
            "Imagen 1: Mantén la misma pose y encuadre original intacto. "
            "Imagen 2: Fondo #E5E1DE liso, limpia la sombra del suelo con nitidez."
        )
        res = self.auditor.audit(
            PromptSubmission(
                prompt_id="ID-69",
                version=1,
                prompt_text=retoque_con_1a1_y_img2,
                context={"proceso": "2-Retoque IA", "usar_referencia": True},
            )
        )
        self.assertEqual(res.decision, AuditDecision.NEEDS_REVISION)
        rule_ids = {v.rule_id for v in res.violations}
        self.assertIn("HR-07", rule_ids)
        self.assertIn("HR-08", rule_ids)

        retoque_limpio = (
            "Imagen 1: Conserva exactamente la misma postura, tamaño y mismo encuadre original de la prenda intacta, sin inventar partes. "
            "Limpia y suaviza únicamente la mancha oscura en la base sobre el fondo #E5E1DE, "
            "manteniendo una sombra suave y alta nitidez en los bordados."
        )
        res_ok = self.auditor.audit(
            PromptSubmission(
                prompt_id="ID-69",
                version=2,
                prompt_text=retoque_limpio,
                context={"proceso": "2-Retoque IA", "usar_referencia": False},
            )
        )
        self.assertEqual(res_ok.decision, AuditDecision.APPROVED)
        self.assertTrue(res_ok.can_process_images)


if __name__ == "__main__":
    unittest.main()
