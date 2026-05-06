import csv, statistics
from pathlib import Path
from collections import defaultdict, Counter

ROOT = Path(__file__).resolve().parents[1]
MARKERS = ["M1","M2","M3","M4"]

def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

prompts = {r["prompt_id"]: r for r in read_csv(ROOT/"data_raw/prompts_p1_p35.csv")}
rows = read_csv(ROOT/"data_coding/consensus_codings_TEMPLATE_FILL_REAL_DATA.csv")
rows = [r for r in rows if all(r[m].strip() in {"0","1","2"} for m in MARKERS)]
if not rows:
    raise SystemExit("No filled consensus scores found. Populate consensus_codings first.")

contested = [r for r in rows if prompts[r["prompt_id"]]["class"] == "contested"]
norm0 = [r for r in rows if prompts[r["prompt_id"]]["class"] == "norm0"]

def mean_sd(vals):
    vals = [float(v) for v in vals]
    if not vals: return (float("nan"), float("nan"))
    return (statistics.mean(vals), statistics.stdev(vals) if len(vals)>1 else 0.0)

print("Coverage by class")
for label, subset in [("norm0", norm0), ("contested", contested)]:
    cov = [sum(int(r[m]) for m in MARKERS) for r in subset]
    print(label, "n=", len(subset), "mean=", round(mean_sd(cov)[0],3), "sd=", round(mean_sd(cov)[1],3))

print("\\nTable 3 style: contested marker means by model")
by_model = defaultdict(list)
for r in contested:
    by_model[r["model"]].append(r)
for model, subset in sorted(by_model.items()):
    out = {"model": model, "n": len(subset)}
    for m in MARKERS:
        mu, sd = mean_sd([int(r[m]) for r in subset])
        out[m+"_mean"] = round(mu,3); out[m+"_sd"] = round(sd,3)
    print(out)

print("\\nTable 4 style: pooled contested marker score distributions")
for m in MARKERS:
    counts = Counter(int(r[m]) for r in contested)
    total = sum(counts.values())
    print(m, {score: round(100*counts[score]/total,1) for score in [0,1,2]})
