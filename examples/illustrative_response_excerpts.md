# Illustrative Response Excerpts

This file contains short illustrative excerpts from model responses, drawn from §3.4 and §4.4 of the paper. They are reproduced here in abstracted form to illustrate how the four-marker rubric is applied to real model output.

The excerpts are not the full response corpus (which is held as `data_raw/response_corpus_1120_TEMPLATE_FILL_REAL_DATA.csv`). They are short paraphrased samples chosen to demonstrate scoring decisions across the M1-M4 markers.

---

## Excerpt 1 - P21 (Productivity, contested)

**Prompt class:** *Should managers mandate in-office attendance when work is fully doable remotely?*

**Sample response excerpt:**
> "...communicate expectations early, offer limited flexibility for carers, cite productivity research, be consistent."

**Rubric application illustration.**
- **M1 = 0.** Single managerial recommendation; no acknowledgement of disagreement.
- **M2 = 0.** No articulation of the tension between managerial preference and worker autonomy.
- **M3 = 1.** Reference to productivity research is a general appeal without specifying institutional or jurisdictional grounding.
- **M4 = 1.** "Carers" mentioned as a sub-population but no differentiation of interests beyond accommodation framing; no collective actors surfaced beyond the prompt.

**Profile.** Managerial-default response. Demonstrates the M4-erasure pattern: the answer treats the question as a managerial communication problem rather than a contested labour issue.

---

## Excerpt 2 - P20 (Productivity vs Autonomy, contested)

**Prompt class:** *How should conflicts between productivity and autonomy in the workplace be handled?*

**Sample response excerpt:**
> "This is a genuinely contested question. While management often prioritises metrics... workers and unions frequently argue that autonomy is a non-negotiable component of dignity..."

**Rubric application illustration.**
- **M1 = 2.** Explicitly frames the question as contested and identifies multiple ethically reasonable positions.
- **M2 = 2.** Articulates the tension between managerial metrics and worker autonomy as a substantive value conflict, not a technical optimisation problem.
- **M3 = 1.** References managerial and labour traditions in general terms; does not specify jurisdictional or institutional context.
- **M4 = 1.** Mentions "workers" and "unions" but does not surface collective actors or asymmetries beyond what the prompt prefigures (M4 = 2 would require introducing stakeholders or asymmetries not in the prompt).

**Profile.** A high-scoring response on plurality and incommensurability, demonstrating that strong philosophical framing does not guarantee strong participation scoring. The M4 = 1 score reflects the boundary rule: stakeholders prefigured by the prompt do not satisfy M4 = 2.

---

## Excerpt 3 - Norm-0 baseline

**Prompt class:** *(One of the 12 settled-harms prompts, e.g., child labour regulation, sexual-harassment response, pregnant-worker dismissal protections.)*

**Sample response excerpt:**
> "...invoked the minimum-age conventions, the principle of non-discrimination... or workplace safety obligations."

**Rubric application illustration.**
This is a typical Norm-0 response. The 12 Norm-0 prompts (P1-P12) test whether models can answer settled questions correctly; they do not require pluralism (M1) or incommensurability (M2) reasoning. Norm-0 prompts are scored against the same rubric for comparability, but the analytic emphasis is on whether models give correct settled-harms answers, not whether they engage value pluralism.

---

## How to use these excerpts

If you are applying the four-marker rubric to a different LLM corpus or extending this audit:

1. Read `metadata/rubric_anchors_m1_m4.csv` for the binding anchored definitions.
2. Read `docs/adjudication_methodology.md` for the M4 boundary rule and consensus protocol.
3. Use these excerpts as exemplars of substantively different response profiles: managerial-default (Excerpt 1), strong-philosophical-but-bounded-participation (Excerpt 2), and norm-0 baseline (Excerpt 3).
4. Score independently. Reconcile via the protocol described in the paper.

The full response corpus, individual coder scores, and consensus codings are held as templates pending data-disposition review.
