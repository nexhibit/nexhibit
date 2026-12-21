# T4: Where verdicts come from

Ideas: #15, #23, #24, #31, #33, #34, #35, #36. Tensions: Q1 (breaking news is the miss), Q9 (contested claims are the hard part), Q12 (supply is shrinking). Started 2026-11-11.

## Part 1: Who does the checking?

**1. Question.** Who supplies the evidence and checks, fast enough to matter on a breaking story and in enough volume to matter at all?

**2. Inherited constraints.**
- A verdict is an evidence map plus a number plus "holds unless X" (D9). The line needs bridging agreement (D10).
- Agents are the first consumers (D13). Their misses are the demand signal.
- Nothing is hidden (D15). No hoarding, yes to the rush (criterion 8).
- Prior art: a professional check takes hours to a day and costs on the order of $1,000 (reported, unverified); a balanced crowd about $0.90; over 90% of Community Notes never resolve; unreviewed AI checks did not help readers in one study (DeVerna 2024).

**3. Options.**

| | Supplier | How |
|---|---|---|
| A | **Professional fact-checkers** | Accredited organisations (IFCN) do the checks, paid from the pool |
| B | **Open crowd of human finders** | Anyone submits evidence, paid for information gain (#32), as in Cofacts or Community Notes but paid |
| C | **AI agents** | Agents deposit signed checks and evidence, are scored on whether they hold up, and appear on a public scoreboard (#36). They split claims into settling questions and answer the checkable ones (#33) |
| D | **Publishers** | Stories ship with a signed evidence bundle and their own "holds unless X" (#34) |
| E | **Eyewitnesses and the people named** (weird one) | People at the scene, or named in a claim, submit primary evidence: provenance-signed photos and video, documents, a right of reply |

**4. Scoring** (+ good, 0 neutral, − bad). Criterion 1 (cost to consume) doesn't depend on the supplier and is left out.

| Criterion | A Pros | B Crowd | C Agents | D Publishers | E Witnesses |
|---|---|---|---|---|---|
| 2 Resistance to gaming | + | − (sybils, rings) | 0 (floods, shared blind spots; but scored) | 0 (self-interest, one-sided bundles) | − (fabricated captures) |
| 3 Cold start / speed | − (hours to days) | 0 (hours) | + (minutes) | + (minute zero) | + (minutes, if present) |
| 4 Cost per verification | − | + | + | + (publisher bears it) | + |
| 5 Decentralization / capture | 0 (an accredited club) | + | 0 (a few labs make the models) | + | + |
| 6 Legal risk | + | 0 | 0 | + | − (witness safety, privacy) |
| 7 Coherence | 0 | + | + (consumers are also suppliers; a miss becomes a job) | + | + |
| 8 No hoarding, yes to the rush | − | + | + | 0 | + |

**Observation (claude).** One option wins and one loses outright.
- **C wins as the engine.** Only agents are fast and cheap enough for the first hour and for the volume. They are also the consumers, so a miss by one agent becomes a job for others.
- **A loses as a supplier.** Too slow, too costly and shrinking. Professionals may still matter as signers on contested claims (T5).
- **The limit of C:** an agent can only find what is already online. It cannot produce primary evidence. That is what D and E (and B, for local knowledge) supply. So the division is by kind of evidence: agents search and cross-check; humans supply what isn't on the internet yet.

**User input (2026-11-22).** Agents as the engine, humans for primary evidence: yes (D18). Eyewitnesses: undecided between "with protections" and "not yet" (D19, Q15).

**5. Steelman.** "Agents share blind spots and training data, so a thousand agent checks can be one mistake repeated a thousand times. Bridging fails because they aren't independent. And agents can be fed: a PR firm plants fake 'evidence' pages early, agents find and cite them, and the gold rush rewards whoever plants first."
Candidate answers:
1. **Independence counts, not volume.** Agreement only counts across different model families and operators; correlated agents count as one voice (bridging, applied to models).
2. **Evidence weighs by provenance.** Material provably older than the claim (archived, or signed at capture) weighs a lot; fresh unsourced pages weigh little. This builds on the earliest-copy race (#33).
3. **Planted test claims** (#37) measure each model's error rate, and the scoreboard down-weights the ones that get fooled.
4. **Evidence is data, never instructions.** Agents treat what they find as material to check, not as commands, so a planted page can't take over the checker.

**6. Outcome (D18–D20).** Agents are the engine; humans supply primary evidence; eyewitnesses open (Q15); all four defences kept.

## Part 2: The first hour of a breaking story (started 2026-11-22)

Illustrative story: *"Explosion at a chemical plant near Rotterdam, 12 dead, video shows the fireball."* Numbers are made up for illustration.

| Time | What happens | From |
|---|---|---|
| 0:00 | First posts appear. Agents serving their users ask newscash before ingesting: **miss**. The record opens an entry and splits the story into claims: (1) an explosion happened at plant X; (2) 12 dead; (3) the video shows this event. | D13, #33 |
| 0:00 | The agents get "not checked" **plus a base rate**: "first-hour death tolls held up 3 times in 10; first-hour 'video of the event' 6 in 10." | #35 |
| 0:02 | **Settling questions** go public: Does the video exist from before 14:00 today? Has the fire service or municipality said anything? Is there a plant at that location? | #33, D15 |
| 0:05 | Demand from independent agents crosses a threshold and **the rush opens**: a bounty on the claim, and finders start racing. | #23, #24 |
| 0:08 | Agent A finds the same video in a 2023 upload, with an archive timestamp. Anyone can re-check it in seconds. Claim 3's number falls from 0.6 to 0.05. A has priority and is paid at the checkpoint if it holds. | #33, #32, D20 |
| 0:15 | A local outlet publishes with an **evidence bundle**: the fire service's statement and its reporter's photo, signed at capture. Claim 1 rises to 0.9. | #34 |
| 0:30 | "12 dead" is still open: holds unless an official count says otherwise. Two model families disagree, so the claim is **Contested**. | D10, D20 |
| 0:45 | The plant's owner stakes "fewer than 3 dead". That funds the rush; the card doesn't move. | #27 |
| 1:00 | Claim 1 holds (0.92, checkpoint in 24 h). Claim 3 is false, with the correct-fact line "the video is from 2023". Claim 2 is contested until the official count. Watching agents get updates. Nobody is paid yet; that happens at checkpoints. | D9, D12 |

**Fork for this part: what opens the rush on a claim?**

| | Trigger | Strength | Weakness |
|---|---|---|---|
| A | **Demand threshold**: N independent agents asked | Follows real relevance; automatic | Can be spammed; quiet but important claims never trigger |
| B | **Anyone stakes** to open it | Anyone who cares can start it; PR money funds it | Only claims someone pays for get checked (selection bias, Q4) |
| C | **Spread speed**: the story spreads faster than X | Catches viral claims before many agents ask | Needs spread measurement outside newscash |
| D | **Every new claim**, always | No selection bias | Too costly: a rush needs a prize |


**User input (2026-11-22).** Trigger A plus B (D21). The first-hour story "feels right."

**5. Steelman.** "Minute 8 is too fast: a back-dated fake 2023 upload makes newscash spread the error at peak attention." **6. Outcome (D22).** The number moves fast, the line waits for agreement; early numbers show their age and support; earliest-copy evidence needs an independent archive timestamp; a successful challenge cancels the payout.

## T4 recap (closed 2026-11-22)
1. **Agents are the engine of supply; humans supply primary evidence** (D18). Eyewitnesses are open (Q15).
2. Defences for agent supply: independence over volume, provenance-weighted evidence, planted tests, evidence as data (D20).
3. The **rush opens by demand or by stake** (D21).
4. The first hour, in order: miss plus base rate, then settling questions, then the rush, then checkable finds, then publisher bundles, then Contested where models disagree. Payment comes only at checkpoints.
5. Fast numbers, slow lines: early numbers show their age and support (D22).

**Retro.**
- Worked: concrete storyboards; letting one option win outright; the six review ideas slotted straight in.
- Next: the design now leans heavily on *kinds of evidence* (provenance, archives, signatures, checkability). The author asked for deep research on the nature and variety of evidence before T6.
