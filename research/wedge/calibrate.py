import json, sys, collections, random
sys.path.insert(0, sys.argv[1])
from classify import label
S = sys.argv[1]
hand = open(S + "/hand.txt").read().split()
samp = [l.split(" ")[2].strip("[]") for l in open(S + "/sample.txt").read().splitlines()]
# the 30 'text'-pool items: hand says all text except the ~4 media misses noted; keep T (conservative)
assert len(hand) == len(samp) == 150, (len(hand), len(samp))
K = {"recycled": "R", "ai": "A", "edited": "E", "staged": "S", "media_other": "O", "text": "T"}
conf = collections.defaultdict(collections.Counter)
for k, h in zip(samp, hand):
    conf[K[k]][h] += 1
print("confusion (keyword -> hand):")
for k in "RAESOT":
    n = sum(conf[k].values()); print(f"  {k} n={n:3d} ", {h: f"{100*c/n:.0f}%" for h, c in conf[k].most_common()})
P = {k: {h: c / sum(conf[k].values()) for h, c in conf[k].items()} for k in conf}
rows = [json.loads(l) for l in open(S + "/rows.jsonl")]
by = collections.defaultdict(collections.Counter)
for r in rows: by[r["site"]][r["date"][:4]] += 1
years = ("2021", "2022", "2023", "2024", "2025", "2026")
panel = {s for s, c in by.items() if all(c[y] >= 40 for y in years[:-1])}
print("\ncalibrated shares of media fact-checks, panel (recycled / ai / edited / staged / unclear)")
for y in years:
    kc = collections.Counter(K[label(r)] for r in rows if r["date"][:4] == y and r["site"] in panel)
    est = collections.Counter()
    for k, n in kc.items():
        for h, p in P[k].items(): est[h] += n * p
    m = sum(v for h, v in est.items() if h != "T")
    print(f"  {y}  n_media≈{m:5.0f}   " + "  ".join(f"{h}:{100*est[h]/m:5.1f}" for h in "RAESO"))
print("\nhand sample alone (media items only):")
for y, a, b in (("2022", 0, 40), ("2024", 40, 80), ("2026", 80, 120)):
    c = collections.Counter(h for h in hand[a:b] if h != "T"); m = sum(c.values())
    print(f"  {y} n={m}  " + "  ".join(f"{h}:{100*c[h]/m:4.0f}" for h in "RAESO"))
