"""Draw the validation sample (seed 42): 40 keyword-media items each from 2022, 2024
and 2026, plus 10 keyword-text items per year, from the 12-site panel.
Writes sample.txt as: id year [keyword-label] fact-check-URL. The hand labels for
these items, in the same order, are in hand.txt (R recycled, A AI-generated,
E edited, S staged, O unclear media, T text). Usage: python sample.py rows.jsonl"""
import json, random, collections, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classify import label
rows = [json.loads(l) for l in open(sys.argv[1])]
by = collections.defaultdict(collections.Counter)
for r in rows: by[r["site"]][r["date"][:4]] += 1
panel = {s for s, c in by.items() if all(c[y] >= 40 for y in ("2021", "2022", "2023", "2024", "2025"))}
random.seed(42)
out = []
for y in ("2022", "2024", "2026"):
    pool = [r for r in rows if r["site"] in panel and r["date"][:4] == y and label(r) != "text"]
    out += [(y, r) for r in random.sample(pool, 40)]
for y in ("2022", "2024", "2026"):
    pool = [r for r in rows if r["site"] in panel and r["date"][:4] == y and label(r) == "text"]
    out += [(y, r) for r in random.sample(pool, 10)]
for i, (y, r) in enumerate(out):
    print(f"{i:03d} {y} [{label(r)}] {r['url']}")
