"""Compare the two sets of labels and calibrate the keyword counts.
Usage: python calibrate.py rows.jsonl [labels-file]   (default: hand-articles.txt)

Labels: R recycled, A AI-generated, E edited, S staged, O other media, T text,
- article not available. The ranges are 90% bootstrap intervals: they cover the
chance in drawing the 150 items, not mistakes in the labels themselves."""
import collections, json, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from classify import label

read = lambda name: (HERE / name).read_text().split()
hand = read(sys.argv[2] if len(sys.argv) > 2 else "hand-articles.txt")
K = {"recycled": "R", "ai": "A", "edited": "E", "staged": "S", "media_other": "O", "text": "T"}
items = [l.split(" ") for l in (HERE / "sample.txt").read_text().splitlines()]
key = [K[i[2].strip("[]")] for i in items]
assert len(hand) == len(key) == 150
YEARS = ("2021", "2022", "2023", "2024", "2025", "2026")

old, new = read("hand.txt"), read("hand-articles.txt")
both = [(a, b, i) for i, (a, b) in enumerate(zip(old, new)) if b != "-"]
n = len(both); po = sum(a == b for a, b, _ in both) / n
ca, cb = (collections.Counter(p[k] for p in both) for k in (0, 1))
pe = sum(ca[k] * cb[k] for k in "RAESOT") / n ** 2
print(f"labels from summaries vs. from articles: {n} items, agreement {100*po:.0f}%, kappa {(po-pe)/(1-pe):.2f}")
print("  changed:", dict(collections.Counter(f"{a}>{b}" for a, b, _ in both if a != b).most_common()))

pairs = [(k, h) for k, h in zip(key, hand) if h != "-"]
rows = [json.loads(l) for l in open(sys.argv[1])]
by = collections.defaultdict(collections.Counter)
for r in rows: by[r["site"]][r["date"][:4]] += 1
panel = {s for s, c in by.items() if all(c[y] >= 40 for y in YEARS[:-1])}
counts = {y: collections.Counter() for y in YEARS}
for r in rows:
    if r["site"] in panel and r["date"][:4] in counts: counts[r["date"][:4]][K[label(r)]] += 1


def shares(pairs):
    conf = collections.defaultdict(collections.Counter)
    for k, h in pairs: conf[k][h] += 1
    out = {}
    for y in YEARS:
        est = collections.Counter()
        for k, m in counts[y].items():
            for h, c in conf[k].items(): est[h] += m * c / sum(conf[k].values())
        media = sum(v for h, v in est.items() if h != "T")
        out[y] = {h: 100 * est[h] / media for h in "RAESO"} | {"n": media}
    return out, conf


main, conf = shares(pairs)
print("\nkeyword label -> true label")
for k in "RAESOT": print(f"  {k} n={sum(conf[k].values()):2}", dict(conf[k].most_common()))
rnd, boot, strata = random.Random(42), [], collections.defaultdict(list)
for k, h in pairs: strata[k].append((k, h))
for _ in range(2000): boot.append(shares([p for g in strata.values() for p in rnd.choices(g, k=len(g))])[0])
print("\ncalibrated shares of media fact-checks, panel (90% interval)")
for y in YEARS:
    q = lambda h: sorted(b[y][h] for b in boot)
    print(f"  {y} n={main[y]['n']:5.0f}  " + "  ".join(f"{h} {main[y][h]:4.1f} ({q(h)[100]:.0f}-{q(h)[1899]:.0f})" for h in "RAESO"))
print("\nsample alone, media items:")
for y in ("2022", "2024", "2026"):
    c = collections.Counter(h for i, h in zip(items, hand) if i[1] == y and h not in "T-" and int(i[0]) < 120)
    print(f"  {y} n={sum(c.values())}", {h: f"{100*c[h]/sum(c.values()):.0f}%" for h in "RAESO"})
print("\nchange 2021 to 2026, in points (90% interval)")
for h in "RA":
    d = sorted(b["2026"][h] - b["2021"][h] for b in boot)
    print(f"  {h} {main['2026'][h] - main['2021'][h]:+.0f} ({d[100]:+.0f} to {d[1899]:+.0f})")
print("media share of all panel fact-checks:", {y: f"{100*main[y]['n']/sum(counts[y].values()):.0f}%" for y in YEARS})
