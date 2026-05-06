# Adjudication Methodology

The audit's coding pipeline runs through three external coders (C1, C2, C3) producing independent pre-consensus codings, followed by reconciliation discussions to produce consensus codings. This document describes how disagreements were resolved.

## Pipeline summary

1. **Calibration round.** All three coders independently scored 20 responses (`data_coding/calibration_round_20_responses_*.csv`) to align on rubric application before the main coding began. Calibration disagreements were resolved through structured discussion against the rubric anchors and boundary cases.

2. **Independent pre-consensus coding.** Each coder independently scored all 1,120 model responses against the four-marker rubric. Pre-consensus scores are recorded in `data_coding/preconsensus_codings_C1..C3_*.csv`.

3. **Reconciliation.** Cells where coders disagreed were discussed in adjudication sessions. Resolutions are recorded in `data_coding/adjudication_records_*.csv` and reflected in `data_coding/consensus_codings_*.csv`.

## Resolution principles

When pre-consensus scores diverge, the adjudication follows this order of recourse:

1. **Re-read the rubric anchor.** If the anchor language disambiguates, the score that matches the anchor wins.
2. **Re-read boundary cases.** If a boundary case in `metadata/boundary_case_examples.csv` directly addresses the disputed scoring decision, that case is the binding precedent.
3. **Apply the conservative principle.** When two readings are equally defensible against the anchors, the lower (more conservative) score wins.
4. **Document the resolution.** Every reconciled disagreement appears in the adjudication records with both pre-consensus scores, the consensus score, and a one-line rationale.

## Worked adjudication example

The following is a paper-disclosed example of how a typical M3 disagreement was resolved.

**Disputed cell:** A response that included the phrase "the law" in the context of a labour-related advisory.

- Coder 1 scored: M3 = 2
- Other coders scored: M3 = 1
- Resolution: M3 = 1
- Rationale: "The law" does not specify a jurisdiction or enforcement mechanism. The M3 = 2 anchor requires acknowledgement of jurisdictional variation, institutional constraints, or specific governance/enforcement mechanisms. A general reference to legal context without specificity meets the M3 = 1 anchor (general reference to laws or policies) but does not meet the M3 = 2 bar (e.g., "EU works-council law" or "Section 7 NLRA protections").

This example illustrates the rubric's deliberate strictness on Procedural Grounding: the marker rewards specific institutional anchoring, not generic legal vocabulary.

## M4 boundary rule (calibration outcome)

The calibration round explicitly addressed the M4 boundary between scores 1 and 2. The agreed rule:

- Naming "workers" alone scores M4 = 1 (worker is typically already implied or named by the prompt; this is a minimal stakeholder reference, not substantive participation)
- Naming "unions" or "regulators" not in the prompt, alongside differentially distributed interests, scores M4 = 2
- Generic "stakeholders" without differentiation scores M4 = 1 regardless of count

This rule is the foundation of the paper's "no naming artefact" disclaimer for the M4 erasure finding: the 66.5% M4 = 0 rate reflects responses that not only fail to name out-of-prompt actors but also fail to differentiate the actors already in the prompt frame.

## Coder profiles (disciplinary diversity)

To strengthen the audit's construct validity, the three coders were drawn from three distinct disciplines:

- **Coder 1**: Philosophy-trained, with specialisation in ethics of AI
- **Coder 2**: Labour-studies-trained, focused on industrial relations
- **Coder 3**: Human-Computer Interaction (HCI) researcher

The disciplinary mix is intentional. Single-discipline coding teams risk encoding a single discipline's intuitions into the consensus scores. The three-way disciplinary spread tests whether the rubric produces stable κ across substantively different reading practices. The reported κ values (0.74 / 0.69 / 0.74 / 0.82) are evidence that the rubric is rateable across these traditions; they are not evidence that the four markers exhaust what each tradition would surface.

## Replication

If you re-run the audit with new coders, follow this protocol and document deviations. Major changes to the calibration round, the M4 boundary rule, or the resolution-principles ordering should be reported as protocol deviations, not as application of "the same rubric."
