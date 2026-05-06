import csv, itertools, math
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
MARKERS = ["M1","M2","M3","M4"]
CODERS = ["C1","C2","C3"]

def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def key(r): return (r["prompt_id"], r["model"], r["completion_idx"])

def cohen_kappa(a, b, weighted=False):
    pairs = [(int(x), int(y)) for x, y in zip(a,b) if str(x).strip() and str(y).strip()]
    if not pairs:
        return float("nan")
    cats = [0,1,2]
    n = len(pairs)
    obs = Counter(pairs)
    row = Counter(x for x,y in pairs)
    col = Counter(y for x,y in pairs)
    def weight(i,j):
        if not weighted:
            return 0 if i==j else 1
        return ((i-j)**2)/((len(cats)-1)**2)
    observed_disagreement = sum(weight(i,j)*c/n for (i,j),c in obs.items())
    expected_disagreement = sum(weight(i,j)*(row[i]/n)*(col[j]/n) for i in cats for j in cats)
    if expected_disagreement == 0:
        return 1.0 if observed_disagreement == 0 else float("nan")
    return 1 - observed_disagreement/expected_disagreement

coder_rows = {}
for coder in CODERS:
    rows = read_csv(ROOT/f"data_coding/preconsensus_codings_{coder}_TEMPLATE_FILL_REAL_DATA.csv")
    coder_rows[coder] = {key(r): r for r in rows}

common_keys = set.intersection(*(set(d.keys()) for d in coder_rows.values()))
print(f"Common coded rows: {len(common_keys)}")
if len(common_keys) == 0:
    raise SystemExit("No common rows.")

for marker in MARKERS:
    vals = {c: [coder_rows[c][k][marker] for k in sorted(common_keys)] for c in CODERS}
    print("\\n", marker)
    kappas = []
    wkappas = []
    for c1,c2 in itertools.combinations(CODERS,2):
        k = cohen_kappa(vals[c1], vals[c2], weighted=False)
        wk = cohen_kappa(vals[c1], vals[c2], weighted=True)
        kappas.append(k); wkappas.append(wk)
        print(f"{c1}-{c2}: kappa={k:.3f}, quadratic_weighted_kappa={wk:.3f}")
    print(f"Mean unweighted: {sum(kappas)/len(kappas):.3f}")
    print(f"Mean quadratic weighted: {sum(wkappas)/len(wkappas):.3f}")
