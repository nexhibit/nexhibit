"""The recycled-video case of notes/14 in Z3: finds every smallest set of assumptions that defeats the claim.
Needs: pip install z3-solver"""
from itertools import combinations
from z3 import *
day=lambda m,d:(m-1)*31+d
V,V2,E=Ints('first_seen_V recorded_V2 event')      # V = viral copy, V2 = earlier copy
place=Int('place_V'); MAN,TOR=1,2
A={'trust: Facebook date of the earlier copy':  V2<=day(11,18),
   'trust: news date of the Toronto speech':     E==day(12,12),
   'carry over: V shows the same recording as V2': V==V2,
   'identify: the street is in Manchester':      place==MAN}
claim=And(V>=E, place==TOR)                       # "V shows an arrest that followed the Toronto speech"
def conflict(names):
    s=Solver(); s.add(claim,*[A[n] for n in names]); return s.check()==unsat
found=[]
for k in range(1,len(A)+1):
    for c in combinations(A,k):
        if not any(set(f)<=set(c) for f in found) and conflict(c): found.append(c)
for i,c in enumerate(found,1):
    print(f'Route {i}: the claim fails, unless one of these is wrong:'); [print('   -',n) for n in c]
