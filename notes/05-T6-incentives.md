# T6: Incentives

Ideas: #2, #7, #9, #11, #18–27, #32, #42. Tensions: Q4 (selection bias, farming), Q13 (who earns, from what money). Criterion 8: no hoarding, yes to the rush. Started 2026-11-22.

Plan for this thread: part 1, **what earns** (the payout rule); part 2, **where the money comes from**; part 3, **attacks** (farming, PR rings, collusion).

## Part 1: What earns?

**1. Question.** Which rule decides who gets paid, how much, and when?

**2. Inherited constraints.**
- Pay for what holds up, never for lookups (D5).
- A verdict has a number and a "holds unless X" (D9). Checkpoints run challenge rounds (D12).
- Agreement counts only across independent parties (D10, D20).
- Agents are the engine of supply (D18). The rush opens by demand or stake (D21).
- Criterion 8. The prior art: every open per-reuse or per-head payout was farmed.

**3. Options.**

| | Rule | How it pays |
|---|---|---|
| A | **Royalty on lookups** (the original #2, as a contrast) | Each time a verdict is read, its sponsor and verifiers earn a share |
| B | **Survival bounty** | Each claim has a bounty. At the checkpoint, contributors whose evidence held up split it, weighted by priority (#11, #24) |
| C | **Information gain** (#32) | Each contribution is scored by how far it moved the claim's number toward the final outcome. Right movers earn in proportion; wrong movers lose their stake to the pool. Refutation counts as much as confirmation (#42) |
| D | **Citation royalties** (#21) | Evidence earns each time a later verdict relies on it, flowing upstream along the chain |
| E | **Liar-funded only** (weird one) | No outside money. Everything is paid from the stakes of those who were wrong: a pure "liar pays" pool (#25, #26) |

**4. Scoring** (+ good, 0 neutral, − bad). Criterion 1 (cost to consume) doesn't depend on the payout rule and is left out.

| Criterion | A Lookups | B Survival bounty | C Information gain | D Citations | E Liar-funded |
|---|---|---|---|---|---|
| 2 Resistance to gaming | − (farmed everywhere) | 0 (obvious claims farmed, #19) | + (obvious claims barely move the number) | − (citation rings) | 0 |
| 3 Cold start | 0 | + (money there from the start) | 0 (needs a subsidy for the first number) | − (nothing to cite yet) | − (no losers yet) |
| 4 Cost per verification | 0 | 0 | + (pays only for information) | 0 | + |
| 5 Decentralization / capture | 0 | 0 | + | 0 | + |
| 6 Legal risk | + | + | − (stakes look like betting) | + | − (pure betting) |
| 7 Coherence | − | + | + (rush, survival, refutation and "liar pays" in one rule) | + | + |
| 8 No hoarding, yes to the rush | − (hold verdicts that get read) | + | + (first movers gain most) | − (hold reusable evidence) | + |

**Observation (claude).** One option wins outright: **C, information gain.** It is the only rule that pays for the *right evidence at the right time* and nothing else. Being early pays (the rush), obvious claims pay nothing, refutation pays, and wrong pushers fund the people who correct them.
- Two costs remain. It needs a **resolution**: someone has to decide what "the final outcome" was. Here that is the checkpoint's challenge round, under bridging agreement. And stakes raise the **betting-law** question (Stage 5).
- **B is the fallback** where staking is not allowed: a bounty paid by priority without anyone losing a stake.
- **A loses.** It is the structure that got farmed everywhere.

**User input (2026-11-22).** C as core, B as fallback (D23).

**5. Steelman.** "Whoever decides the final outcome controls the money. A ring can spend months building fake disagreement histories, so that it passes as independent, and then capture the challenge rounds. The same people can move the number early and then resolve it in their own favour. And many claims never resolve cleanly (intent, contested facts), so the money either sits forever or gets decided arbitrarily. Prediction markets showed that the disputes, and the money, collect exactly in the ambiguous cases."
Candidate answers:
1. **Resolve on evidence first, votes last.** Where checkable evidence settles a question (the settling questions of #33; anchored timestamps, open sensor data, reproducible analysis), resolution is mechanical and anyone can re-check it. Verifier judgement covers only the remainder.
2. **Nobody wins on ambiguity.** If a claim doesn't resolve by its deadline, stakes are returned minus a small fee. The question text and resolution rule are fixed when the claim opens.
3. **Payouts vest over several checkpoints.** Winning one challenge round isn't enough; a later overturn claws back the unvested part. Capturing resolution would mean capturing it repeatedly over months.
4. **Stakers can't resolve.** Anyone with money on a claim is excluded from resolving it (the UMA lesson: in many disputes, voters had stakes in the outcome).
5. **Resolvers are scored too**, against planted test claims (#37), so a captured resolver's record visibly worsens.

**6. Outcome (D24, D25).** All five rules kept. The author worries they are complicated for participants and wants the platform to decide by mechanism, with minimal human interference. Principle D25: the rules are automatic protocol defaults, participants need one sentence, and "unresolved" is the honest automatic answer where the mechanism can't decide.

## Part 2: Where the money comes from (started 2026-11-22)

**1. Question.** Who puts money in, so that the information-gain rule has something to pay out?

**2. Inherited constraints.**
- Payout by information gain; wrong stakes flow to right movers automatically (D23).
- Open data with paid convenience, and a cap on any single payer's share (D14).
- Humans are not billed per lookup (prior art: micropayments fail). Machine payers are the live model (Wikimedia Enterprise, x402).
- The rush opens by demand or by stake (D21). Criteria 8 and 9.

**3. Options.**

| | Source | How |
|---|---|---|
| A | **Sponsors' stakes per claim** | Anyone who wants a claim checked, or wants to back a side, puts money on it (D21, #25) |
| B | **Consumer pool** | Agent operators and platforms pay a flat licence for real-time, bulk access; the pool funds the rush on claims in proportion to demand |
| C | **Wrong stakes** | Recycled automatically from those who were wrong. Not a source on its own: it only moves money that A brought in |
| D | **Grants and donations** | Foundations, memberships, public-interest funds (Cofacts, Wikimedia, Snopes members) |
| E | **Publishers insure their own stories** (weird one) | Outlets stake on their own reporting when they publish (#34). Get it back with a bonus if it holds; fund their own debunk if not |

**4. Scoring** (+ good, 0 neutral, − bad). C is part of the payout rule rather than a source, so it is not scored.

| Criterion | A Sponsor stakes | B Consumer pool | D Grants | E Publisher stakes |
|---|---|---|---|---|
| 2 Resistance to gaming | 0 (payer picks the claims, Q4) | + (demand from many independent agents) | 0 | 0 |
| 3 Cold start | + (anyone can start a claim) | − (no customers before there are cards) | + (money before demand) | 0 |
| 4 Cost per verification | + | + | 0 | + (the publisher bears it) |
| 5 Decentralization / capture | + | 0 (big labs could dominate; the cap helps) | − (one funder can leave or steer) | + |
| 6 Legal risk | − (stakes look like betting) | + (an ordinary licence) | + | − (betting; liability) |
| 7 Coherence | + | + (consumers fund the checks they need) | 0 | + (ties in with stories shipping with evidence) |
| 8 No hoarding, yes to the rush | + | + (demand aims the rush) | 0 | 0 |
| 9 Simple and self-running | + | + (one fee) | 0 (grant processes, committees) | 0 |

**Observation (claude).** **B, the consumer pool, wins as the main source.** It is the only one that grows with use, follows real demand, needs no betting licence, and is a single simple fee. A is the second leg: it lets anyone open a claim early and brings the money that the wrong-stake recycling (C) moves around. D is only a **cold-start bridge**, time-limited, because a single funder leaving is the prior art's most common failure.


**User input (2026-11-23).** B main, A second leg, D a bridge with an end date (D27).

**5. Steelman.** "The data is open, so why would anyone pay? Big labs will mirror the open record for free, and so will everyone else. The pool stays empty, finders don't get paid, and the rush dies."
Note: delaying the open data so that only payers get it in real time would be withholding, which conflicts with D15. So the paid thing can't be the data itself.
Candidate answers:
1. **Pay to aim the rush.** Paying operators' queries count toward opening rushes, so their users' claims get checked first. Money buys investigation, never the card (#27).
2. **Pay for the service, not the data.** Watches that fire when a card changes, streams, bulk queries and guaranteed uptime. Everything stays readable for free, just without the plumbing.
3. **Signed lookup receipts.** Proof that an agent checked a claim at a given time, which an operator can show its users or a regulator as due diligence.
4. **Contribute or pay.** Agents that supply evidence which holds up earn credit against their fee, like the upload/download ratio in BitTorrent. Big labs can pay in checks instead of money.

**6. Outcome (D28).** All four kept.

## Part 3: Attacks on the money (started 2026-11-23)

**Already covered by earlier decisions**

| Attack | Defence | From |
|---|---|---|
| Rings capture resolution | Evidence first; stakers can't resolve; vesting with clawback; resolvers scored on planted tests | D24 |
| Fake independence (many sock puppets agreeing) | Agreement counts only across independent model families, operators and parties who usually disagree | D10, D20 |
| One big payer steers the pool | Cap on any single payer's share | D14 |
| Manufactured ambiguity | Unresolved means stakes returned; question and rule fixed at opening | D24 |
| Griefing: staking against a true claim to keep it "Contested" | Costs money and loses it to the correctors ("the liar pays") | D23 |
| Flooding with cheap agent submissions | Evidence that moves nothing earns nothing; a small stake per submission is lost | D23 |

**Good news: self-dealing gains nothing.** Under information-gain scoring (a market scoring rule), the payouts telescope: what all movers earn together depends only on the starting and final numbers, not on the path. Pushing the number the wrong way with one account and correcting it with another earns no more than moving it straight. (A known property of Hanson's market scoring rules; check in Stage 5.)

**Three gaps**
1. **Money would move the card.** In a pure market, stakes move the number, so a PR firm staking heavily would shift the card. That breaks "money buys investigation, never the card" (#27). Proposed fix: **no move without evidence.** A stake must come with evidence. How far the number moves depends on how the evidence is judged (independent agents, bridging), not on the amount. The stake only sets how much you risk on your evidence holding up.
2. **Farming obvious claims.** Someone opens "the sun rose today" with a silly starting number of 50%, then "corrects" it to 99% and collects the gain. Proposed fix: **the system sets the starting number** (from base rates, #35, and quick agent checks), not the opener. And **the opener funds the starting subsidy**; the pool only subsidizes claims with independent demand (D21).
3. **Laundering by losing on purpose.** Account A deliberately stakes wrong and loses to account B, which moves money from A to B. Proposed handling: flag it for Stage 5 (legal). Possible tools: identity checks above a size threshold, and caps on how much one account can win from one claim.

**Outcome (D29).** All three fixes accepted. The mechanism is now "evidence moves the number, money only sets your risk."

## T6 recap (closed 2026-11-23)
1. **What earns:** information gain that holds up (D23). Being early pays; obvious claims pay nothing; refutation pays like confirmation; wrong pushers fund the correctors. The survival bounty is the fallback.
2. **Resolution** runs by mechanism: evidence first, then a bridging algorithm, otherwise "unresolved" with stakes returned. Payouts vest; stakers can't resolve; resolvers are tested (D24, D25).
3. **Money:** a consumer pool (licences from agent operators and platforms) is the main source, sponsor stakes are the second leg, and grants are a time-limited bridge (D27). Operators pay to aim the rush, for the service, for signed receipts, or in evidence (D28).
4. **Evidence moves the number, money only sets your risk** (D29). Self-dealing gains nothing.
5. **One sentence for participants:** "Bring evidence early. If it holds up you earn; if it's wrong you lose your stake."

**Retro.**
- Worked: the author's push for simplicity (D25, criterion 9) improved the design more than any option I proposed. The steelmans found real gaps (money moving the card).
- To watch: the rule set is growing. T5 should simplify, not add.
