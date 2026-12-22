"""Second rater for the wedge measurement (blind relabelling of 50 of the 150 items).

  python second_rater.py page               writes second-rater.html (no labels in it)
  python second_rater.py compare FILE       FILE: lines "id label", as the page exports them

The 50: every item the first rater called AI-generated (few, and the trend rests on
them), filled up at random (seed 7) to 13/15/17 items from 2022/2024/2026, plus 5
from the text pool. Because AI items are over-represented, the raw agreement is not
an estimate for all fact-checks; read it per class."""
import collections, json, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
first = (HERE / "hand.txt").read_text().split()
items = [l.split(" ", 3) for l in (HERE / "sample.txt").read_text().splitlines()]
assert len(first) == len(items) == 150
NAMES = {"R": "recycled", "A": "AI-generated", "E": "edited", "S": "staged", "O": "other media", "T": "text"}


def pick():
    rnd, chosen = random.Random(7), []
    for year, n in (("2022", 13), ("2024", 15), ("2026", 17)):
        pool = [i for i in range(120) if items[i][1] == year]
        ai = [i for i in pool if first[i] == "A"]
        chosen += ai + rnd.sample([i for i in pool if i not in ai], n - len(ai))
    chosen += rnd.sample(range(120, 150), 5)
    rnd.shuffle(chosen)
    return chosen


def page():
    data = json.dumps([[items[i][0], items[i][3]] for i in pick()])
    (HERE / "second-rater.html").write_text(PAGE.replace("__ITEMS__", data))
    print("second-rater.html written")


def compare(path):
    got = {}
    for line in Path(path).read_text().splitlines():
        p = line.split()
        if len(p) == 2 and p[0].isdigit():
            if p[1] not in NAMES and p[1] != "?":
                sys.exit(f"unknown label: {line}")
            got[int(p[0])] = p[1]
    extra = set(got) - set(pick())
    if extra:
        sys.exit(f"not in the sample: {sorted(extra)}")
    pairs = [(first[i], l, i) for i, l in got.items() if l != "?"]
    if not pairs:
        sys.exit("no labels found")
    n = len(pairs)
    po = sum(a == b for a, b, _ in pairs) / n
    ca, cb = collections.Counter(a for a, _, _ in pairs), collections.Counter(b for _, b, _ in pairs)
    pe = sum(ca[k] * cb[k] for k in NAMES) / n ** 2
    kappa = "n/a" if pe == 1 else f"{(po - pe) / (1 - pe):.2f}"
    print(f"{n} of 50 labelled, {sum(l == '?' for l in got.values())} skipped. "
          f"Agreement {100 * po:.0f}%, Cohen's kappa {kappa}\n\nfirst rater -> second rater")
    for k in NAMES:
        c = collections.Counter(b for a, b, _ in pairs if a == k)
        if c:
            print(f"  {NAMES[k]:13} n={sum(c.values()):2}  " + ", ".join(f"{NAMES[b]} {v}" for b, v in c.most_common()))
    print("\ndisagreements")
    for a, b, i in sorted(pairs, key=lambda p: p[2]):
        if a != b:
            print(f"  {i:03d} {NAMES[a]} -> {NAMES[b]}  {items[i][3]}")


PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Second rater</title><style>
:root{color-scheme:light dark}body{font:16px/1.5 system-ui;max-width:46rem;margin:2rem auto;padding:0 1rem}
li{margin:0 0 1.2rem}a{overflow-wrap:anywhere}button{font:inherit;margin:.3rem .3rem 0 0;padding:.2rem .7rem;cursor:pointer}
button[aria-pressed=true]{background:#1a5fb4;color:#fff}textarea{width:100%;height:9rem}
#bar{position:sticky;top:0;background:Canvas;padding:.5rem 0;border-bottom:1px solid}</style>
<h1>What did the fact-check find?</h1>
<p>Open each fact-check, see what it concluded, and pick one label. Judge by the article's own finding. Your browser can translate pages. Answers are saved in this browser.</p>
<ul><li><b>Recycled</b>: a real picture, video or recording with a false story: old, from another place, or showing something else.</li>
<li><b>AI</b>: made or substantially changed with AI, including deepfakes and cloned voices.</li>
<li><b>Edited</b>: altered without AI being named: photoshopped, cut, false caption or logo added, fake screenshot.</li>
<li><b>Staged</b>: acted or scripted, but shared as real.</li>
<li><b>Other media</b>: about a picture, video or recording, but none of the above fits or the article doesn't say.</li>
<li><b>Text</b>: about a statement or a written claim; no picture, video or recording is being checked.</li>
<li><b>Skip</b>: the page is gone or you can't tell what it says.</li></ul>
<div id="bar"><span id="n"></span> <button id="copy">Copy results</button></div><ol id="list"></ol>
<p>Results (select and copy if the button doesn't work):</p><textarea id="out" readonly></textarea>
<script>
const items=__ITEMS__,labels=[["R","Recycled"],["A","AI"],["E","Edited"],["S","Staged"],["O","Other media"],["T","Text"],["?","Skip"]];
const key="nexhibit-second-rater";let got={};try{got=JSON.parse(localStorage.getItem(key))||{}}catch(e){}
const $=id=>document.getElementById(id);
function show(){const done=items.filter(([i])=>got[i]);$("n").textContent=done.length+" of "+items.length+" done";
$("out").value=done.map(([i])=>i+" "+got[i]).join("\\n");
document.querySelectorAll("button[data-i]").forEach(b=>b.setAttribute("aria-pressed",got[b.dataset.i]===b.dataset.l))}
for(const [i,url] of items){const li=document.createElement("li"),a=document.createElement("a");a.href=url;a.textContent=url;a.target="_blank";a.rel="noreferrer";li.append(a,document.createElement("br"));
for(const [l,name] of labels){const b=document.createElement("button");b.textContent=name;b.dataset.i=i;b.dataset.l=l;
b.onclick=()=>{got[i]=l;try{localStorage.setItem(key,JSON.stringify(got))}catch(e){}show()};li.append(b)}$("list").append(li)}
$("copy").onclick=async()=>{const b=$("copy");try{await navigator.clipboard.writeText($("out").value);b.textContent="Copied"}catch(e){$("out").select();b.textContent="Press Cmd+C"}setTimeout(()=>b.textContent="Copy results",2000)};
show();
</script></html>"""

if __name__ == "__main__":
    if sys.argv[1:] == ["page"]:
        page()
    elif len(sys.argv) == 3 and sys.argv[1] == "compare":
        compare(sys.argv[2])
    else:
        sys.exit(__doc__)
