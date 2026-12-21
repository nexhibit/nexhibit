# T2: The object and its key

Ideas: #1 (the prefix-cache intuition), #33 (settling questions). Tension: Q2 (what is the key?). Prior art B: prefix caching is exact; embeddings are attackable and have no error bound; claim normalizers disagree; event clustering is the least reliable; working systems use two stages (cheap candidates, then a strict check). Started 2026-11-24.

## Two kinds of object

**Artifacts** (files, media, pages) are straightforward, and the evidence research already settled them. Proposal:
- **Identity = the exact content hash** of the original, stamped on sight (D36).
- **Perceptual hashes only find candidates**; a candidate becomes "the same artifact" only after a strict check (visual confirmation by independent agents), because collisions are demonstrated.
- Variants (crops, re-encodes, screenshots) are separate artifacts linked to their source, which feeds the usage map (D40).

**Claims** (assertions) are the hard part.

## Claims: what makes two mentions "the same claim"?

**1. Question.** When an agent meets a sentence ("12 dead in the Rotterdam plant explosion"), how does it find the existing claim record, across paraphrase, translation and edits?

**2. Inherited constraints.**
- Lookups are local (D33): big agents hold the full record; small agents hold a filter of exact keys. So the key must work offline.
- Claims are split into provable kernels and judgment labels (D39). Claim kinds come first (D38).
- Simple and self-running (criterion 9). Evidence is data, never instructions (D20).

**3. Options.**

| | Key | How |
|---|---|---|
| A | **Normalized text hash** | Lowercase, strip punctuation, hash. Exact match only |
| B | **Embedding similarity** | Vector closeness above a threshold means "same claim" |
| C | **Structured claim form** | Agents rewrite each kernel into fixed fields (who, did what, to whom, where, when, how many, plus negation) and hash the fields |
| D | **Event plus claim** | First assign the event (the Rotterdam explosion), then the claim within it |
| E | **Identity as a claim** (weird one) | No global key. "Mention X is the same claim as record Y" is itself a link in the record: staked, evidenced and challengeable like anything else |

**4. Scoring** (+ good, 0 neutral, − bad).

| Criterion | A Text hash | B Embedding | C Structured form | D Event + claim | E Identity as claim |
|---|---|---|---|---|---|
| 1 Cost to consume | + | + | + | 0 | 0 |
| 2 Resistance to gaming | 0 (one changed word evades it) | − (81–89% attack success in semantic caches, corrected 2026-12-14) | + (numbers, names and negation must match) | − (merge or split clusters) | + (wrong links can be challenged) |
| 3 Cold start | + | + | 0 (needs agents to agree on forms) | − | − |
| 4 Cost | + | + | 0 | 0 | − |
| 5 Decentralization / capture | + | 0 (depends on one embedding model) | + (any agent can recompute) | 0 | + |
| 6 Legal risk | 0 | 0 | 0 | 0 | 0 |
| 7 Coherence | − (misses the whole problem) | 0 | + (matches kernel splitting, D39, and settling questions, #33) | 0 | + (the mechanism decides, D25) |
| 9 Simple and self-running | + | + | + | 0 | − |

**Observation (claude).** **C, the structured claim form, wins as the key.** It is what the strict check in every working system looks like (Full Fact compares numbers, people and organisations after a fuzzy match). It works offline, because the fields can be hashed and put in the filter, and any agent can recompute it.
- **B is only the finder:** embeddings propose candidates locally, and C decides.
- **E is the dispute path, not the core:** when two agents disagree about whether a mention matches a record, the link becomes a challengeable claim.
- **A and D lose:** A misses paraphrase entirely; D rests on event clustering, the least reliable unit in the prior art.

This is also where the original prefix-cache intuition (#1) lands: not a prefix of text, but a **structured fingerprint of what is asserted**.

**User input (2026-11-24).** C as key, B as finder, E for disputes (D42).

**5. Steelman.** "Structured forms are brittle. The prior art says normalizers disagree, so two agents fill the fields differently and the same claim gets two fingerprints. News moves: '12 dead' becomes '14 dead' an hour later. Is that the same claim or a new one? Names change across languages ('Rotterdam' vs. 'Rotterdão'). Many claims are vague ('dozens dead', 'near Rotterdam'), and many don't fit the fields at all ('X said Y', 'policy A caused B')."
Candidate answers:
1. **The key is the question, not the answer.** The fingerprint is built from the *settling question* (#33): "How many died in event E?", not "12 died". "12 dead" and "14 dead" are then different answers to one claim record, which holds the spread of asserted values over time. This also matches "claim kinds first": the question decides the kind.
2. **Language-independent names.** People, organisations and places are written as identifiers from an open knowledge base (for example Wikidata IDs), and dates at day level, so translations land on the same key.
3. **A key counts when independent agent families produce the same one** (D20). If they don't agree, the candidates are linked by a challengeable identity link (E) until it is settled.
4. **Awkward claims are split** (D39). "X said Y" becomes two records: *did X say Y?* (provable now) and *is Y true?* (its own kind). Vague values are stored as ranges ("dozens" = 24–99).

**User input (2026-11-24).** Likes answer 1 a lot ("the key is the question"); reminded of Kierkegaard (#51).

**6. Outcome (D43).** All four kept.

## T2 recap (closed 2026-11-29)
1. **Artifacts:** identity is the exact hash, stamped on sight; similarity only proposes; variants link to their source (D42).
2. **Claims:** the key is a structured fingerprint of the **settling question**, with language-independent names. Answers live inside the record and change over time (D42, D43).
3. **Embeddings find, the structured key decides, disputes become challengeable links** (D42).
4. The prefix-cache intuition (#1) lands as a structured fingerprint of what is asked.

**Retro.**
- Worked: one idea (key = question) dissolved most of the steelman instead of four patches.
- Watch: if the key is the question, whoever writes the question has power. Carried into Stage 4.
