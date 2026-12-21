# Independent review of concept draft 2

*Date: 2026-12-14. Reviewer's lens: half mechanism-design economist, half systems builder (simplest thing that works, adversarial protocol thinking, and a long view of who ends up holding power). The reviewer did not take part in the brainstorm.*

---

## 1. Verdict in brief

Yes, part of this is worth building, but a much smaller part than the concept describes, and in a different order. The strongest idea is the dated, tamper-evident memory: stamp on sight, earliest copy, and "was this knowable by date T?". That layer has a clear ground truth, a cost to fake that only rises with time, and value that compounds every day it runs. It also needs no judgment of anyone's mind. The second-strongest idea is keying claims by their settling question rather than by their words. The single biggest risk is a layer the concept never really specifies: whoever turns evidence into the number. "Evidence moves the answer; money never does" is a fine principle. But it means some evaluator decides how far each piece of evidence moves the number, and that evaluator decides who gets paid, which claims get a verdict, and what agents believe. All the power and all the gaming collect there. The concept names it only in passing ("verifiers who usually disagree", "resolvers"). The second risk is plain money. The record is an open public good, and nobody yet has a concrete reason to pay for it. Build the notary and the provenance service now. Treat the bounty economy, the universal seven and the claim language as research until the first layer has users.

## 2. What I like

**The record is a clock, and clocks are good institutions.** Section 5.8 is the most mature part of the design: an append-only log of fingerprints, co-signed by independent mirrors and anchored to Bitcoin. This is the proven Certificate Transparency pattern. A stamp says only "this exact thing existed by this time", so its value needs no agreement about meaning. It is cheap to make, nearly impossible to backdate, and worth more the older it gets: a moat that grows by itself. The concept is right that history is what a lab cannot copy (D54).

**Weighing evidence by cost to fake, not by prestige (D36).** This is good information economics. A signal is credible when it is expensive to send falsely, and the ranked list of time proofs puts that into practice. It also moves trust away from institutions and toward checkable artifacts. That is the right direction for a system meant to outlive the institutions it watches.

**Keying by the settling question (D43).** "How many died in event E?" holds every asserted answer over time. This avoids the classic error of keying on surface text, which paraphrase and translation break. It turns "12 dead" against "14 dead" into one record with a history, not two rival records.

**Agreement is not evidence (D46).** Many crowd systems count heads. Here only independent evidence origins move the number, and copies of one source count once. This is the right answer to correlated AI agents, and it is stated cleanly.

**Nameless events and the question map (D44, D45).** The pre-mortem found the real attack: rich actors write the questions, they don't fake the evidence. The fix is to anchor events by coordinates and time, and to show every question with the money and attention spread across it. That is a genuinely good idea. It makes framing visible without ruling on it.

**Dropping the bet (D64).** Moving from stakes to bounties was forced by law, but it also helped the design. The PR-firm-funds-the-clarifiers story was always weaker than it sounded. Real liars rarely want to bet in public on their own lies. The concept is honest that this effect is now weaker.

**Issuer records as assumptions (D49) and claims, not minds (D52).** "Given the issuer's figures: N; without them: this range" is how a careful statistician treats a source nobody outside can check. And "was this knowable by T?" can be checked, while "did they lie?" cannot. Both keep the record honest about what it knows and stop it becoming a tool for denouncing people.

## 3. What I dislike or distrust

### 3.1 The evaluator is the whole system, and it is missing

Follow one bounty. A finder submits evidence. "Independent checks" judge how far it moves the number (D29). The finder is paid by how far the number moved toward "the final outcome" (D23), which is whatever survives later checkpoints, judged by other evaluators. So finders win by predicting what evaluators will conclude, not what is true: a Keynesian beauty contest. For recycled media this is harmless, because the ground truth is mechanical: an earlier, independently timestamped copy exists or it doesn't. For death tolls, causes or "who acted", the evaluator's model *is* the truth the system pays for.

The concept needs one page on who the evaluators are in version 1 (a model? a panel? a fixed rule?), how they are paid and scored, and who can replace them. Today this sits behind a few words in the card description.

### 3.2 Information-gain scoring without stakes is no longer a scoring rule

Hanson's market scoring rule works because traders pay for every move: move the price the wrong way and you lose. Payouts then telescope (the total depends only on the starting and final numbers), so pushing the number in circles earns nothing. D64 removed the loss. Four things follow.

- **Telescoping is gone.** Right movers are paid and wrong movers pay nothing. The cap per question (D48) saves the budget, but the mechanism is now a contest for a fixed pot, not a scoring rule.
- **Finders no longer report beliefs.** They submit evidence; evaluators move the number. "Information gain" is really a formula for splitting credit, and should be judged as one.
- **It rewards selective submission.** Genuine evidence that points against the answer a finder expects to win earns nothing and costs standing. So rational finders hold back true but inconvenient evidence. That is herding, built in. "Refutation counts like confirmation" helps only when the refutation wins.
- **Order effects.** When two pieces of evidence matter only together, whoever submits the second gets most of the move, which rewards waiting. A public stream of submissions also invites front-running. You need commit-then-reveal (submit a hash first, the content later) at minimum.

My recommendation: pay for *verified evidence facts*, not for moving the number. "This file existed at this URL by this date, with an independent timestamp." "This sensor reading exists and matches this place and time." These can be checked mechanically, whichever way they point. Use number movement, if at all, only for a small share of the reward.

### 3.3 The rush wastes most of its own money

The budget model (notes/10, O3) sizes the subsidy to cover about ten competing agents per question at twice their cost. In a winner-take-most contest, entrants keep coming until their combined spending roughly equals the prize. Economists call this rent dissipation. Ten agents running the same reverse-image search so one can win means most of the subsidy pays for duplicated work. Speed comes from the first competent searcher, not the tenth.

A simpler mechanism costs a fraction: **propose and challenge** (optimistic verification). One searcher, assigned in rotation or by cheap auction, posts an answer with its derivation at once, marked as young. Anyone who later finds a better answer, such as an earlier copy, gets a bounty. You pay for improvements, not parallel attempts. prior-art.md already notes this pattern from UMA; make it the core.

### 3.4 Sybils and spam are bounded weakly

The conduct bond is lost only for fabrication, which takes a slow judgment to prove. Genuine but irrelevant material costs nothing to submit, except to the evaluators who must assess it. **Evaluation cost is the real denial-of-service surface:** an attacker needn't fool the system, only bury it.

Standing is per identity (a sybil is one actor posing as many). If zero-standing identities can earn, sybils pay; if not, newcomers can't enter. Pick a path, for example slower vesting and a submission quota that rises with standing.

Clustering by shared errors on planted tests (D46) catches lazy correlation. It misses a group that answers the tests honestly and colludes only on the few claims it cares about. And planted tests work only if they look exactly like real claims; once agents know they exist, spotting them becomes a skill worth learning. Goodhart's law (a measure that becomes a target stops measuring) bites here.

### 3.5 Who pays, and why?

The pool is the main money source, and D28 gives four reasons operators would pay for open data. Honestly assessed:

- "Aim the rush" is valuable only once the rush works.
- "Pay for the service" (streams, uptime) is real, but cheap to replicate from a free mirror.
- "Signed lookup receipts as due diligence" is the best one. It needs a regulator or an insurer who asks for them, and none does yet.
- "Contribute evidence instead" adds supply, not money.

Certificate Transparency did not spread because of incentives. It spread because Chrome required it. Who is the Chrome here? Plausible payers, all concrete:

1. AI labs' data teams, who want provenance and "first seen" dates to filter recycled and synthetic content out of training and retrieval data.
2. Large platforms' trust-and-safety teams under the EU Digital Services Act, which requires very large platforms to assess and reduce risks such as disinformation.
3. Newsrooms and fact-checkers, who already pay for verification tools.

The "PR firms pay to ask" leg will be small. Under D64 a firm pays, 90% goes to the general pool, and it gets nothing back except attention aimed at its chosen question. That is a paid agenda-setting channel, and the only people who want it are the ones it should worry about.

### 3.6 The budget is plausible, and that is not the problem

$0.7–3.7 million a year for the wedge is about the size of one mid-sized fact-checking organisation, so the order of magnitude is fine. But the cost model assumes compute is the scarce input. For recycled media, the scarce input is *an index of the web's images and video*. A few companies own that index (Google, Microsoft, Yandex, TinEye), plus the platforms themselves. Every "independent" agent will call the same few search APIs. That is exactly the correlation that D46 warns about, and it lives at the level of the index, not the model. The budget should include either licensing deals or the foundation's own crawl-and-stamp of high-traffic media.

### 3.7 The foundation is not as powerless as claimed

D60 says the foundation "has no power over later changes". But look at what it actually does in the design:

- It issues the anonymous tokens, which decides who counts as an independent requester.
- It holds and pays out the money.
- It ships the kernel software.
- It handles legal removals.
- It writes the first universal seven and the first 20-property vocabulary.
- It probably runs the planted-test set.

Each is real power. The vocabulary matters most: whatever can't be written in it is "matter of judgment" and never gets a verdict. **The vocabulary is the constitution.** And a change process weighted by track record will be run by whoever built track record first, usually the founders' circle: a gerontocracy (rule by the longest-standing) by design.

### 3.8 Complexity

I count over twenty mechanisms a version-1 reader must understand: seven questions, a typed language, readings, context requests, derivations, bridging, error clustering, planted tests, checkpoints, vesting, clawback, bonds, a subsidy formula, anonymous tokens, relays, filters, two maps and more. Each is defensible alone. Together they are not "a small kernel small enough to read". They are a mature institution designed before its first user, which is how the Semantic Web died (notes/09 already says so).

### 3.9 Smaller points

- **Witness originals "kept encrypted off-log"**: kept by whom? If by the foundation, it becomes a seizure target wherever it has a server. Better: the witness or a partner newsroom protected by source-protection law holds the original; the record holds a hash and a redacted copy.
- **The received-reading rule** borrows a regulator's standard ("net impression") for a private body. It is the most legally exposed rule in the concept, and deciding what an audience understood is itself a judgment.
- **The wedge may be shrinking.** AI-generated fakes have no older copy. As generated video gets cheaper, the notary's job flips toward stamping *authentic* captures early (with C2PA, the standard for signed capture metadata), so "signed capture, stamped at the scene" becomes the positive signal.
- **Human UI out of scope (D16)** is fine for design, not for strategy: public legitimacy will come from how humans meet the record.

## 4. Bootstrapping

### Critique of the wedge

"Free notary plus recycled media" is the right wedge, for the right reasons: mechanical ground truth, no politics, and evidence that already exists. Three weaknesses:

1. **A free notary nobody uses grows no history.** Third parties won't stamp at first. The foundation must crawl and stamp high-traffic public media itself from day one, and invite two or three independent stampers in other jurisdictions, so that the history really is independent.
2. **Tools already exist.** TinEye, Google Lens and the InVID-WeVerify browser plugin already do reverse search for fact-checkers. The added value has to be explicit. It is three things: a *dated, signed, reusable* answer with a derivation; machine-speed access for agents; and a shared memory so the same fake is never re-checked from zero.
3. **Recycled media's share is unverified** (D55 says so). Measure it in month one. The ClaimReview corpus contains hundreds of thousands of published fact-checks. Count how many were "miscaptioned", "out of context" or "old footage", by year. That number decides the wedge, and it is cheap to get.

### Months 0–6: the clock and one honest answer

- **Build:** a transparency log, using existing open-source CT or Sigstore-style log software, not a new one. OpenTimestamps anchoring to Bitcoin. A stamping API for exact hashes plus perceptual hashes. A crawler that stamps viral public media and links it to Wayback Machine captures. An "earliest known copy" lookup for still images, returning a short derivation (hash match → independently timestamped capture → date). It ships as one agent tool (an MCP server) and one plain API.
- **Cut:** bounties, the pool, the universal seven, the claim language, bridging, readings, aging rules, Privacy Pass. Grants only.
- **First users:** three to five fact-checking teams that already do reverse searches daily. They are the users *and* the source of labelled truth. Add two or three agent builders who want a provenance tool.
- **Milestones:** a back-test on 1,000 past recycled-media debunks. Measure the hit rate (does the tool find the older copy?) and the false-earlier rate (does it ever claim an earlier copy that is wrong?).
- **Kill or rethink if:** the hit rate is under 30%, or the false-earlier rate is over 1–2%, or the corpus shows recycled media under about 15% of debunked viral media and falling.

### Months 6–18: video, challenges, first non-grant money

- **Add:** video keyframes. Propose-and-challenge bounties of a fixed $20–100 for finding an earlier copy than the record's current answer, paid from grants with commit-then-reveal. At least three independent log mirrors or witnesses in at least two jurisdictions. One "provable later" domain with clean ground truth: scheduled official statistics (claim vs. release) or sensor-rich physical events (earthquake catalogues, satellite fire data), using only three of the seven questions (when, where, how many).
- **First money:** one or two paying customers for streams, service levels and signed receipts. Target AI data and retrieval teams and platform trust-and-safety teams.
- **Milestones:** 10,000+ stamps a day from at least three independent stampers. Bounty fraud rate under 5%. Median time to an earliest-copy answer under 10 minutes.
- **Kill or rethink if:** non-grant revenue is below 10% of the budget at month 18. Then stop the market ambitions. Run it as a public-interest archive and provenance service, funded the way the Internet Archive is. That is still a good outcome.

### Months 18–36: the first verdicts

- **Add:** the claim language v0, with fewer than 10 properties. Plural evaluators on one shared log (see change 1). The question map for physical events. The pool, with per-member caps. Publish calibration: on provable-later claims, did events the record called "80% likely" happen about 80% of the time? Measure this with the Brier score (the average squared gap between forecast and outcome).
- **Milestones:** pool revenue at 25% or more of the budget. At least three independent evaluators running. Measured calibration better than base rates.
- **Kill or rethink if:** evaluator numbers are no better calibrated than simple base rates (then publish evidence maps only, without a number), or one payer exceeds 40% of revenue, or one evaluator is used by more than 80% of lookups.

## 5. Balance

The system has several places where it must hold an equilibrium. For each: the loop, how it fails when it tips, and what keeps it steady.

**Speed vs. accuracy.** Agents act on the fast number, not the slow line, so errors spread at machine speed. *Tips to speed:* a wrong early number at peak attention (the "minute 8" problem in notes/03). *Tips to accuracy:* nothing arrives while the story is hot. *Stabilisers:* shrink early numbers toward the base rate until independent origins accumulate; always ship the number with its age and origin count; default to "not yet".

**Rush vs. cost.** More subsidy buys more duplicated effort, not more truth. *Tips:* rent dissipation, or nobody looks. *Stabiliser:* propose and challenge, with subsidies set from measured improvement per dollar.

**Openness vs. privacy and safety.** *Tips to openness:* a witness is identified and harmed, and legitimacy is lost overnight. *Tips to safety:* removals become a censorship channel. *Stabilisers:* the logged removals and tombstones already in the concept, plus the foundation never holding originals.

**Mechanism vs. human judgment.** "The mechanism decides, not committees" (D25) does not remove judgment. It moves judgment into the vocabulary, the evaluators' prompts, the planted-test set and the starting numbers, where it is harder to see. *Tips to mechanism:* an unaccountable black box that people call neutral. *Tips to judgment:* a committee that gets captured. *Stabilisers:* list every place a human choice is embedded. Give each a named owner, a version, and an expiry date. Keep "unresolved" as an honest outlet.

**Money vs. truth.** Money cannot move the number, but it aims attention, and attention is framing. Paying to ask about the casualty count, and never about the cause, is a frame. The question map shows this, but agents read cards, not maps. *Stabiliser:* put a mechanical "attention skew" field on the card itself (for example, "90% of paid asks on this event went to one question").

**Foundation power vs. decentralisation.** The loop is that success brings more money, which brings more staff, which brings more discretion. *Stabilisers:* the enumerated-powers list (change 6). Multiple log operators. A rule that the foundation runs no privileged evaluator. Standing that decays over time, so the change process cannot become a gerontocracy.

**The record's authority vs. becoming an oracle.** This is the most dangerous loop. More reliance means agents act on the number automatically. Then the number moves markets and votes, so manipulating it becomes worth millions. Meanwhile honest finders are paid $10–40. The money mechanism cannot secure a number worth more to attackers than the whole subsidy budget. *Stabilisers:* security must come from checkability, not from payouts. Every derivation must be re-checkable by anyone, with many independent watchers who have their own reasons to check, such as journalists and rivals. And there should be several competing evaluators, so there is no single number to capture.

## 6. The long view (10–30 years, if it succeeds)

**Journalism.** The record pays for search, the cheap part of verification, and refuses (for good reasons) to pay for primary evidence, the expensive part. If it succeeds, it captures value from reporting without paying for reporting, and newsrooms will see another platform taking their work. D37 is right not to pay individual witnesses. Pay *institutions* instead, for evidence bundles that hold up. The good outcome: a newsroom's evidence becomes a citable asset with a track record, and "show your evidence" becomes the norm.

**AI labs.** Labs are the best customers and the likeliest captors. The realistic capture is dependency, not takeover: most finders and evaluators run on two or three model families, and one lab's assistant becomes the main window onto the record. The concept's answer (history, neutrality, independence) is right but slow-acting, and it says itself that timing is the danger. That is the strongest argument for shipping the clock now and verdicts later.

**States.** Democracies will be tempted to *mandate* the record, for example as a disinformation-risk measure for large platforms. That solves funding and invites capture: with legal force, governments will want a say in the vocabulary and removals. Authoritarian states will fork it into national records with "trusted issuers", as they run national certificate authorities. Expect forks and make them visible: a reader should always see which log and which evaluator produced a number.

**Public culture.** The best outcome is the one section 11 hopes for: people and agents learn to ask "what kind of claim is this, and what would change my mind?". The worst outcome is a new priesthood. A small group fluent in the claim language and the derivation checker would decide what counts as provable, and everyone else would defer to the card. The concept has already named its play project after Hesse's Glass Bead Game. In that novel, Castalia is exactly this: a brilliant order that has stopped touching the world. Take the warning literally. The record stays a commons only if:

- the vocabulary is small and slow to change,
- several evaluators compete on one log,
- standing decays,
- "matter of judgment" is never treated as second-class,
- and the record presents itself as a memory of evidence, not a source of answers.

## 7. Top 7 recommended changes, ranked

1. **Separate the log from the judgment.** Keep one shared evidence log, with many named, competing evaluators that compute numbers from it, and a reference evaluator with no special status. *This removes the single oracle, most of the bridging machinery and the main priesthood risk, and it returns to the plural verdicts of the original thesis C.*
2. **Cut version 1 to the clock plus earliest-copy provenance.** That means the log, the stamps, an image lookup with a derivation, and one agent tool. Defer bounties, the seven questions and the claim language until month 18 or later. *Ship the part with mechanical ground truth and a compounding moat. Everything else is research until there are users.*
3. **Replace the open rush with propose-and-challenge.** One searcher posts an answer quickly, and bounties go only to verified improvements, with commit-then-reveal. *Stops rent dissipation and front-running, and cuts the budget several times over.*
4. **Pay for verified evidence facts, not for moving the number.** Reward checkable statements about an artifact's existence, origin and time, whichever way they point. *Fixes the herding and withholding incentives that appear once stakes are gone.*
5. **Write down the evaluator layer and the foundation's powers.** List every embedded human choice (vocabulary, tests, token issuance, money, removals, starting numbers), each with an owner, a version and an expiry date. Make standing decay. *Power you haven't listed is power you can't constrain.*
6. **Price spam and sybils honestly.** Use submission quotas tied to standing and to verified operators, slow vesting for new identities, and an evaluation budget per question. Plant tests drawn from real past claims so they cannot be told apart from live ones. *Evaluation cost, not forgery, is the practical attack.*
7. **Find the customer before the pool.** Pitch training-data provenance teams, platform trust-and-safety teams and fact-checkers on concrete services. Pay institutions (not people) for evidence bundles that hold up. Drop "pay to aim the rush" until there is a rush. *An open public good needs a payer with a specific pain, and journalism needs a reason to supply it.*

## 8. Five questions for the author

1. In version 1, what exactly turns a submitted piece of evidence into a change in the number? Is it a model, a person, a vote or a fixed rule? Who pays for that step, and who can replace it?
2. Name three organisations that would sign a contract in year one. For what service, at roughly what price, and what problem of theirs does it solve that TinEye plus an archive does not?
3. What share of the viral fakes debunked in the last three years was recycled media, and what share was newly generated? Which way is it trending? If the wedge is shrinking, what is the notary's job then?
4. Which powers does the foundation hold on day one, listed in full, and which of them expire on a date already written into its charter?
5. Suppose a large lab launches a closed "first seen" service next year with ten times your index and free access. What does your record still do that theirs cannot, and for whom specifically?


---

## Response (added by the brainstorm, 2026-12-20)

Grouped into three decisions: **A** design fixes, **B** launch strategy, **C** the rush.

**A. Accepted in full:** D65 (pay for verified evidence facts), D66 (plural evaluators on one log, median default), D67 (the foundation's powers in a charter with expiry clauses), D68 (standing decays), D69 (spam and identity limits), D70 (witness originals never held by the foundation), D71 (the shared search index counts as one origin).

**B. Paused (2026-12-20).** The author works alone and without funding, while the launch strategy above assumes a funded foundation. Next: a solo, unfunded path (see notes/12). The question of paying newsrooms is parked until there is money.
