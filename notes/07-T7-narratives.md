# T7: Narratives and curation

Ideas: #43 (propaganda is a curation of true artifacts), #44 (check the selection), #45 (the cultural effect: learning what kind of claim something is), #46 (claim kinds first), #47 (Glasperlenspiel). Tensions: Q7 (claims that never resolve). Started 2026-11-24.

Plan: part 1, **what kind of claim is this?** (claim kinds); part 2, **what newscash does above single claims** (narratives, selection, framing).

## Part 1: Claim kinds

**1. Question.** Should the record classify every claim by kind before any verdict, and into which kinds?

**2. Inherited constraints.**
- Nobody wins on ambiguity; unresolved means stakes returned (D24).
- Pay only for work on public material (D37). Nothing hidden (D15). Simple and self-running (criterion 9).
- The research's outcomes: "authentic but miscontextualised" differs from "fabricated", and "unverifiable" differs from "false".

**3. Options.**

| | Classification | Kinds |
|---|---|---|
| A | **None** | Every claim gets a number; ambiguity is handled only at resolution |
| B | **Two kinds** | Checkable / not checkable |
| C | **Three kinds** (#46) | *Provable now* (checkable evidence can settle it); *provable later* (resolves at a date or event); *matter of judgment* (values, intent, interpretation) |
| D | **Fine-grained** | A long typology (factual, statistical, causal, predictive, attribution, normative, intent…) |
| E | **Readers classify** (weird one) | No fixed kinds; the bridging algorithm learns kinds from how independent raters treat claims |

**Observation (claude).** **C wins.** It is the smallest set that matches how the mechanism already behaves: "provable now" gets a number and payout; "provable later" gets a number and a resolution date; "matter of judgment" gets the evidence map and the range of positions, never a verdict or payout. It makes D24's rule visible at the start instead of at the deadline, and it is the distinction the cultural effect (#45) is about. Kind is itself a judgement that can be challenged and changed, like any verdict. A loses honesty; D loses simplicity; E is hard to explain.

**User input (2026-11-24).** C (D38). And: "How big is the grey zone between provable and judgment? What would a flat-earther say?" (#49)

**5. Steelman (the grey zone).** "The boundary is where the fight will be. A flat-earther says the shape of the Earth is a matter of judgment: 'NASA photos are fake, I trust my own eyes, the horizon looks flat.' Anyone who loses on evidence will push their claim into 'just an opinion' to escape a verdict. The reverse happens too: a judgment dressed as a fact ('the economy is booming'). And most news claims really are mixed: 'police massacre' has a factual core (how many died, who fired) wrapped in a judgment (the word)."

How big the grey zone is (claude): large for causal claims ("policy X caused Y") and labels ("massacre", "terrorist", "genocide"), small for events, quotes, dates, places and numbers.

Candidate answers:
1. **Kind is decided by whether re-checkable evidence exists, not by whether everyone accepts it.** The Earth's shape is provable now: anyone can check ships disappearing hull-first, lunar eclipse shadows, time zones, Eratosthenes' sticks. Disagreement alone never moves a claim to "judgment". And resolution by evidence needs no vote (D24 rule 1), so a flat-earther can't block it by refusing.
2. **Split mixed claims.** A kernel of provable parts gets a number; the wrapper (the label) is a judgment. And a label with a stated definition becomes provable: "massacre, in the sense of definition D" can be checked against D.
3. **Changing a claim's kind is a challenge like any other:** it costs a stake and is decided by mechanism.
4. **Every position shows its own "unless X":** what evidence would change its holder's mind. A position that accepts no evidence at all is labelled as such, visibly. That is the honest answer to radical doubt: newscash doesn't argue with it, it just shows it.

Illustration: in the documentary *Behind the Curve* (2018), flat-earthers ran their own experiments (a ring-laser gyroscope, a light test over distance). The results matched a rotating, curved Earth, and they rejected them. The settling questions worked; the people didn't accept them. Answer 4 makes exactly that visible.

**6. Outcome (D39).** All four kept.

## Part 2: Above single claims (started 2026-11-24)

**1. Question.** Propaganda curates true artifacts into a misleading whole (#43). What does newscash do above single claims?

**2. Inherited constraints.**
- Claim kinds first; judgments never get a verdict (D38, D39).
- Nothing hidden (D15). Simple and self-running (criterion 9). The mechanism decides, not committees (D25).
- Everything is fingerprinted and stamped on sight (D36), so the record knows where each artifact has appeared.

**3. Options.**

| | Approach | How |
|---|---|---|
| A | **Nothing above claims** | Check pieces only; narratives are out of scope |
| B | **Narrative verdicts** | Judge whole stories: "this article is misleading" |
| C | **Selection facts** (#44) | Attach the denominator to a claim: base rates, how many comparable events exist, relevant evidence the story left out |
| D | **Usage map** | Every artifact shows every story and claim it has been used in. Example: "this video has appeared in 40 stories about 12 different events since 2019" |
| E | **Counter-curation** (weird one; the Glasperlenspiel) | Anyone can arrange the same pool of evidence into an alternative account. The record shows the curations side by side, each scored by how much of the relevant evidence it uses and leaves out |

**4. Scoring** (+ good, 0 neutral, − bad).

| Criterion | A Nothing | B Narrative verdicts | C Selection facts | D Usage map | E Counter-curation |
|---|---|---|---|---|---|
| 1 Cost to consume | + | + | 0 | + (one line: "used in 40 stories") | − (several accounts to compare) |
| 2 Resistance to gaming | − (curation passes untouched) | − (a fight over every story) | 0 ("comparable events" is itself a choice) | + (mechanical, from fingerprints) | − (flooded with curations) |
| 3 Cold start | + | 0 | 0 | 0 (grows with the record) | − |
| 4 Cost | + | − | 0 | + | − |
| 5 Decentralization / capture | 0 | − (a Ministry of Truth for narratives) | 0 | + | + |
| 6 Legal risk | + | − (calling an outlet's story misleading) | 0 | + (facts about where something appeared) | 0 |
| 7 Coherence | − (ignores #43) | − (breaks D38: narratives are judgments) | + (base rates, #35) | + (uses stamping and the earliest-copy race) | + (#45, the name) |
| 8 No hoarding, yes to the rush | 0 | 0 | 0 | 0 | 0 |
| 9 Simple and self-running | + | − | 0 | + | − |

**Observation (claude).** **D, the usage map, wins outright.** It answers curation without judging anyone: it simply shows, mechanically, where an artifact has been used before and for what. Recycled footage, a quote reused across unrelated events, the same photo framed three different ways: all visible at a glance, with no verdict on the narrative. It costs almost nothing, because stamping on sight already records every appearance.
- **C is the second layer, where it can be mechanical:** base rates computed from the record itself. "Comparable events" is a choice of reference class, so it counts as a matter of judgment and gets positions, not a verdict.
- **E is the most beautiful idea and the hardest to run.** Park it as a possible later layer, or as the cultural game around the system.
- **B loses outright:** narratives are judgments, so by D38 they never get a verdict.


**User input (2026-11-24).** D core, C only where mechanical, E parked (D40). Comments:
- The ratio of evidence used to all available evidence is important but leads into the same fuzzy land as choosing comparable events. So C is narrowed to the record's own counts and base rates.
- Counter-curation: people love playing with the pieces of a story; that is what thinking and creativity are. It belongs in an adjacent, deeply coupled project for play (#50), a natural home for the name Glasperlenspiel.

**5. Steelman.** "The usage map can mislead or be polluted. 'This video appeared in 40 stories' looks the same whether 40 honest outlets covered one real event, or a propagandist recycled it across 12 events. And an attacker can plant cheap copies on throwaway sites, so a genuine artifact looks recycled."
Candidate answers:
1. **Group uses by claim, not by count.** The map shows how many *different events or claims* an artifact has been attached to, in date order, earliest first. Forty stories about one event reads very differently from twelve events.
2. **Count independence clusters, not pages.** Copies that trace back to one source count once (the evidence research's independence clusters). Fifty throwaway sites from one origin are one use.
3. **Only stamped public appearances count,** each with its fingerprint and timestamp. A use added later can't pretend to be old.

**6. Outcome (D41).** All three kept.

## T7 recap (closed 2026-11-24)
1. **Every claim is classified first:** provable now, provable later, matter of judgment. Judgments never get a verdict or payout (D38).
2. **The grey zone:** kind depends on whether re-checkable evidence exists, not on acceptance; mixed claims are split; every position shows its own "unless X", and refusing all evidence is visibly marked (D39).
3. **Curation is answered by the usage map:** every artifact shows where it has appeared, grouped by claim, counted by independent origin (D40, D41). Selection facts only where strictly mechanical.
4. **Counter-curation becomes an adjacent project for play**, the natural home of the name Glasperlenspiel (#50).

**Retro.**
- Worked: the author's two comments improved the design directly (dropping fuzzy ratios; seeing play as its own project).
- The cultural purpose (#45) is now built into the mechanism: every lookup says what kind of claim it is.
