# Stage 4: Adversarial pass

Attack the whole design at once. Part 1: pre-mortem. Part 2: red team (state propaganda office, rich PR firm, AI lab, troll swarm, deliberate loser). Part 3: fix only what breaks, simplify rather than add (criterion 9). Started 2026-11-29.

## Part 1: Pre-mortem

It is 2030 and newscash has failed. The three most likely stories (claude):

**1. Nobody came.** At launch the record was thin, so agents found nothing on most lookups and didn't bother to integrate. Without lookups, operators saw no reason to pay into the pool for an open record they could mirror for free. Few check requests meant the rush rarely opened, so finders earned little and left. The grant bridge ran out before the pool filled. Echo of prior art: Google switched off its fact-check display for low use (Q11); fact-checking supply shrinks every year (Q12).
*Root:* a two-sided cold start, plus "open data, why pay?"

**2. Quietly captured.** Nobody seized it. A large AI lab mirrored the record (which we welcomed), built faster verdicts on top inside its own assistant, and paid nothing into the pool. Meanwhile "independent agent families" turned out to be three model providers underneath, so agreement between them was correlation, not independence. A few jurisdictions passed truth-label laws that made verifiers liable, and the careful ones left first.
*Root:* the main threat from the evidence research, correlation, plus free-riding by the biggest user.

**3. Gamed by the question.** Rich actors never faked evidence. They wrote the questions. Because the key is the settling question (D43), whoever frames it first decides what gets checked: "How many died?" gets a clean verdict, while "Who fired first?" is never asked, or gets pushed into "matter of judgment". The record filled with true, well-checked, carefully chosen questions. Curation (#43) came back one level up, at the choice of question. Laundering by deliberate losing ran alongside.
*Root:* choosing the question is curation, and the design doesn't yet watch it.

**Observation (claude).** Story 3 is the new finding: it is created by our own T2 decision. Stories 1 and 2 were known (Q11, Q12, Q14) but never attacked together.

**User input (2026-11-29).** Story 3 feels most likely.

## Part 2: Red team

Each attacker gets its best move against the whole design.

| Attacker | Goal | Best attack | What holds | What breaks |
|---|---|---|---|---|
| **State propaganda office** | Its narrative looks verified; inconvenient questions stay unasked | Frames the questions first and floods favourable ones. Issues official records that only it can check. Files removal requests; blocks mirrors at home | Removals are logged and visible (D32); mirrors abroad and local copies (D31, D33); weight by checkability, not prestige (D36) | **B1 question framing.** **B4 a closed state's records** are cheap for the state to fake and nobody outside can check them |
| **Rich PR firm** | Bend verdicts on its client's claims | Stakes big; supplies true but selective evidence; writes the questions and the "unless X"; hires many agents to agree | Money only sets risk, evidence moves the number (D29); usage map and claim splitting (D39–D41); independence clusters | **B1 question framing**, including the "unless X" wording. Otherwise it loses money, as intended (#25–27) |
| **AI lab** | Take the value without paying, or set the agenda | Mirrors the record and free-rides. Most finders and verifiers end up running on its models | Protocol, not company (Q14); check requests aim the rush (D33); copying welcome (D34) | **B2 fake independence:** "independent agent families" share three base models, so agreement is correlation. Free-riding is a business question (Stage 5, Q14) |
| **Troll swarm** | Noise and exhaustion | Floods check requests, kind challenges and identity disputes; plants copies; harasses contributors | Anonymous tokens, rate-limited (D34); kind changes are staked (D39); stamped appearances only (D41); pseudonyms; no bounty targets a person (D37) | Mostly holds. One gap: **identity disputes** (D42) have no stated cost |
| **Deliberate loser** | Move money from A to B cleanly | A stakes on wrong evidence; B, a partner, brings the winning evidence and collects A's stake | Vesting with clawback; stakers can't resolve (D24); telescoping payouts | **B3 laundering:** if losing stakes pay winners directly, losing is a transfer channel |

**Breaks to fix in part 3:**
- **B1 Question framing** (state, PR firm; pre-mortem story 3). The biggest.
- **B2 Fake independence** from shared base models (AI lab; pre-mortem story 2).
- **B3 Laundering** through losing stakes.
- **B4 Records only their issuer can check** (closed states).
- Small: identity disputes need a stake like every other challenge.


**User input (2026-12-05).** The list of breaks stands; start with B1. Association (#52): the Glasperlenspiel, how the collection of parts relates to the whole. Is a question an angle on the whole, or an emphasis on parts of it?

## Part 3: Fixes

### B1 Question framing

**Answer to #52 (claude).** Both. A question **selects** parts (emphasis: "how many died?" lights up the casualties) and **looks from a direction** (angle: it treats the event as a tally, not as a responsibility). Curation of artifacts (#43) works the same way. No single question sees the whole. Only the set of questions approximates it. So the fix is to make the set visible and complete enough, not to judge any one question.

**Options.**

| | Fix | How |
|---|---|---|
| A | **Open questions only** | Anyone can add any question; trust that someone asks the inconvenient one |
| B | **Standard questions** | When an event crosses the rush threshold (D21), the system itself opens a fixed, public set of questions for that kind of event: what happened, when, where, how many affected, who acted, what caused it, who said what. Journalism's old "five Ws and how". The pool funds their opening subsidy |
| C | **Question map** (from #52) | Every event shows all its questions together as one picture: which are settled, open, or never asked from the standard set, and how stakes and check requests are spread across them. Emphasis becomes visible: "90% of the money on this event went to the casualty count, none to the cause" |
| D | **Paired questions** | Whoever opens a question must also open its counter-question |
| E | **Neutral rewriting** (weird) | Every question is rephrased by several independent agent families into a neutral form before it can be keyed |

**Observation (claude).** **B plus C.** B guarantees the inconvenient standard questions exist, whoever paid. C shows the angles and the emphasis without judging them, the same move as the usage map (D40). Both are mechanical. C avoids the fuzzy land the author warned about (D40): its denominator is the event's own list of questions plus the fixed standard set, not "all relevant questions".
- A is what failed in pre-mortem story 3. D doubles the work and assumes every question has one opposite. E hides framing instead of showing it.
- Weak point: **the standard set is itself a framing.** It must be fixed, public, the same for everyone, and changed only rarely, like a constitution.

**Outcome (D44).** B plus C. User: "we really have to work on the 'what' question; that seems tricky."

#### The "what" question

**Why it is tricky (claude).**
1. **"What happened?" is the whole, not a part.** It is the one question that can't be settled by one piece of evidence; it is what all the other answers add up to.
2. **Naming the event is the frame.** "Protest" or "riot", "explosion" or "attack", "incident" or "massacre": the answer to "what" smuggles in the angle.
3. **Boundaries are a frame too.** When does the event start? A strike, or the years of conflict before it? Whoever sets the start decides what counts as cause and what as response.
4. **The key depends on it.** Every other question reads "… in event E" (D43), so whoever names E frames all of them.

**Options.**

| | "What" becomes | How |
|---|---|---|
| A | **A normal question** | "What happened?" with a one-line answer and a number, like any other |
| B | **Observable kernel only** | "What can be observed?": was there a blast, a fire, people injured, a building damaged. Physical facts only |
| C | **No "what" question; the map is the answer** | The event gets a neutral anchor: place (coordinates or an open place ID), time window, first stamped trace. No name. "What happened" is never asked as one question; it is answered by the whole question map |
| D | **Competing names as positions** | Names ("attack", "accident") are matters of judgment with stated definitions (D39), shown side by side |
| E | **Readers write the summary** (weird) | Bridging agreement (D10) writes a one-line description that both sides accept, or none |

**Observation (claude).** **C as the base, B inside it, D for names.** In Glasperlenspiel terms: the whole is not a bead, it is the arrangement. So "what happened" is not a question in the record; it is the question map itself (D44).
- The event is anchored without a name: *something at these coordinates, in this time window, first stamped at T*.
- The standard set's "what" is replaced by **"what can be observed?"**, physical facts only (B).
- **Names are positions** with definitions, never verdicts (D, D39).
- **Boundaries:** the event is only its time window. Earlier history belongs to the question "what caused it?", which is provable later or a matter of judgment, shown as positions.
- A gives the framer exactly what they want. E is attractive, and bridging works for notes, but it produces one summary sentence, which again hides the angles.

**Limits.** Neutral anchors aren't perfectly neutral: place names are disputed (Kyiv/Kiev), so coordinates and open IDs, never names. And some stories are **processes, not events** (a pandemic, inflation, a slow scandal): there is no single place and time, so they are anchored by their claims, not as events.

**Outcome (D45).** The author had thought of the nameless anchor independently, just before reading it. Package recorded provisionally.

### B2 Fake independence

**Problem.** "Independent agent families" (D20, D43) may share a few base models, so agreement is correlation (pre-mortem story 2). Where does agent agreement matter today? Identity keys (D43), resolution and planted tests (D24), agent supply (D20).

**Options.**

| | Fix | How |
|---|---|---|
| A | **Declared diversity** | Agents declare their model provider; agreement must span providers |
| B | **Evidence, not agreement** | Agent agreement never counts as evidence. Only independent evidence origins (sensors, archives, different custodians, the independence clusters) move the number. Agents are searchers, not witnesses |
| C | **Cluster agents by shared errors** | Planted tests (D24) reveal which agents fail the same way. Agents that share errors are one cluster and count once, whatever they declare |
| D | **Humans confirm agreement** | A human check wherever agents agree |
| E | **Pay for correct dissent** (weird) | Reward agents that rightly disagree with the majority |

**Observation (claude).** **B plus C.** B removes most of the problem: agreement between agents never moves a verdict, so it doesn't matter whose model they run. C covers the places where agreement is still used (identity keys, resolution): correlation is measured from behaviour, not declared, so lying about one's model doesn't help. E is already built in: information-gain payouts (D23) pay nothing for repeating the crowd. A can be faked; D breaks criterion 9.

**Outcome (D46).** B plus C.

### Side thought: formal verification (#53)

User: "Programming agents can work with formal verification of code. Is there something we can use to formalize a claim, a map, a question, a set of angles?"

**What formal verification has (claude).** A **spec** (what should hold), a **proof** (a certificate), and a **small trusted checker** that anyone can run. The producer does the hard work; the consumer checks cheaply ("proof-carrying code", Necula 1997). That is our founding idea, "verify once, look up many", in its strictest form.

**Three uses.**
1. **Typed questions (the spec).** A settling question must be writable in a tiny formal claim language: typed fields, open entity IDs, units, ranges, a resolution procedure. If it can be written that way, it is *provable now* or *later*; if not, it is a *matter of judgment*. This makes claim kinds (D38) and the grey zone (D39 answer 1) mechanical.
2. **Verdicts carry a derivation (the proof).** A chain from artifact to answer: hash → timestamp proof → signature → measurement → answer. Mechanical steps are checked by a small open checker. Steps that need judgment (was this staged? is this the right building?) are not hidden; they are listed as **explicit assumptions**, like axioms.
   - Then **an angle is a set of assumptions.** Two positions that disagree differ in which assumptions they accept, and the map can show exactly which.
   - **"Holds unless X" becomes literal:** X is one of the assumptions failing.
3. **Standard questions become obligations.** As a verifier generates proof obligations from code, the event's kind generates its standard questions (D44). The question map shows which obligations are discharged, open, or never taken up.

**Limits.**
- **Formal verification proves code against a spec, not that the spec is right.** Framing moves into the spec. Formalization makes framing explicit; it does not remove it.
- **The world is not formal.** The hard steps stay judgments; formalization only labels them honestly.
- **False precision.** "Formally verified news" would sound infallible. Never call it that.
- **The Semantic Web died of the cost of formalizing.** What may be different now: agents can do the formalizing cheaply. Translating everyday language into formal statements ("autoformalization") is active research and not yet reliable, so the formal language must stay tiny.

**Outcome (D47).** All three kept. User: "although the world is not formal, computer programs have been useful to mankind." Right: programs never needed a formal world, only a formal skeleton with the messy parts handled at the edges. Same here.

### B3 Laundering

**Problem.** Information-gain scoring telescopes (D23): if A moves the number the wrong way and B moves it back, B's gain is A's loss. A and B as partners: A loses on purpose, and B collects clean money.

**What already holds.** Every stake pays a fee (D24); payouts vest with clawback; stakers can't resolve; and everything is public (D15), which makes this a poor channel for hiding money.

**Options.**

| | Fix | How |
|---|---|---|
| A | **Losses go to the pool** | A losing stake never goes to a counterparty. It goes into the common pool, which funds future subsidies |
| B | **Payouts capped by the subsidy** | On any question, total payouts can't exceed that question's subsidy. A partner's deliberate loss can't raise anyone's gain |
| C | **Identity checks** | Know-your-customer checks and limits per person |
| D | **Burn losing stakes** (weird; Bitcoin-like) | Losses vanish entirely |

**Observation (claude).** **A plus B.** Together they cut the line between A's loss and B's gain: the most A can route to B is a share of one question's subsidy, which A doesn't control, minus fees and a vesting delay. It keeps the author's intent (#25–27): the PR firm's lost money still pays the people who clarify reality, just not a partner it chooses.
- C conflicts with protecting contributors (D35, D37).
- D kills laundering, but it also throws away the money that should fund the clarifiers.
- Remaining legal question (money-transmission and anti-money-laundering law) goes to Stage 5.

**Outcome (D48).** A plus B. To check in Stage 5: are capped payouts still big enough to start a rush?

### B4 Records only their issuer can check

**Problem.** A closed state's statistics, a ministry's casualty count, a company's internal numbers: cheap for the issuer to fake, impossible for outsiders to check. D36 already weighs them low, but for many questions they are the only evidence there is.

**What already holds.** Stamp on sight (D36) catches silent revisions: if the issuer changes a published figure later, the old fingerprint shows it. The evidence research found withdrawal and revision are among the main threats.

**Options.**

| | Fix | How |
|---|---|---|
| A | **Exclude them** | Records nobody outside can check don't count at all |
| B | **Count them as assumptions** | By D47 they are listed as an explicit assumption: "given the ministry's figures: N; without them: this range" |
| C | **Issuer track records** | Score issuers like agents: compare their past records with what later became checkable from outside (proxies, audits, leaks, later surveys) |
| D | **Outside proxies alongside** | Pair every issuer-only number with outside proxies: night-time light from satellites, shipping data, prices, satellite images, seismic data. The map shows the gap |
| E | **Issuer stakes** (weird) | Let issuers stake on their own figures |

**Observation (claude).** **B plus C, with D feeding C.** B is automatic from D47 and honest: the verdict shows exactly which number rests on trusting whom. C reuses the scoring we already have, so an issuer earns or loses weight over years. D is what the rush naturally brings in, and it is what C is scored against.
- Real example: comparing official GDP growth with night-time light seen from satellites suggests that autocracies overstate growth by roughly a third (Martinez, *Journal of Political Economy*, 2022). That is C and D working together.
- A leaves many questions empty and punishes honest issuers too. E is a nice fit with the PR-firm logic, but states have money to burn, so it proves little.

### B5 Small: disputes about identity
**Proposal.** One uniform rule: **every challenge costs a stake**, including disputes about whether two claims are the same (D42), kind changes (D39) and challenge rounds (D12).

**Outcome (D49, D50).** Both accepted.

## Stage 4 recap (closed 2026-12-05)
- **Pre-mortem:** most likely failure is story 3, *gamed by the question*: rich actors never fake evidence, they choose the questions.
- **Red team:** the troll swarm mostly bounces off; the real dangers are quiet and well funded. They choose, correlate and route.
- **Fixes:**
  1. Question framing → standard questions plus the question map (D44); events have **no name**, only an anchor in place and time (D45).
  2. Fake independence → evidence, not agreement; agents that share errors count once (D46).
  3. A formal skeleton with labelled judgments: typed questions, derivations with explicit assumptions, an angle is a set of assumptions (D47, #53).
  4. Laundering → losses go to the pool, payouts capped by the subsidy (D48).
  5. Issuer-only records → assumptions plus issuer track records (D49).
  6. Every challenge costs a stake (D50).

**Retro.**
- Worked: the author's associations (the Glasperlenspiel and the whole, the nameless anchor arrived at independently, formal verification) produced the strongest fixes.
- Most fixes reused existing parts (scoring, the pool, assumptions, stamping).
- Watch: Stage 4 added some machinery (standard questions, question map, formal layer). Stage 5 must check that the one-sentence version for participants still holds (criterion 9), and that capped payouts still start a rush (D48).
