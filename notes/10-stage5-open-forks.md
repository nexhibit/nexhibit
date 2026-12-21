# Stage 5: Open forks

Working through `concept.md` section 8. Started 2026-12-06.

## O1 Bootstrap and the AI-lab question (Q14)

Two parts: **part 1, the form** (who runs it, which decides what a lab can take); **part 2, the wedge** (where the first traction comes from).

### Part 1: The form

**1. Question.** What kind of thing is newscash, such that an AI lab copying it is a win rather than a loss?

**2. Inherited constraints.**
- Open data, copying welcome, mirrors strengthen the log (D14, D34). A cap on any single payer's share (D14).
- A consumer pool funded by operators (D27). Mechanism decides, not committees (D25). Standard questions need a slow, public way to change (D44).
- Prior art: Factland stalled on crypto regulatory uncertainty; Google switched off its fact-check display.

**3. Options.**

| | Form | Precedent |
|---|---|---|
| A | **Company with open data** | A startup selling the service |
| B | **Open protocol plus a small non-profit foundation** | Let's Encrypt (run by a non-profit, funded by large sponsors); Certificate Transparency (an open standard; logs run by several companies, kept honest by independent monitors) |
| C | **Pure protocol, no organisation** | Bitcoin: the pool as a smart contract |
| D | **Cooperative owned by contributors** | Platform co-ops |
| E | **Labs as members** (weird one) | Invite the AI labs to run logs and mirrors and pay into the pool as founding members, each capped |

**4. Scoring** (+ good, 0 neutral, − bad).

| Criterion | A Company | B Protocol + foundation | C Pure protocol | D Co-op | E Labs as members |
|---|---|---|---|---|---|
| 1 Cost to consume | + | + | 0 | + | + |
| 2 Resistance to gaming | 0 | + | 0 | 0 | 0 |
| 3 Cold start | + (fast) | 0 | − | − | + (money and reach on day one) |
| 4 Cost | 0 | + | − | 0 | + |
| 5 Decentralization / capture | − (can be bought) | + (nobody owns the log) | + | 0 | − (alone) / + (with B) |
| 6 Legal risk | 0 | + (a clear legal home) | − (Factland) | 0 | 0 |
| 7 Coherence | − (owner vs. "nothing hidden") | + (the record is already a CT-style log, D31) | 0 | 0 | + |
| 8 No hoarding | − (equity to sell) | + | − (tokens invite speculation) | 0 | 0 |
| 9 Simple and self-running | + | + | − | − (governance) | + |

**Observation (claude).** **B as the form, E as the adoption strategy.**
- B mirrors where our record already comes from: Certificate Transparency is run partly by the very companies it watches, and that is fine, because nobody's log can lie without the witnesses noticing.
- E turns the threat into the plan: a lab that runs a mirror, sends check requests and pays into the pool (capped) is the win state.

**Reframing Q14: what can a lab copy, and what not?**
- **Can copy:** the data (welcome), the mechanism (open). Then a copy is just another mirror.
- **Can't copy:**
  1. **History.** Stamps can't be backdated. A record started later has no earlier fingerprints. Every day newscash runs, the lead grows.
  2. **Neutrality.** A lab's own verdicts are suspect on itself, its rivals, its home government and its model's answers.
  3. **Independence.** A lab's own agents form one error cluster and count once (D46). It needs the others.
  4. **The network.** Finders, witnesses and publishers stamp their evidence where everyone else does.

**Outcome (D54).** B plus E. The danger is timing, not copying.

### Part 2: The wedge

**1. Question.** Where does the first traction come from, while the record is still thin?

**2. Inherited constraints.** Agents first, journalists as early supply (D13). History is the moat, so start stamping early (D54). Pre-mortem story 1: "nobody came" because the empty record gave no value. Simple and self-running (criterion 9).

**3. Options.**

| | Wedge | How |
|---|---|---|
| A | **One domain of physical events** | Disasters, explosions, earthquakes, fires: sensor-rich (seismic, satellite, fire data), mostly provable now, less political |
| B | **Newsrooms first** | Offer journalists stamping and evidence bundles: timestamped proof of their reporting, useful against "fake news" accusations |
| C | **An agent tool first** | A "check before ingesting" tool for agent builders; on a miss, base rates and an open rush |
| D | **Recycled media first** | The usage map for viral images and video: "this video is from 2019, first seen elsewhere." The earliest-copy race (#33). Works on a thin record, because the old copies already exist on the web; agents only have to find them |
| E | **A free notary first** (weird one) | No verdicts at all at the start: anyone, agent or newsroom, stamps what they see, free. The record and its history grow from day one; verdicts come later |

**4. Scoring** (+ good, 0 neutral, − bad).

| Criterion | A Physical events | B Newsrooms | C Agent tool | D Recycled media | E Free notary |
|---|---|---|---|---|---|
| 1 Cost to consume | + | 0 | + | + (one line: "from 2019") | 0 (no verdict yet) |
| 2 Resistance to gaming | + | 0 | 0 | + (mechanical, D41) | 0 (spam stamps) |
| 3 Cold start | 0 (waits for events) | 0 | − (misses on a thin record) | + (evidence already exists) | + |
| 4 Cost | 0 | 0 | + | + | + |
| 5 Decentralization / capture | + | 0 | + | + | + |
| 6 Legal risk | + | + | 0 | + (dates and places, no verdicts on people) | + |
| 7 Coherence | + | + (supply, D18) | + (D13) | + (stamp on sight, usage map) | + (history moat, D54) |
| 8 Rush | + | 0 | 0 | + (earliest copy wins) | − (nothing to race for) |
| 9 Simple and self-running | + | 0 | + | + | + |

**Observation (claude).** **D wins, on top of E.**
- **E runs underneath from day one:** stamping is free for everyone, so the history moat starts growing before any verdict exists.
- **D is the first thing that pays off:** recycled and mislabelled media is a common kind of breaking-news fake (fact-checkers report it often; UNVERIFIED as a share). It needs no judgment and no politics, only an earliest copy, and the old copies already sit on the web. A thin record is no problem, because the agents' search creates the value on demand.
- **C is the channel**, not the wedge: agent builders get the tool, and its first answers are the recycled-media ones.
- **A is the natural second domain**, the first one with full verdicts. **B joins as supply** once stamping is free.

**Outcome (D55).** D on top of E. O1 closed.

## O4 The one-sentence check (criterion 9)

**Test.** After Stage 4, can every role still take part with one sentence?

| Role | Sentence | Verdict |
|---|---|---|
| Finder | "Bring **public** evidence early. If it holds up you earn; if it's wrong you lose your stake." | Holds; one word added (D37). Which questions pay is the mechanism's job |
| Witness | "Give what you saw. It's protected and counts once something independent confirms it. Never paid, never exposed." | Holds |
| Reader | "Look up any claim locally, before you read it. Nobody learns what you looked up." | Holds |
| Operator | "Pay into the pool for the service and to aim the rush, or contribute evidence instead." | Holds |
| **Claimant** (new: politicians, companies, issuers whose claims are recorded) | "Say which reading you meant. Until you do, your words are read the way your audience understood them, and your own numbers count as your word until outside evidence backs them." | **New role** surfaced by D49 and D53. Two sentences; candidate to shorten |

**Finding (claude).** The roles stay simple; **the mechanism has grown.** Stage 4 added standard questions, two maps, a typed language, clustering, caps. A mechanism nobody can audit is its own kind of capture. Proposal: **simplify by unifying**, not by cutting.

1. **Three verbs.** Everything anyone does is one of: **look** (free, private), **give** (evidence, no stake, no pay: witnesses), **stake** (evidence plus money at risk). Opening a rush, challenging, changing a kind, disputing a match: all are *stake*. (Unifies D21, D39, D42, D50.)
2. **One track record.** Agents, resolvers, verifiers and issuers are all scored the same way: against planted tests and against what later held up. Shared errors cluster. (Unifies D20, D24, D46, D49.)
3. **Maps show, never judge.** The usage map and the question map are one idea: show the whole, earliest first, counted by independent origin. (Unifies D40, D41, D44.)
4. **A small kernel.** All rules live in one open reference implementation, kept small enough to read; any change goes through the slow, public path of the standard set (D44).

**Outcome (D56, D57).** Both accepted. O4 closed.

## O3 Is the rush still strong with capped payouts? (D48)

**Rough model (claude; order of magnitude only, all assumptions UNVERIFIED).**

| Item | Recycled media (wedge) | Full question |
|---|---|---|
| Cost of one agent attempt (model tokens plus searches) | $0.10–0.50 | $0.50–2 |
| Serious competitors per question | ~10 | ~10 |
| Subsidy needed so the field breaks even, with margin (≈ competitors × cost × 2) | **$2–10** | **$10–40** |
| Volume at start | ~1,000 artifacts a day | ~100 events a day × 7 standard questions |
| Yearly cost | **~$0.7–3.7 million** | **~$2.5–10 million** |

At ten times the volume, tens of millions a year: a foundation budget, carried by the pool with each member's share capped (D14, D54).

**Finding.** The cap is harmless for routine questions: there the rush is driven by the subsidy, not by losers' stakes. **It hurts where the rush matters most:** heavily contested questions where a rich actor stakes big. Before the cap, finders could win big there; now the loser's money goes to the pool and the subsidy stays small.

**Proposed fix: the subsidy grows with the stakes.** A question's subsidy = a base amount (by kind and demand) **plus a small share (say 10%) of everything staked on it**, paid from the pool.
- Contested questions attract a bigger rush automatically: the more someone tries to push, the more finders are paid to look.
- Laundering stays bad business: to raise a partner's possible gain by 10, A must stake 100 and lose it, about 90% lost before fees.
- It fits the author's intent (#25–27): the harder the PR firm pushes, the more it pays the clarifiers.

**Outcome (D58).** Accepted. O3 closed.

## O5 The first standard question set, and how it changes (D44)

**1. Question.** What is in the first standard set, and who may change it?

**2. Inherited constraints.** Events are nameless (D45). No bounty targets a person; no "unless X" may require identifying a private individual (D37). Simple and self-running (criterion 9). The set is fixed, public, the same for everyone, changed rarely (D44).

**A trap first (claude).** If the set depends on the **kind of event**, then choosing the kind chooses the questions. "Attack" brings "who is responsible?"; "accident" brings "what failed?". The kind becomes the frame again.

**Content options.**

| | Set | How |
|---|---|---|
| A | **Per event kind** | Separate sets for attacks, accidents, disasters, elections… |
| B | **One universal set** | The same questions for every event; detail grows as sub-questions triggered by observed facts |
| C | **Plural sets** | Several sets maintained by different groups, all shown (like browsers' separate lists of trusted certificate authorities) |

**Proposal (claude): B, one universal set of seven questions.**
1. **What can be observed?** Physical facts only (D45).
2. **When?** The time window, and the earliest stamped trace.
3. **Where?** The anchor.
4. **Who and what was affected, and how many?**
5. **Which organisations or public roles acted?** Never private individuals (D37).
6. **What caused it?** Usually provable later or a matter of judgment.
7. **Who said what?** "Did X say Y?" (D43).
Detail grows underneath: if the observed facts include casualties, "how many?" opens; if they include a statement, "did X say Y?" opens. Triggers come from observations, never from a label.

**Change options.**

| | Who changes the set | How |
|---|---|---|
| A | **The foundation board** | Decides changes |
| B | **Fixed forever** | Never changes |
| C | **A slow, public, staked process** | Anyone proposes a change with a stake; long public period; adopted only with bridging agreement among contributors who usually disagree, weighted by track record (D10, D56); takes effect after a delay; versioned, old versions stay readable |
| D | **Popularity** | The set follows the questions asked most |
| E | **Adoption** (weird one) | A question anyone adds becomes a candidate if diverse clusters keep asking it across many events for a long time |

**Proposal (claude): C, with E as the source of candidates.** The foundation writes the first set once, publishes its reasons, and has no power over later changes. A board (A) is a capture point; fixed forever (B) can't learn; popularity (D) lets the majority frame.

**Outcome (D59, D60).** Accepted. O5 closed.

## O6 The typed claim language (D47)

**1. Question.** How small can the language for settling questions be, and what if agents formalize unreliably?

**Options.**

| | Language | How |
|---|---|---|
| A | **Full logic** | A Lean-style formal language: anything can be stated precisely |
| B | **Statements with qualifiers** | Wikidata's model: subject, property, value, plus qualifiers |
| C | **A tiny fixed vocabulary** on top of B | About 20 properties, reusing Wikidata's where possible |
| D | **Free text with a few fields** | What D42 sketched |
| E | **Defined by examples** (weird one) | No grammar; each question type is defined by a set of worked examples |

**Proposal (claude): C.** A settling question has five parts:
1. **Subject:** an open entity ID, an event anchor (coordinates, time window), or an artifact hash.
2. **Property** from a small list, for example: *occurred*, *count affected* (dead, injured, displaced, damaged), *located at*, *time of*, *earliest appearance of*, *said* (speaker, exact words), *acted* (organisation, action from a short list), *value of* (a statistic with unit and source), *status of* (a law, a ruling), *depicts* (is this artifact from this place and time?), *caused by*.
3. **Answer type:** yes/no, a number range with unit, a time, a place, an entity.
4. **Qualifiers:** "as of" date, a definition reference (for labels, D39), a reading number (D51).
5. **Resolution rule:** which kind of evidence settles it, and by when (D24).

If a question can't be written this way, it is a matter of judgment (D47). The vocabulary grows only through the slow path of D60.

**Unreliable formalization is handled by what we already have.** A key counts only when independent agent clusters produce the same one (D43, D56). When they disagree, that disagreement is itself a signal: the sentence is probably ambiguous, and it gets split into readings (D51). **Agents disagreeing on the formal form is a "Who's on First?" detector.**

- A is too heavy for agents and readers (criterion 9). D is what C refines. E can't be checked mechanically.

**Outcome (D61).** C accepted. O6 closed.

## O7 Thesis wording and naming

### Thesis, revised for D37, D44–D47, D52, D54–D56

> **[Name] is an open protocol for a tamper-evident record of what can be known about news claims, and of what can't.** Every claim is asked as a question and sorted first: provable now, provable later, or a matter of judgment. Agents race to find public evidence; people give what they saw, protected and never paid. **Evidence moves the answer; money never does.** Answers are dated bets that must be re-earned. Every judgment step is shown as an assumption, every question as one angle on the whole, and nothing is hidden. The record judges claims, never minds. It is kept by a small foundation, paid for by the agents and platforms that read it, and nobody can rewrite it.

Short forms: for finders, *"Find it first, prove it, get paid if it holds."* For the system, *"Three verbs, one track record, maps that show."* For the opening line, *"Before your agent believes a video, it knows where it came from."* (D55)

### Naming

**Observation (claude).** Two things need names: the record (the protocol) and the play project (#50). They want different names.
- **The record** needs a plain, translatable, sober name: it will be cited by agents, lawyers and newsrooms.
- **Glasperlenspiel** fits the play project best (#50). For the core it carries a risk: in Hesse's novel, Castalia is a detached elite playing beautiful games far from the world.
- **newscash:** the "cache" pun keeps the original intuition (#1), but "cash" suggests money for news, against criterion 8.

Candidates for the record (claude): **Firstseen** (the earliest copy, the first stamp, the wedge); **Backwards** (Kierkegaard, #51); **Claimlog**; or keep **newscache** with the spelling fixed. Trademark checks belong in O8.

**Outcome (D62, D63).** Thesis accepted. Glasperlenspiel names the play project; the record's name stays open, "newscash" as working name.

## Remaining
- **O2 Legal exposure** and **O8 source verification**: need web research. Plan: one research pass (betting and prediction-market law; money transmission and anti-money-laundering; defamation and truth-label laws; the received-reading rule; removals; trademark check for candidate names) plus the twelve sources in concept.md section 10.
- **O9 The play project:** parked as its own project (D40, D63); only a short paragraph in concept.md.
- Then: update concept.md to draft 2 (D54–D63 and the research results), and a Stage 5 retro.

## O8 Source verification (direct web searches, 2026-12-14)

| Source | Result |
|---|---|
| Brashier, Pennycook, Berinsky, Rand, *PNAS* 118(5), 2021 | **Confirmed.** Tags after a headline cut misclassification a week later by 25.3%, during by 8.6%, before by 5.7% (N = 2,683). Caveat by the authors: mindless scrolling may shrink the advantage. Q8 stands for humans |
| Pennycook, Bear, Collins, Rand, *Management Science* 66(11), 2020 | **Confirmed.** Tagging some false headlines made untagged ones seem more accurate; adding "TRUE" labels to some true headlines removed the effect. Supports showing "checked true" and "not checked" explicitly |
| Martínez, *Journal of Political Economy* 130(10), 2022 | **Confirmed.** Autocracies overstate yearly GDP growth by about 35% (e.g. 2% reported as 2.7%), measured against night-time lights. The 2018 working paper gave a factor of 1.15–1.3 |
| Rogers, Zeckhauser, Gino, Norton, Schweitzer, *JPSP* 112(3), 2017 | **Confirmed.** Paltering = true statements creating a false impression. Palterers see it as more ethical than their targets do; targets treat it much like lying |
| Mozilla CRLite / Clubcard filter size | **Corrected.** "6.7 MB" not found. Mid-2024 CRLite filter about 18 MB with daily updates about 800 kB; Clubcards about 54% smaller (so roughly 8 MB). The point holds: all web certificate revocations fit in a few megabytes |
| Semantic-cache hijack "86%" | **Corrected.** 86% is a *hit rate* for response hijacking in CacheAttack (arXiv 2601.23088); a separate NDSS 2026 paper reports attack success rates of 81–89% across GPTCache and cloud caches. The point holds: embedding similarity as a key is easy to hijack |
| *Behind the Curve* (2018) | **Confirmed (one source).** The ring laser gyroscope (about $20,000) showed a drift of 15 degrees per hour, what a rotating Earth predicts |
| Privacy Pass | **Confirmed:** RFC 9576 (architecture) and RFC 9578 (issuance), June 2024. RFC 9577 (the HTTP authentication scheme) from general knowledge |
| Factland | **Partly.** Fortune (Oct 2024): main obstacle was US crypto regulatory uncertainty. Its newsletter has relaunched; current status unknown |
| FTC Policy Statement on Deception (1983), "net impression"; Hanson's market scoring rules (telescoping) | Not searched; well-established, from general knowledge |
| Royalty-farming cases (prior art) | Not re-checked |

## O2 Legal exposure (direct web searches, 2026-12-14; not legal advice)

**1. Staking on claims looks like betting or derivatives almost everywhere.**
- **US:** event contracts are legal on CFTC-registered exchanges, but states are fighting them in court. Appeals courts are split: the Third Circuit sided with Kalshi; the Ninth (Aug 2026) and Sixth (Sep 2026) ruled against it. The CFTC has sued several states. Contracts on politics and economics are less contested than sports. Moving fast; no Supreme Court ruling yet.
- **EU:** ESMA (July 2026): binary event contracts on financial underlyings are financial instruments (retail binary-options ban); contracts on sports or politics fall under **national gambling law**. Reportedly no platform holds an EU authorisation for retail.
- **UK:** the FCA (March 2026) puts non-financial event contracts under the **Gambling Commission**.
- **Implication:** a stake that can be lost for being wrong and won for being right, on the outcome of a news claim, is very likely a regulated bet or derivative in all three. Factland's obstacle was the crypto version of the same problem.

**2. Bounties without a stake are much safer.** Gambling needs prize, chance and consideration (payment or risk of loss). A bounty with no entry fee, judged on merit (like a bug bounty), removes the consideration and is generally treated as a skill contest. Strict "any material chance" tests exist (New York), so a legal review is still needed.

**3. Defamation (US).** *Stossel v. Meta* (N.D. Cal., Oct 2022): a defamation suit over "Missing context" and "Partly false" fact-check labels was dismissed with prejudice; the court treated the labels as the reviewer's subjective interpretation, not actionable statements of fact, and granted anti-SLAPP motions. Encouraging for the US; stricter jurisdictions (UK, Germany) not checked. Our cards are more fact-like (a number, a correct-fact line), so showing the derivation and its assumptions (D47) and "claims, not minds" (D52) matter legally too.

**4. Money transmission and anti-money-laundering:** not searched. Much simpler if no stakes are held: paying bounties is like paying contractors.

### The fork this opens: stakes or bounties?

| | Model | Effect |
|---|---|---|
| A | **Keep staking, get licensed** | A CFTC-registered exchange in the US; no retail route in the EU today. Expensive, slow, country by country |
| B | **Bounties and bonds, not bets** | Finders put no money at risk on the outcome. They are paid from the subsidy for information gain that holds (scoring unchanged). Being wrong costs **standing** (track record, D56), not money. Fabrication or misrepresentation forfeits a small **conduct bond**. Sponsors and PR firms **pay to ask**: money goes into a question's subsidy and never comes back (D58 then means the subsidy grows with what is paid in) |
| C | **Stakes for organisations only** | Professionals stake, individuals get bounties. EU still needs authorisation; complex |
| D | **Reputation only** | No money at all (Cofacts) |

**Observation (claude).** **B.** It keeps the core (information-gain scoring, the rush, the subsidy, losses never paying a partner) and removes the bet. Trade-offs:
- The "liar pays" effect gets cleaner and weaker: a PR firm can pay to push a question, but can never win money back, so fewer liars will play (#25–27).
- The verbs become **look, give, find, ask**.
- Finder sentence: "Bring public evidence early. If it moves the answer and holds, you earn. If it's wrong, you lose standing, not money."

**Outcome (D64).** B: bounties and bonds, not bets. Revises D23, D29, D48, D50, D56, D58. O2 and O8 closed for this stage; a lawyer's review remains before any launch.

## O9 The play project
Parked as its own project (D40, D63): **Glasperlenspiel**, counter-curation as play on top of the open record. Only a paragraph in concept.md.

## Stage 5 recap (2026-12-14)
- O1: open protocol plus foundation, labs as capped members, history as the moat (D54); wedge: free notary plus recycled media (D55).
- O4: four verbs, one track record, maps that show, a small kernel; the claimant role (D56, D57, D64).
- O3: the subsidy grows with what is paid in (D58).
- O5, O6: the universal seven and their slow change process; a tiny claim language (D59–D61).
- O7: thesis revised; Glasperlenspiel names the play project (D62, D63).
- O8, O2: sources checked, two numbers corrected; **bounties and bonds, not bets** (D64).
- `concept.md` draft 2 written.

**Retro.**
- Worked: direct searching was cheap and changed the design where it mattered (D64). Checking sources found two wrong numbers, neither of which changed a conclusion.
- The biggest change of the whole brainstorm came from the law, not from the attackers: the betting element was the weakest part, and removing it made the design simpler.
- Watch: the author's original "PR people pay into the system" idea survives in a weaker form. Worth revisiting if a legal route for stakes appears.
