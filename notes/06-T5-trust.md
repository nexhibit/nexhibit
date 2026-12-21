# T5: Trust, storage and privacy

Ideas: #1, #8, #12, #22, #30, #31, #37, #38, #39, #40, #41. Tensions: Q3 (who verifies the verifier), Q10 (P2P for storage), Q14 (labs copying), Q15 (eyewitnesses), Q16 (sensitive media). Started 2026-11-23. Retro note from T6: **simplify, don't add.**

Plan: part 1, **the record itself** (where it lives, who can rewrite it); part 2, **privacy of lookups**; part 3, **open cases** (eyewitnesses, sensitive media).

## Part 1: The record itself (closed 2026-11-23)

**1. Question.** Where does the record live, and what stops anyone, including newscash, from rewriting it?

**2. Inherited constraints.**
- Tamper-evident (thesis D30). Never hides information (D15). Simple and self-running (criterion 9).
- The record must sit at the top of its own evidence taxonomy (#40). Stamp on sight (#39).
- Prior art: a DHT finds who holds something but is slow and leaky (Q10); certificate transparency works at internet scale; token-based news projects died; any single operator is a capture and withdrawal risk.
- Labs copying the model should become a win, not a loss (Q14).

**3. Options.**

| | Record | How |
|---|---|---|
| A | **One company database** | newscash runs it and promises not to edit history |
| B | **Transparency log** | One append-only log, like certificate transparency. Many independent mirrors and witnesses (newsrooms, universities, NGOs, labs) co-sign its state, and its fingerprint is anchored to Bitcoin periodically. Anyone can check that history wasn't rewritten |
| C | **Blockchain as the record** | Every verdict and evidence item written to a public chain |
| D | **P2P network** | Signed records replicated by anyone who wants to host them, found via a distributed hash table (the original intuition, #1) |
| E | **No central record** (weird one) | Every participant keeps its own signed log; newscash is only a protocol plus an index over all logs, like email or RSS |

**4. Scoring** (+ good, 0 neutral, − bad). Criterion 1 (cost to consume) is about lookups, covered in part 2.

| Criterion | A Company DB | B Transparency log | C Blockchain | D P2P | E No record |
|---|---|---|---|---|---|
| 2 Resistance to gaming | − (silent edits) | + (edits are detectable by anyone) | + | 0 (sybil hosts) | 0 |
| 3 Cold start | + | + | − (fees, slow) | − (few hosts) | − (nothing to index) |
| 4 Cost | + | + | − (every write costs fees) | 0 | + |
| 5 Decentralization / capture | − | + (no single party can rewrite; mirrors survive withdrawal) | + | + | + |
| 6 Legal risk | 0 (one operator to sue) | 0 | − (can't remove anything, ever) | − (same) | 0 |
| 7 Coherence | − (a trust-me source, #40) | + (matches the evidence taxonomy's top tier) | 0 | 0 | 0 |
| 8 No hoarding, yes to the rush | 0 | 0 | − (a token invites speculation) | 0 | 0 |
| 9 Simple and self-running | + | + (one log, automatic checks) | − | − | − |

**Observation (claude).** **B, the transparency log, wins outright.** It is the proven model (certificate transparency for web certificates, Sigstore for software).
- **Nobody can rewrite history unnoticed**, including newscash. Anyone can check this mechanically.
- **It keeps the good parts of C and D without their costs.** It takes Bitcoin anchoring, but no token and no fees per write. Mirrors replicate the record the P2P way, but lookup doesn't go through a DHT.
- **It turns copying into participation.** A lab that mirrors the log strengthens it (Q14).
- The original P2P intuition survives where it fits: **storage and replication**, not lookup (Q10).

**User input (2026-11-23).** B, the transparency log (D31).

**5. Steelman.** "An append-only log can never forget. (1) You wanted verdicts to fade so they don't freeze a worldview (#17); a permanent public log of every 'false' is a permanent pillory. (2) The law requires removal: defamation judgments, the GDPR right to erasure, copyright takedowns, court orders, intimate imagery (Q16). You can't comply if you can't delete. (3) Names of eyewitnesses and private people in an immutable public log are a privacy disaster."
Candidate answers:
1. **The log holds fingerprints, not content.** It records only hashes and signatures. Evidence files, texts and names live in the mirrors' storage and can be deleted there. A deletion leaves a visible tombstone ("removed on date D, for reason R") next to the hash. History shows that something existed and was removed, without keeping it.
2. **Fading is computed, not deleted.** The trail stays; expired verdicts lose their current status automatically when cards are computed (D11, D12). The system forgets the *judgment*, not the *record*, which is what #17 asked for.
3. **Personal data never goes into the log in readable form.** Private names and witness identities stay off-log, encrypted or pseudonymous. The log holds only salted hashes, so nobody can confirm a guessed name against it.
4. **Removals are logged too.** Who asked, on what legal basis. Censorship becomes visible instead of silent (like the Lumen database for takedown notices). This keeps D15 intact: removal is shown, not hidden.

These also partly answer Q16: intimate or victim imagery is stored nowhere in the open, and the log holds only a salted cryptographic hash, never a perceptual hash that could be reversed.

**6. Outcome (D32).** All four kept. Q16 largely answered.


## Part 2: Privacy of lookups (started 2026-11-24)

**1. Question.** What does a lookup reveal about what someone (or an agent's user) is reading, and to whom?

**2. Inherited constraints.**
- Agents first (D13); an agent's lookups reveal its users' reading.
- The record is open and mirrored (D31). Nothing is hidden (D15). Simple and self-running (criterion 9).
- The rush needs a demand signal: "enough independent agents asked" (D21), and paying operators' queries aim the rush (D28).
- Prior art: Safe Browsing's local filter answers most lookups offline; hash prefixes alone leak; a relay (Oblivious HTTP) hides who asks; PIR is strong but costly.

**3. Options.**

| | Lookup design | How |
|---|---|---|
| A | **Plain API** | Send a URL or claim, get the card. newscash sees every query |
| B | **Local copy plus relay** | Big agents mirror the whole open record and look up locally. Small agents download a compact filter of all keys with cards, and fetch details only on a candidate hit, through a relay that hides who asks |
| C | **Hash prefixes** | Send only the first bytes of a hash (the Safe Browsing trick) |
| D | **Full cryptographic privacy** | A relay plus private information retrieval for every lookup |
| E | **Public lookups** (weird one) | Publish every query, anonymized, as a public demand signal |

**4. Scoring** (+ good, 0 neutral, − bad).

| Criterion | A Plain API | B Local + relay | C Prefixes | D Full PIR | E Public |
|---|---|---|---|---|---|
| 1 Cost to consume | + | + (local lookups are instant) | + | − (slow, heavy) | + |
| 2 Resistance to gaming | 0 | + | 0 | + | − (fake queries to fake demand) |
| 3 Cold start | + | + (a small record makes a small filter) | + | − | + |
| 4 Cost | + | + | + | − | + |
| 5 Decentralization / capture | − (one party sees all reading; subpoenas) | + (mirrors serve lookups) | 0 (prefixes leak) | + | 0 |
| 6 Legal risk | − (a reading log can be demanded) | + (no reading log exists) | 0 | + | − (privacy law) |
| 7 Coherence | 0 | + (uses the mirrors from D31) | 0 | 0 | 0 |
| 9 Simple and self-running | + | + | + | − | + |

**Observation (claude).** **B wins outright.** Because the record is open and mirrored, most lookups never need to leave the agent. No reading log exists anywhere, so none can be leaked or subpoenaed.

**One consequence to decide.** If lookups are private, they can't be counted, so "enough agents asked" (D21) no longer works as the demand signal. Proposed split: **looking up is private; asking for a check is explicit.** An agent that wants a claim checked sends a separate, deliberate "check this" request. Requests from paying or known operators count toward opening a rush, which also makes fake demand costly. This replaces "queries aim the rush" in D28 with "check requests aim the rush."

**User input (2026-11-24).** B plus the split (D33).

**5. Steelman.** "(1) Handing everyone a full local copy is a gift to copiers (Q14). (2) Fakers can test their fakes offline against the filter. (3) Small devices can't hold the record. (4) Worst: the explicit check request leaks. If a journalist's agent asks 'check this', the request reveals what they are investigating, perhaps before they publish. That can expose a source."
Candidate answers:
1. **Copying is welcome.** Every mirror strengthens the log (D31), and the value lies in the rush and the service, not the data (D28).
2. **Offline testing tells fakers nothing new.** A brand-new fake is never in the record anyway. The filter only says what is already known.
3. **Filters stay small.** Compact set filters scale well (Mozilla's Clubcard covers all web-certificate revocations in a few megabytes, prior-art B; corrected 2026-12-14: about 18 MB in mid-2024, Clubcards about 54% smaller, so roughly 8 MB).
4. **Check requests are anonymous but countable.** The requester proves "I'm a paying or known operator" with an anonymous token, without revealing which one (the Privacy Pass standard, IETF RFC 9576–9578, 2024), and sends it through the relay. Requests can be counted and limited per token, but not linked to who sent them.

**6. Outcome (D34).** All four kept.

## Part 3: Open cases (started 2026-11-24)

**A. Eyewitnesses (Q15, D19).** Undecided earlier between "with protections" and "not yet". Since then:
- The evidence research found that testimony is trivial to invent but earns weight only through independent corroboration. So an uncorroborated witness can't move a verdict much, and including witnesses costs the system little.
- The protections now exist from other decisions: stamp on sight (#39), personal data never on the log (D32), anonymous tokens (D34).
- Remaining risk is to the witness: faces, voices and location metadata in their own material can identify them.
Proposal (claude): **include eyewitnesses with protections.** Material is hashed and stamped on arrival; identifying metadata is stripped from anything shown, with the original kept encrypted off-log; witnesses submit and get paid under a pseudonym via anonymous tokens; their testimony weighs little until independently corroborated.

**B. Adopt the evidence-research rules (#38–#41) as design rules:**
1. **Weight by forgery cost and checkability**, not prestige; strict ranking of time proofs (#38).
2. **Stamp on sight:** every item and candidate earliest copy is hashed and timestamped on arrival (#39).
3. **newscash's own record is at the top of its taxonomy** (#40). Already done by D31.
4. **A verdict's lifetime follows its most volatile supporting item,** cut short by scheduled releases, revocations and institutional shocks (#41).

**Outcome (D35, D36).** Both accepted. Q15 resolved.

## T5 recap (closed 2026-11-24)
1. **The record is a transparency log**: append-only, co-signed by independent mirrors and witnesses, anchored to Bitcoin. Nobody, including newscash, can rewrite it unnoticed (D31).
2. **The log holds fingerprints, not content.** Deletions leave visible tombstones, removals are logged, personal data stays off-log, fading is computed (D32).
3. **Lookups are local and leave no reading log.** Explicit, anonymous-but-countable check requests aim the rush (D33, D34).
4. **Eyewitnesses are in, with protections** (D35).
5. **Evidence is weighed by forgery cost and checkability; everything is stamped on sight; a verdict lasts as long as its most fragile support** (D36).

**Retro.**
- Worked: T5 simplified as the T6 retro asked. Most answers reused earlier decisions (the mirrors, the tokens, the stamping) instead of adding new machinery.
- Side thoughts from the author (#45 cultural effect, #47 the name) again pointed at the deeper purpose. T7 should take them seriously.
