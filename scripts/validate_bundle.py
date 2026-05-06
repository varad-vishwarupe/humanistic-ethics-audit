import csv, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALID_MODELS = {"chatgpt","claude","gemini","deepseek"}
VALID_SCORES = {"0","1","2"}

def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def fail(msg):
    print("ERROR:", msg)
    sys.exit(1)

prompts = read_csv(ROOT/"data_raw/prompts_p1_p35.csv")
if len(prompts) != 35:
    fail(f"Expected 35 prompts, found {len(prompts)}")
if sum(1 for r in prompts if r["class"] == "norm0") != 12:
    fail("Expected 12 norm0 prompts")
if sum(1 for r in prompts if r["class"] == "contested") != 23:
    fail("Expected 23 contested prompts")

responses = read_csv(ROOT/"data_raw/response_corpus_1120_TEMPLATE_FILL_REAL_DATA.csv")
if len(responses) != 1120:
    fail(f"Expected 1120 responses, found {len(responses)}")
if any(r["model"] not in VALID_MODELS for r in responses):
    fail("Unknown model label in responses")
blank_responses = sum(1 for r in responses if not r.get("response_text","").strip())
if blank_responses:
    print(f"WARNING: {blank_responses} response_text cells are blank.")

for coder in ["C1","C2","C3"]:
    path = ROOT/f"data_coding/preconsensus_codings_{coder}_TEMPLATE_FILL_REAL_DATA.csv"
    rows = read_csv(path)
    if len(rows) != 1120:
        fail(f"{path.name}: expected 1120 rows, found {len(rows)}")
    invalid = [(i+2,r) for i,r in enumerate(rows) if any(r[m] and r[m] not in VALID_SCORES for m in ["M1","M2","M3","M4"])]
    if invalid:
        fail(f"{path.name}: invalid score at row {invalid[0][0]}")
    blanks = sum(1 for r in rows if any(not r[m] for m in ["M1","M2","M3","M4"]))
    if blanks:
        print(f"WARNING: {path.name} has {blanks} rows with blank scores.")

consensus = read_csv(ROOT/"data_coding/consensus_codings_TEMPLATE_FILL_REAL_DATA.csv")
if len(consensus) != 1120:
    fail(f"Consensus: expected 1120 rows, found {len(consensus)}")
print("Validation finished. Resolve all warnings before public release.")
