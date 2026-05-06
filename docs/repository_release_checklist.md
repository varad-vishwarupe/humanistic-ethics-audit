# Repository Release Checklist

## Minimum required before release
[ ] Raw response corpus contains 1,120 non-empty response_text values.
[ ] Every response has a matching session log.
[ ] Each of C1, C2, and C3 coding files contains 1,120 rows.
[ ] Consensus coding file contains 1,120 rows.
[ ] Calibration file contains the actual 20 response calibration sample, not only placeholder rows.
[ ] All coder scores are integers in {0,1,2}.
[ ] Coder profiles are anonymised but accurate.
[ ] Adjudication records are filled for all non-identical coder triples.
[ ] Model labels and timestamps are real, not reconstructed.
[ ] Aggregate descriptives reproduce the paper tables within rounding tolerance.
[ ] Reliability script reproduces Table 5.
[ ] Licence file is added.
[ ] Any model-output redistribution constraints are checked against provider terms.
