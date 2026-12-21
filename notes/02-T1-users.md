# T1: Users and journeys

Ideas: #4, #5, #28, #29. Tensions: Q8 (before vs. after), Q11 (who actually wants the lookup). Started 2026-11-09.

## The roles

| Role | What they want | What the card means to them | Pays or earns |
|---|---|---|---|
| **Human reader** | Not to waste attention or be fooled; to know quickly whether to bother | A warning or all-clear *before* reading; the evidence if curious | Pays little or nothing (micropayments fail for humans) |
| **AI agent** | Not to ingest fakes into answers, summaries or actions | A machine-readable verdict before ingesting; the "unless X" as a watch condition | Pays per use or by licence (machine payers have no decision cost) |
| **Platform / feed** | Less liability and less rage bait without being the arbiter | A label to attach and an excuse to downrank | Could pay a licence; history says platforms leave |
| **Journalist / newsroom** | Speed on incoming claims; credit for digging | A head start on what's already checked; a market for their evidence | Earns as a finder; may pay for the head start |
| **Finder / verifier / rater** | Money, reputation, the thrill of the rush | The bounty and the "unless X" target | Earns when the verdict holds up |
| **PR / narrative pusher** | Their story to look credible, fast | An obstacle, or a stamp if their claim is true | Net payer (#26, #27) |

## Part 1: Who is the *first* user?

**1. Question.** Which user does newscash serve first, so that the rest can follow?

**2. Inherited constraints.** A card plus evidence map (D9–D12). Thesis D5. Criterion 8. Tensions Q8 and Q11. The consumer pool (Q13, #28).

**3. Options.**

| | First user | Delivery |
|---|---|---|
| A | Human readers | Browser extension overlay on feeds and news sites (the SponsorBlock/DeArrow model) |
| B | AI agents | An API or tool call: "check before ingesting" |
| C | Platforms | The platform shows the card natively, like Community Notes |
| D | Journalists / newsrooms | A desk tool for incoming claims; they are also the first finders |
| E | PR people (weird one) | Sell checking to those who *want* their claims to look credible: "certified by newscash". The liar-pays idea run in reverse, launched from the supply side |

**4. Scoring** (+ good, 0 neutral, − bad).

| Criterion | A Humans | B Agents | C Platforms | D Journalists | E PR first |
|---|---|---|---|---|---|
| 1 Cost to consume | + | + | + | 0 | 0 |
| 2 Resistance to gaming | 0 | 0 | 0 | + | − (paying customers want "true") |
| 3 Cold start | − (empty cards = implied truth) | + (agents tolerate "not checked") | 0 | + (they bring evidence) | 0 |
| 4 Cost per verification | 0 | + (agent demand funds checks) | 0 | + | + |
| 5 Decentralization / capture | + | 0 | − (one platform owns delivery and can leave) | 0 | − (customer capture) |
| 6 Legal risk | 0 | + (no public label) | − | 0 | − (certifying for money) |
| 7 Coherence | 0 | + (machine payers fund the pool, Q13) | 0 | + (users are also finders) | 0 |
| 8 No hoarding, yes to the rush | 0 | + (agent queries signal relevance) | 0 | + | 0 |

**Observation (claude).** Per the T0 retro, I'll let one option win outright: **B, agents first.**
- Before vs. after (Q8) doesn't apply. An agent checks before it ingests, and there is no "consumption cost" to undo.
- Agents tolerate "not checked", so the empty early store doesn't mislead anyone (Q5).
- Agents are the machine payers that can fund the pool (Q13, #28), and their queries are the relevance signal that aims the gold rush (#23).
- The prior art found agents to be the least-served audience.

Human readers come second, via an extension modeled on SponsorBlock/DeArrow, once the store has enough cards. D (journalists) is the strongest *supply* partner, not the first consumer.

**User input (2026-11-09).** Agents first, humans right after (D13).

**5. Steelman.** "Agents first makes the big AI labs your paying customers, and the customer shapes the product. newscash becomes a data supplier to Big AI, the very extraction the HN thread hates. And the labs may simply build their own in-house checker, as X did with Grok, and never pay."
Candidate answers:
1. **Open data, paid convenience** (Wikimedia Enterprise model). Cards and evidence are open. Agents pay for real-time, bulk, guaranteed access.
2. **No dominant customer.** A cap on any single payer's share of the pool (the single-funder lesson), and many small agent operators, not only the labs.
3. **The money goes to the finders**, so the extraction complaint (#28) is flipped.
4. **Be what an in-house checker can't be:** plural, signed and neutral. A lab's own checker is a single arbiter; newscash is the one its users can audit.

**6. Outcome (D14).** All four answers are kept. Serious concern: labs copying the model (Q14).

## Part 2: Storyboards

### Agent journey: "What happened in Paris today?"
1. A user asks their assistant. The agent finds an article built around a viral video: "riot police storm a hospital in Paris."
2. **Before ingesting**, the agent sends the article's claims, or just its URL and the video fingerprint, to newscash. A local filter says "candidate match", and a strict check confirms it.
3. **Hit.** The agent receives the card as data: `verdict: mostly_false`, `p_holds: 0.18`, the line "Video is from Santiago, 2019", `unless: original upload dated this week`, verifiers, expiry.
4. The agent answers with the correct fact first: "There are reports of unrest in Paris. A widely shared video is from Santiago in 2019, not from today." It leaves the fake claim unrepeated where possible.
5. **Miss** (another claim in the article): the card says `not_checked`. The agent's query counts as demand. Many agents asking about the same claim raises its relevance, and the gold rush starts. The agent tells the user "unverified, one source so far" and sets a **watch** on the claim.
6. An hour later a card appears and the watch fires. The agent updates its answer if the user is still in the conversation, or flags it next time.
7. **Money.** The agent's operator pays a flat licence for real-time access. Queries are counted as relevance, not billed per hit. The pool pays finders and verifiers when verdicts hold up.

### Human journey: scrolling a feed with the extension
1. The extension checks each post's link and media against a **local filter**, so nothing about what you read leaves your device unless there's a candidate match.
2. **Card attached before reading** (DeArrow style). On a hit, the post is collapsed and the correct-fact line is shown first: "MOSTLY FALSE · 18% — Video is from Santiago, 2019." Buttons: *skip*, *see evidence*, *show anyway*.
3. **Contested:** the post is shown with a grey frame: "Contested: 2 verifiers disagree. See evidence."
4. **Not checked, but hot:** "Not checked yet · rush on · 340 checks requested in the last hour." This deliberately does not look like "fine" (implied truth effect). If you're a finder, there's a *join the rush* link.
5. **Not checked, quiet:** a small neutral dot, "no card", that is visibly different from an all-clear.
6. **Faded:** "2026 · was judged mostly false · not re-checked."
7. **Money.** The human pays nothing, or joins a membership like Snopes'. Humans are not billed per lookup.

### Cameo: the PR push
A PR firm stakes "true" on its client's claim. That funds a rush to check it, and the card does not move. If the claim holds, the firm earns. If not, it has paid for its own debunk (#27).

**User input (2026-11-09).** Human UI is a minor detail and out of scope for now (D16). Nothing is hidden: no collapsing, and the demand number stays visible (D15). The human storyboard above is an illustration only; ignore "collapsed".

## T1 recap (closed 2026-11-09)
1. Six roles: reader, agent, platform, journalist, finder/verifier/rater, PR pusher.
2. **Agents first, humans right after**; journalists are the key early suppliers (D13).
3. Defences against dependence on AI labs: open data with paid convenience, a cap per payer, money to finders, plural and auditable (D14). Labs copying the model is a serious open risk (Q14).
4. Agent journey: check before ingesting; a miss counts as demand and sets a watch.
5. Principle: newscash adds information and never hides it (D15).

**Retro.**
- Worked: letting one option win outright (agents first).
- Went wrong: I drifted into human UI details (collapse, counters), which the author considers minor. The focus from here is the system: traction, supply, incentives, trust.
