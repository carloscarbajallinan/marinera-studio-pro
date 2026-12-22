# Prompt Auditor & Scorer Agent — Arquitectura y Diseño Técnico

## 1. Propósito del Sistema
Garantizar que todo prompt destinado a procesamiento/generación de imágenes cumpla estrictamente con las **reglas de negocio definidas** antes de consumir cómputo o APIs de imagen. El agente actúa como **Juez, Calificador y Gatekeeper**:
1. **Audita y Califica** el prompt frente a un registro versionado de reglas de negocio.
2. **Emite Feedback Estructurado en Markdown** dirigido al Agente Redactor (Prompt Author Agent).
3. **Espera e Itera** sobre la nueva versión del prompt (`v1 -> v2 -> ... -> vN`) hasta alcanzar el estándar óptimo.
4. **Escala a Revisión Humana (HITL)** etiquetando el prompt con `NEEDS_HUMAN_REVIEW` cuando existe incertidumbre o ambigüedad no resoluble automáticamente.
5. **Otorga el Visto Bueno (`APPROVED_FOR_IMAGE_PROCESSING`)** únicamente cuando se asegura que las instrucciones son las mejores posibles y cumplen todas las reglas.

---

## 2. Máquina de Estados del Flujo Multi-Agente

```mermaid
stateDiagram-v2
    [*] --> DRAFT_RECEIVED: Agente Redactor envía Prompt v1
    DRAFT_RECEIVED --> LAYER1_LINTER: Validación Determinista ($0)
    LAYER1_LINTER --> LAYER2_SEMANTIC: Evaluación Semántica + Confianza
    LAYER2_SEMANTIC --> EVALUATE_GATE: Calcular Score y Certeza

    EVALUATE_GATE --> NEEDS_REVISION: Score < Umbral o Regla Dura Fallida\n(Confianza >= Umbral Certeza, iter < max)
    NEEDS_REVISION --> WAIT_NEW_VERSION: Enviar Feedback Markdown al Agente Redactor
    WAIT_NEW_VERSION --> DRAFT_RECEIVED: Agente Redactor envía Prompt v(k+1)

    EVALUATE_GATE --> NEEDS_HUMAN_REVIEW: Incertidumbre (Confianza < Umbral)\no Conflicto de Reglas o iter >= max
    NEEDS_HUMAN_REVIEW --> [*]: Bloquear imágenes + Etiquetar para Humano

    EVALUATE_GATE --> APPROVED: Score >= Umbral Óptimo,\n0 Fallos Duros, Confianza >= Umbral
    APPROVED --> [*]: Visto Bueno -> Autorizar Procesamiento de Imágenes
```

---

## 3. Arquitectura de Auditoría en Dos Capas

### Capa 1: Linter Determinista (Reglas Duras / Cero Alucinación)
Ejecuta comprobaciones rápidas y reproducibles sin costo de LLM:
- **Términos Prohibidos (`forbidden_terms`):** Detecta adjetivos subjetivos o ambiguos que desvían el resultado (ej. `"arena"`, `"crema"`, `"beige"`, `"cálido"` en lugar del HEX exacto `#E5E1DE`; o porcentajes rígidos como `"85%"`).
- **Requisitos Obligatorios (`required_patterns`):** Verifica presencia de anclas críticas (ej. código HEX `#E5E1DE`, preservación de pose/encuadre).
- **Contradicciones Estructurales:** Detecta instrucciones opuestas dentro del mismo prompt (ej. pedir *"cuerpo completo"* cuando la regla indica *"no inventar extremidades en encuadres cortados"*).

### Capa 2: Juez Semántico & Calificador de Confianza
Evalúa el significado, claridad física, completitud y ausencia de ambigüedad:
- **Rúbrica Ponderada (0 a 100 puntos):**
  - Cumplimiento de Reglas de Negocio (40%)
  - Claridad Física y Ausencia de Tecnicismos Confusos (25%)
  - Preservación de Identidad / Anti-Alucinación (20%)
  - Especificidad y Ejecutabilidad para Modelo de Imagen (15%)
- **Calibración de Certeza (`confidence` de 0.0 a 1.0):**
  - El auditor reporta qué tan seguro está de su veredicto.
  - Si `confidence < 0.75` (configurable) o hay ambigüedad entre reglas de negocio y el caso de entrada, **NO adivina**: activa automáticamente la etiqueta `NEEDS_HUMAN_REVIEW`.

---

## 4. Protocolo de Feedback en Markdown (Auditor → Agente Redactor)

Cada ronda genera un documento Markdown estándar con:
- **Metadatos:** `prompt_id`, `version`, `decision`, `score/100`, `confidence`.
- **Resumen Ejecutivo:** Por qué fue rechazado, escalado o aprobado.
- **Violaciones Detectadas (Reglas Duras y Blandas):** Tabla con `Regla ID`, `Severidad`, `Evidencia en el Prompt`, `Acción Correctiva Exacta`.
- **Instrucciones para la Siguiente Versión:** Checklist accionable en lenguaje directo.
- **Estado de Espera:** Indicador explícito de `WAITING_FOR_PROMPT_V{N+1}` cuando aplica.

---

## 5. Protocolo de Etiquetado Human-in-the-Loop (HITL)

Cuando el auditor no tiene certeza suficiente:
- **Estado:** `NEEDS_HUMAN_REVIEW`
- **Etiquetas:** `["HUMAN_REVIEW_REQUIRED", "LOW_CONFIDENCE" | "RULE_CONFLICT" | "MAX_ITERATIONS_REACHED"]`
- **Bloqueo:** `can_process_images = False` (candado duro).
- **Payload para el Humano:** Incluye el prompt actual, las dudas específicas del auditor (preguntas concretas que el humano debe responder) y las reglas involucradas.

---

## 6. Criterio de Visto Bueno (`APPROVED_FOR_IMAGE_PROCESSING`)

El visto bueno **solo** se emite cuando se cumplen simultáneamente las 4 condiciones:
1. `hard_failures == 0` (ninguna regla innegociable violada).
2. `score >= min_approval_score` (por defecto `90/100`, asegurando las mejores instrucciones posibles).
3. `confidence >= min_confidence` (por defecto `0.80`).
4. `can_process_images = True` y emisión del token/certificado de aprobación con hash del prompt auditado (para garantizar que el procesador de imágenes ejecute exactamente la versión aprobada y no otra).
