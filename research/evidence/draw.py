"""Draw order for the test in notes/14, section 5.
Usage: python draw.py <rules commit hash> <clock>/log/*/*.jsonl   (clock at commit 0a1d2f9: 482 fact-checks)"""
import json,sys,random
seed=sys.argv[1]; seen={}; 
six=('unrelated-video-from-manchester','monk-sofa-photo','elahera-sandbag','punch-monkey','jeffries-exaggerates','attacked-in-a-courtroom')
for f in sorted(sys.argv[2:]):
    for l in open(f):
        d=json.loads(l)
        if d.get('factcheck') and d.get('reviews'):
            u=d['factcheck']['url']
            if not any(k in u for k in six): seen.setdefault(u,((d['reviews'][0].get('claim') or '')[:130],(d['reviews'][0].get('rating') or '')[:40]))
us=sorted(seen); random.Random(seed).shuffle(us)
print(len(us),file=sys.stderr)
for u in us[:30]: print(u,'\t',*seen[u],sep=' ')
