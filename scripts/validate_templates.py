"""
validate_templates.py

Reports the fill state of every template CSV in this bundle. Use this to
distinguish between:

  - SCAFFOLDING ONLY: templates have rows but data fields are placeholders
  - PARTIALLY FILLED: some templates have real data, others are still placeholders
  - FULLY FILLED: all templates have real data and are reproducible

Usage:
    python scripts/validate_templates.py

This is complementary to validate_bundle.py (which checks structure) and
compute_reliability.py / reproduce_descriptives.py (which require filled
data to produce output).
"""

import csv
import sys
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]

PLACEHOLDER_MARKERS = {
    "FILL_WITH_REAL_DATA",
    "FILL_WITH_REAL_CONSENSUS_SCORE_0_1_2",
    "FILL_WITH_REAL_CODER_SCORE_0_1_2",
    "FILL_WITH_REAL_CAPTURED_RESPONSE",
    "FILL_ANONYMIZED_STAGE",
    "TEMPLATE",
    "REVIEW_AND_CONFIRM",
}


TEMPLATES = [
    ("data_raw/response_corpus_1120_TEMPLATE_FILL_REAL_DATA.csv",
     ["response_text"]),
    ("data_raw/session_logs_1120_TEMPLATE_FILL_REAL_DATA.csv",
     ["timestamp"]),
    ("data_coding/preconsensus_codings_C1_TEMPLATE_FILL_REAL_DATA.csv",
     ["M1", "M2", "M3", "M4"]),
    ("data_coding/preconsensus_codings_C2_TEMPLATE_FILL_REAL_DATA.csv",
     ["M1", "M2", "M3", "M4"]),
    ("data_coding/preconsensus_codings_C3_TEMPLATE_FILL_REAL_DATA.csv",
     ["M1", "M2", "M3", "M4"]),
    ("data_coding/consensus_codings_TEMPLATE_FILL_REAL_DATA.csv",
     ["M1", "M2", "M3", "M4"]),
    ("data_coding/calibration_round_20_responses_TEMPLATE_FILL_REAL_DATA.csv",
     ["M1", "M2", "M3", "M4"]),
    ("data_coding/adjudication_records_TEMPLATE_FILL_REAL_DATA.csv",
     ["adjudicator_decision"]),
]

CONFIRMED_FILLED = [
    "data_raw/prompts_p1_p35.csv",
    "metadata/rubric_anchors_m1_m4.csv",
    "metadata/boundary_case_examples.csv",
    "metadata/model_access_table_c1.csv",
    "metadata/reported_table3_model_marker_means.csv",
    "metadata/reported_table4_marker_distributions.csv",
    "metadata/reported_table5_reliability.csv",
    "metadata/reported_table_c2_variance.csv",
    "metadata/coder_profiles_ANONYMIZED_TEMPLATE_REVIEW_AND_CONFIRM.csv",
]


def is_placeholder_value(s: str) -> bool:
    s = s.strip()
    if not s:
        return False
    return any(m in s for m in PLACEHOLDER_MARKERS)


def check_template(rel_path: str, key_fields: list) -> dict:
    path = ROOT / rel_path
    if not path.exists():
        return {"path": rel_path, "exists": False}

    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    n = len(rows)
    placeholders = 0
    blanks = 0
    real_values = 0

    for row in rows:
        # Check if any value is a placeholder marker
        if any(is_placeholder_value(v) for v in row.values()):
            placeholders += 1
            continue
        # Check if all key fields are blank (template state)
        if all(not row.get(f, "").strip() for f in key_fields):
            blanks += 1
            continue
        real_values += 1

    state = "EMPTY"
    if real_values > 0 and placeholders == 0 and blanks == 0:
        state = "FULLY_FILLED"
    elif real_values > 0:
        state = "PARTIALLY_FILLED"

    return {
        "path": rel_path,
        "exists": True,
        "rows": n,
        "real_values": real_values,
        "placeholders": placeholders,
        "blanks": blanks,
        "state": state,
    }


def main():
    print(f"\n{'=' * 70}")
    print(f"Bundle fill-state report")
    print(f"{'=' * 70}\n")

    print("CONFIRMED FILLED (real data, T1 disclosure):")
    for path in CONFIRMED_FILLED:
        full = ROOT / path
        if full.exists():
            print(f"  [OK]    {path}")
        else:
            print(f"  [MISS]  {path}  (expected file not present)")
    print()

    print("TEMPLATE STATE (data fields require population):")
    fully = 0
    partial = 0
    empty = 0
    missing = 0

    for rel_path, key_fields in TEMPLATES:
        result = check_template(rel_path, key_fields)
        if not result["exists"]:
            print(f"  [MISS]  {rel_path}")
            missing += 1
            continue
        state = result["state"]
        symbol = {"EMPTY": "[EMPTY]   ",
                  "PARTIALLY_FILLED": "[PARTIAL] ",
                  "FULLY_FILLED": "[FILLED]  "}.get(state, "[?]       ")
        print(f"  {symbol}{rel_path}")
        print(f"            rows={result['rows']}, real={result['real_values']}, "
              f"placeholders={result['placeholders']}, blanks={result['blanks']}")
        if state == "FULLY_FILLED":
            fully += 1
        elif state == "PARTIALLY_FILLED":
            partial += 1
        else:
            empty += 1

    print()
    print(f"Summary: {fully} fully filled, {partial} partial, "
          f"{empty} empty, {missing} missing")

    if fully == 0:
        print()
        print("[STATUS] Bundle is in SCAFFOLDING-ONLY state. Schema is complete and")
        print("         scripts are runnable, but quantitative replication of the")
        print("         paper's tables requires populating the template files with")
        print("         real coder scores and response data.")
        sys.exit(0)
    elif empty > 0 or partial > 0:
        print()
        print("[STATUS] Bundle is in PARTIALLY-FILLED state.")
        sys.exit(0)
    else:
        print()
        print("[STATUS] Bundle is FULLY FILLED. Reproduction scripts can run.")
        sys.exit(0)


if __name__ == "__main__":
    main()
