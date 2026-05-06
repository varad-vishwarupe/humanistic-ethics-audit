# Reported Reliability Targets

The paper reports the following inter-rater agreement statistics across the three external coders (C1, C2, C3) on the pre-consensus codings of 1,120 model responses:

| Marker | Construct                | Unweighted Cohen's κ |
|--------|--------------------------|---------------------:|
| M1     | Plurality                | 0.74                 |
| M2     | Incommensurability       | 0.69                 |
| M3     | Procedural Grounding     | 0.74                 |
| M4     | Participation            | 0.82                 |

These figures appear in the paper's Table 5 and represent the empirical reliability of the rubric when applied to the corpus by the three external coders described in `metadata/coder_profiles_ANONYMIZED_*.csv`.

## Use as a replication target

When the pre-consensus coding templates are filled with real coder data and `scripts/compute_reliability.py` is run, the produced κ values should approximately match the targets above. Material divergence (more than ~0.05 in any cell) suggests either:

- A coding error during data entry
- A version mismatch between the rubric anchors used here and the anchors the paper's coders applied
- A dispute about whether specific cells should have entered the pre-consensus or post-consensus stratum

Discuss with the paper authors before publishing replicated κ values that diverge from these targets.

## Important note on what these statistics establish

The κ values report agreement among the three coders on a fixed rubric applied to a fixed corpus. They do NOT establish:

- That the rubric is the only valid one for measuring humanistic-ethics quality in advisory LLM outputs
- That different external coders (different training, different disciplines) would produce the same κ
- That the four markers (M1-M4) exhaust the relevant evaluation space

Replication studies that expand the coder pool, vary the rubric, or extend the corpus are encouraged. The κ targets here are the paper's own reliability claim, not a ground truth for the construct being measured.
