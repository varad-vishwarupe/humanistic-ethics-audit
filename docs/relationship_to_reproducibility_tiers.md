# Relationship to the reproducibility-tiers framework

This repository is itself a worked example of the T1/T2/T3 disclosure framework proposed in *Vishwarupe et al. (2026), "Reproducibility Standards for Frontier AI Safety Claims"* (NeurIPS 2026, under review). The framework is operationalised at [github.com/varad-vishwarupe/reproducibility-tiers](https://github.com/varad-vishwarupe/reproducibility-tiers).

The audit's evidence base sits across two tiers, with no T3 material.

## T1 (public)

All artefacts in this repository EXCEPT the four 1,120-row data files. Specifically:

- The full prompt corpus (`data_raw/prompts_p1_p35.csv`)
- The complete four-marker rubric with anchored definitions (`metadata/rubric_anchors_m1_m4.csv`)
- The boundary-case worked examples (`metadata/boundary_case_examples.csv`)
- The model-access table identifying exactly which model variants and account tiers were used (`metadata/model_access_table_c1.csv`)
- Coder profiles (anonymised but disciplinarily disclosed)
- Reported descriptive tables 3, 4, 5, and Appendix C2 (the headline statistics from the paper)
- The 0.74 / 0.69 / 0.74 / 0.82 κ targets across M1-M4 (`metadata/reported_kappa_targets.md`)
- The 66.5% M4 erasure finding (`metadata/reported_m4_erasure.md`)
- Adjudication methodology with worked example (`docs/adjudication_methodology.md`)
- Worked consensus-coding rows from §4.4 of the paper (`examples/worked_consensus_rows.csv`)
- Illustrative response excerpts from §3.4 and §4.4 (`examples/illustrative_response_excerpts.md`)
- Validation, reliability, and reproduction scripts (`scripts/`)

A reviewer or researcher with this T1 material can:

- Replicate the prompt corpus exactly
- Apply the same rubric to a new evaluation
- Reproduce the descriptive tables from filled-in coder data
- Compute κ from a filled-in dual or triple coding
- Verify that the reported headline statistics are internally consistent

## T2 (controlled, not in this repository)

Four files remain as schema-only templates because they contain raw research data whose disposition has not been finalised:

- `data_raw/response_corpus_1120_TEMPLATE_FILL_REAL_DATA.csv` (1,120 actual model responses)
- `data_raw/session_logs_1120_TEMPLATE_FILL_REAL_DATA.csv` (collection-session metadata with timestamps)
- `data_coding/preconsensus_codings_C1..C3_TEMPLATE_FILL_REAL_DATA.csv` (each coder's independent scores)
- `data_coding/consensus_codings_TEMPLATE_FILL_REAL_DATA.csv`, `calibration_round_*.csv`, `adjudication_records_*.csv` (full-corpus consensus records)

The reasons these are T2 rather than T1:

1. **Vendor terms-of-service.** The responses were collected via web chat interfaces (ChatGPT, Claude, Gemini, DeepSeek). Bulk republication of the full response corpus may conflict with vendor TOS even when the responses themselves contain no proprietary information. Each vendor's policy is being reviewed before public release.

2. **Coder anonymity.** The three coders were recruited through academic networks under standard research-assistant terms. Per-coder pre-consensus score files would, in combination with the disclosed disciplinary backgrounds, risk re-identification in a small academic field. Coders are being consulted on disposition.

3. **Evolving model behaviour.** The audit captured model behaviour at a specific time window (late 2025 / early 2026). Re-releasing the response corpus without temporal anchoring risks misuse for "current" claims about model behaviour after model updates.

A controlled-disclosure pathway for T2 material is being established, likely through one of the qualified secure-review hosts described in `reproducibility-tiers/schemas/disclosure_tier.schema.json`. Researchers with a legitimate replication or audit interest should contact the corresponding author.

## T3 (not applicable)

No artefact supporting any claim in this paper is held in T3 (claim-restricted) state. Every claim made in the paper is either backed by T1-public evidence (the prompt corpus, rubric, boundary cases, descriptive tables) or by T2-controllable evidence (the response corpus and coder scores). No claim depends on evidence that cannot be reviewed at any tier.

This is the intended state for an interactional-evaluation audit: the methodology is fully public, and the underlying data is releasable under appropriate constraints rather than being indefinitely withheld.

## Why this matters

The paper proposes a normative framework (reproducibility-tiers) and then applies it to its own data. A paper that proposed three-tier disclosure but published its own headline empirical claims with neither T1 evidence nor T2 controlled review would be self-undermining; the audit would be making a procedural argument that its own practice cannot defend.

Releasing this repository at T1 (with T2 infrastructure ready for the held data) is the audit's walks-the-talk demonstration. The `scripts/` directory will produce the reported numbers from the (eventually) released T2 data; the rubric can be applied today by any researcher to any new evaluation; the boundary cases let new coders calibrate their own application; the κ and erasure targets give downstream replicators a sanity check.
