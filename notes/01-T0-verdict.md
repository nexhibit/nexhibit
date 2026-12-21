# T0: What a verdict is and how long it holds

Ideas: #10, #13, #14, #17 (also #16, #20, #24). Tensions: Q5, Q7. Started 2026-10-25.

## Part 1: What does a stored verdict assert?

**1. Question.** When newscash stores a "verdict" on a claim, what exactly is it saying?

**2. Inherited constraints.**
- Thesis D5: dated, expiring, evidence-backed, signed by many verifiers, re-earned, reasoning trail preserved, pay for what holds up.
- Truth is a dated bet that settles on evidence, not on popularity (#10, #12, #13).
- Evidence sits next to the claim and is itself judged (#16, #20).
- Criterion 8: no hoarding, yes to the rush.

**3. Options.**

| | Option | A verdict says… |
|---|---|---|
| A | **Label** | "Mostly false" (a fixed scale such as true / misleading / false / unverifiable), plus evidence. This is how fact-checkers work today |
| B | **Probability** | "78% likely to survive scrutiny, as of date X." The bet from #10, as a number |
| C | **Evidence map, no verdict** | Nothing on its own. The record holds the claim plus evidence for and against, each with strength ratings (#20). Each reader's trust policy computes the "verdict" |
| D | **Stake** | "I put N behind this surviving." The size of the stake is the signal, as in a market |
| E | **Refutation condition** (weird one) | "This holds *unless* X is found," for example "unless the original video shows another date." Every verdict publishes what would overturn it (Popper) |

**4. Scoring** (+ good, 0 neutral, − bad).

| Criterion | A Label | B Prob. | C Evidence map | D Stake | E Refutation |
|---|---|---|---|---|---|
| 1 Cost to consume | + | + | − | + | 0 |
| 2 Resistance to gaming | 0 | 0 | 0 (cherry-picking) | − (whales) | + |
| 3 Cold start | 0 | + (low-confidence early) | + (evidence accrues) | 0 | 0 |
| 4 Cost per verification | 0 | 0 | + | 0 | − (harder to write) |
| 5 Decentralization / capture | − ("Ministry of Truth") | 0 | + | − | + |
| 6 Legal risk | − ("false" invites defamation claims) | + | + | 0 | + |
| 7 Coherence | 0 | + (scorable later, #11) | + (#16, #20, #21) | + | + (gives an expiry trigger, #14) |
| 8 No hoarding, yes to the rush | 0 | + | + (race for evidence) | − (holding a position) | + (a bounty for finding X) |

**Observation (claude).** The options are layers more than rivals:
- C (evidence map) is the **base layer**.
- A or B is the **compact display** a reader or agent sees before the story (fixes C's weakness on criterion 1).
- E is a **required field**. It tells everyone what evidence to hunt for, which aims the gold rush, and finding X is the evidence-triggered expiry from #14.
- D fails criterion 8 and the prior art (whale capture), so it is the weakest.

**User input (2026-11-09).** The layering stands. The compact face uses **both words and a number**, plus a short line saying *what* is false or true (links to #3, partial verdicts). Draft card:

```
MOSTLY FALSE · 18% likely to hold up
The video is real, but it was filmed in Santiago in 2019, not in Paris this week.
Holds unless: an original upload dated this week turns up.
Evidence: 3 items · 2 verifiers
```

Design rule (from debunking practice, e.g. the Debunking Handbook 2020; to be checked in Stage 5): the line states the **correct fact**, not the false claim, so the card doesn't repeat the fake (illusory truth).

**5. Steelman.** "The one line on the card is a Ministry of Truth through the side door: whoever writes it decides what millions believe, and '18%' looks scientific while it's someone's guess." Answers considered: (1) show the author, and show a line only with bridging agreement; (2) the reader's chosen verifiers write it, at the cost of bubbles; (3) no line until verifiers agree, show "Contested".

**6. Outcome (D10).** A mix of 1 and 3:
- The line shows who wrote it and which verifiers agree.
- It appears only once verifiers who usually disagree accept it (bridging).
- Until then the card reads "Contested: N verifiers disagree, see the evidence."
- Suggested, not yet decided: the number shows the verifiers' track record.

## Part 2: How does a verdict age? (started 2026-11-09)

**1. Question.** When does a verdict stop being shown as current, what triggers a re-check, and what stays?

**2. Inherited constraints.**
- Three claim types age differently: past events, current states, predictions (#14).
- Verdicts expire and the reasoning trail stays; never infinite; revision is normal (#17).
- Expiry is a payout checkpoint (#18).
- Every verdict has a "holds unless X" field (D9).
- There is a "Contested" state (D10).
- Criterion 8: no hoarding, yes to the rush.

**3. Options.**

| | Option | How it works |
|---|---|---|
| A | **TTL by claim type** | A fixed lifetime per claim type: days for current states, years for settled past events, until the resolution date for predictions |
| B | **Evidence-triggered only** | No clock. The verdict stands until new evidence arrives, especially the "unless X". This breaks #17 and is included as a contrast |
| C | **Half-life** | Confidence fades toward "unknown" over time unless re-confirmed. The card shows the fade ("checked 2 years ago, now 60%") |
| D | **Demand-driven** | A verdict is re-opened when the claim resurfaces (it is looked up again, or a story recirculates). Re-checks follow relevance |
| E | **Challenge round** (weird one) | At expiry, a bounty is posted to overturn the verdict. If nobody succeeds within the window, it is renewed, and the original finders and verifiers get paid (#18). If someone succeeds, the challenger wins |

**4. Scoring** (+ good, 0 neutral, − bad).

| Criterion | A TTL | B Evidence only | C Half-life | D Demand | E Challenge round |
|---|---|---|---|---|---|
| 1 Cost to consume | + | + | 0 | 0 | + |
| 2 Resistance to gaming | − (propaganda waits out the TTL) | − (old verdicts fossilize) | 0 | − (spam lookups to force re-checks) | + (overturning needs evidence) |
| 3 Cold start | 0 | 0 | 0 | 0 | 0 |
| 4 Cost per verification | − (re-checks stable facts) | + | + | + | + (cheap when unchallenged) |
| 5 Decentralization / capture | + | − (frozen worldview) | + | 0 | + |
| 6 Legal risk | + | 0 | + | 0 | 0 (betting flag) |
| 7 Coherence | 0 | + (uses "unless X") | + (fits "dated bet") | + (relevance) | + (payout at the checkpoint) |
| 8 No hoarding, yes to the rush | 0 | + (hunt for X) | 0 | + | + (bounty to overturn) |

**Observation (claude).** Again these are layers more than rivals:
- A sets *when* the checkpoint comes.
- "Unless X" (B) can trigger it early at any time.
- C is how the card looks between checkpoints.
- E is *what happens* at the checkpoint.
- D decides which checkpoints get money first.

The real fork is elsewhere: **what does the card show when a verdict expires and nobody re-checks it?**


**User input (2026-11-09).** If nobody re-checks an expired verdict, the card shows it **faded and historical** (D11). The layering (A when, "unless X" early trigger, C display, E at the checkpoint, D priority) is the working model, not yet confirmed.

**5. Steelman.** "A faded 'false' is still read as 'false', and propaganda waits for the fade, then recirculates the claim." **6. Outcome (D12).** Resurfacing opens a new challenge round automatically; faded cards lead with the date; after long silence the verdict word disappears and only the trail link stays.

## T0 recap (closed 2026-11-09)
1. A verdict is layered: an **evidence map** at the base; a **card** with words, a number and one line stating the correct fact; a required **"holds unless X"** field (D9).
2. The card's line names its author and is shown only after **bridging agreement**; otherwise the card says "Contested" (D10).
3. Verdicts age at **checkpoints**: the lifetime is set by claim type, "unless X" can trigger one early, and at each checkpoint a **challenge round** runs. Renewal pays the original finders and verifiers (D12).
4. Expired, unchecked verdicts stay **visible but faded and dated** (D11). They fade further to just a trail link after long silence. A resurfacing claim re-opens automatically.
5. Open for later threads: the TTL values per claim type (T3); who detects resurfacing (T2); the challenge-round economics and the betting-law flag (T6, Stage 5).

**Retro.**
- Worked: scoring options as layers rather than rivals; your short decisions (words plus number, a 1+3 mix, faded expiry) moved things fast.
- To watch: I tend to assemble every option into a layered whole. In T1 I should also push one option to win outright where that's more honest, so the design doesn't become all machinery.
