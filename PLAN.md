# Plan: How to brainstorm "verified before consumed" news (newscash)

## Context
The author wants to start a project that lets humans and agents get a verdict on a news story *before* they consume it. Their example is Grok on X. There the verdict sits in the comments, so you must read the story and the answer to learn whether it is fake, and the "cost of consuming" has already been paid. Their intuition is a prefix-cache-like, P2P-style distributed store. Story identifiers are the key, and the value is a verdict (true / false / which aspects). They also want an incentive layer, for example compensating whoever sponsored a verification once others reuse it.

They asked for a plan for the brainstorm, not for the project. The workspace was empty, so nothing exists yet. Choices the author made:
- **End product:** a concept doc plus the key design forks, each decided or explicitly open. No build plan.
- **Working mode:** interactive, one thread at a time. Research agents are used only for the prior-art survey.

## Working hypothesis to test (my restatement)
> **Verify once, look up many.** Verification is an expensive *write*. The lookup is a cheap *read* that happens *before* the story is rendered, whether by a feed or extension for humans or by a tool call for agents. A cache miss means someone pays to compute the verdict, which is what Grok does today. But it is paid once by a sponsor, stored, and amortized over later readers, whose hits can pay a royalty back to the sponsor.

This ties the three parts of the idea (lookup, cache, incentive) into one claim, and the brainstorm's job is to see whether it survives.

## Tensions to put on the table in session 0
These are the places I expect the idea to be pushed hardest. Each is assigned to a thread below, so none gets dropped.
1. **Breaking news is the cache-miss case.** The harm is highest when no verdict exists yet, and a cache helps most on old stories. (T4)
2. **Exact-match prefix keys won't survive paraphrase, syndication or edits.** The key probably has to be claim-level or event-level and semantic. Closer analogies than LLM prefix caching are Google Safe Browsing's hash-prefix lookup (which also addresses privacy, since a lookup reveals reading habits), semantic caches and near-duplicate hashing. (T2)
3. **Who verifies the verifier?** The fork is one canonical truth versus pluralistic attestations, where the consumer chooses whom to trust, as with Bluesky labelers or Community Notes. This is the deepest design fork. (T5)
4. **Sponsor-pays has two failure modes.** Selection bias: who pays decides what gets verified. Royalty farming: sybil sponsors verify their own claims. (T6)
5. **"No verdict yet" is itself a signal.** Research on labels (the "implied truth effect" and the "continued influence effect") suggests unlabeled items may read as more true. I must verify this in the survey, not assert it. (T3)
6. **Verdicts are not binary.** They are claim-level and need a type of falsity (fabricated, misleading context, manipulated, satire, rage-bait framing), evidence, confidence, a verifier identity and an expiry. (T3)

## Method: six stages

| Stage | Goal | Techniques | Output |
|---|---|---|---|
| 0. Setup | Fix scope, vocabulary and criteria | Thesis-sentence drafting (3 candidates, user picks), glossary | `README.md`, `glossary.md`, evaluation criteria |
| 1. Frame | Know what the analogies buy and where they break | Analogy map: prefix cache, DHT/P2P, Safe Browsing, CDN, royalty systems. For each, say what transfers, what breaks, and what it suggests | `notes/00-analogies.md` |
| 2. Prior art | Don't reinvent. Learn why existing efforts haven't solved it | Parallel research agents (3 clusters, below) | `prior-art.md` matrix |
| 3. Threads T1–T6 | Diverge, then decide, one design question per session | Fixed thread template (below) | `notes/NN-*.md`, `decisions.md` |
| 4. Adversarial | Break it before it exists | Pre-mortem ("it's 2028, it failed / was weaponized, why?"), attacker × capability matrix, steelman the critic | `notes/07-threat-model.md` |
| 5. Converge | Turn it into a deliverable | Fork table, assumption map (importance × uncertainty), kill/pivot signals | `concept.md` |

## Where new ideas enter
Ideas are welcome at any time, with a fixed route so they neither derail the current thread nor get lost.

**Standing rule: capture now, triage at the next session start.** When an idea comes up, even mid-thread, say it in one sentence. I append it to `ideas.md` with the date and a one-line "what it would change", and we carry on. Nothing gets discussed at length until triage, unless it breaks the thread we're in.

**Triage (about 5 minutes at the start of every session).** Each pending idea gets exactly one label:
- **Route:** it belongs to an existing thread (T1–T6), so it is added to that thread's option list.
- **New thread:** it raises a question none of T1–T6 covers, so a thread is added to the order.
- **Thesis challenge:** it contradicts or replaces the working hypothesis. This triggers a short thesis-revision checkpoint before the next thread. We re-draft the thesis sentence and mark which earlier decisions it invalidates.
- **Park:** interesting but not now. It stays in `ideas.md` and is revisited at Stage 5.

**Scheduled windows where new ideas are the main event, not an interruption:**
- **S0 idea dump.** Before any structure, you empty your head: every idea, half-idea and worry you have, including ones you didn't mention in the first message. These seed `ideas.md`.
- **S1 wildcard.** After the prior-art matrix, the first reaction ("this exists, so why not X?") is where fresh ideas appear. We reserve time for it.
- **Option-generation step of every thread.** Each thread requires at least 4 options, including a deliberately weird one. This is the structured slot for new ideas, and yours count.
- **S8 adversarial pass.** Attacks often produce new mechanisms (a defense can become a feature). They go back through triage.
- **S9 convergence.** The parked ideas are reviewed one last time. Anything still alive either enters `concept.md` as a fork or is dropped on purpose.

Two guardrails:
- Ideas from you and from me are logged the same way. I flag which are mine, so the concept doesn't drift toward my suggestions by default.
- A decision in `decisions.md` can be reopened by a new idea only if the idea names what it changes about that decision. It is then logged as a revision, not silently overwritten.

### Stage 2: prior-art clusters (3 parallel research agents)
- **A. Fact-checking and labeling ecosystems.** Cover:
  - schema.org ClaimReview, IFCN, Google Fact Check Explorer, Snopes/Full Fact, NewsGuard, Ground News
  - X Community Notes and its bridging algorithm, Grok-on-X behavior, Bluesky labelers, C2PA provenance
  - Empirical research on warning labels and corrections
- **B. Keying and distributed lookup.** Cover:
  - IPFS/Kademlia DHT, Nostr, Safe Browsing hash-prefix lookup and private information retrieval
  - simhash/minhash/embedding near-duplicate detection, claim normalization and claim-matching research
  - Semantic-cache designs
- **C. Incentives and adjudication.** Cover:
  - UMA, Kleros, Augur and prediction markets
  - Retroactive public-goods funding (Optimism RetroPGF), quadratic funding, assurance and dominant-assurance contracts
  - Staking and slashing
  - Wikipedia and Hypothes.is/W3C Web Annotation, Content ID-style royalty models

Each agent returns, per item: what it solves, what it doesn't, why that wasn't enough, and what to steal. The agents need web search, so findings must be checked against current sources, not recalled from memory.

## Thread order (each depends on the earlier ones)
- **T0. What a verdict is and how long it holds** (added in S1, D2). Truth as a dated bet; claim types and how they age; expiry vs. a preserved reasoning trail.
- **T1. Users and journeys.** Human scroller, agent ingesting an article, journalist, sponsor, verifier, attacker. Storyboard the "story appears, verdict already attached" moment.
- **T2. The object and its key.** What is a "story": URL, text, claim, or event? Compare keying schemes (content hash, simhash, embedding, canonical claim, event ID, a hierarchy of these).
- **T3. The verdict.** (Human UI is out of scope, D16; T0 already settled much of this.) Schema, plus the pre-consumption presentation: a compact label or score for humans, a structured response for agents. Define what "unverified" looks like.
- **T4. Verifier supply and latency.** AI triage (cheap, instant, fallible) escalating to human or expert adjudication (slow, costly). Latency tiers for breaking news. Source and provenance signals when no claim-level verdict exists yet.
- **T5. Trust, storage and privacy.** Single truth versus plural attestations, central index versus federation versus DHT, and query privacy.
- **T6. Incentives.** Who pays, who earns, and when. Compare sponsor bounty plus royalty on hits, assurance contract, staking and slashing, quadratic or retroactive funding, and subscription. Attack each with the sybil and selection-bias cases.

- **T7. Narratives and curation** (added 2026-11-22 from #43, #44). Propaganda as a curation of true artifacts: how to judge selection, omission and framing above single claims.

Parked for Stage 5: bootstrap and go-to-market, and legal exposure (defamation, regulation of "truth labels").

### Fixed thread template (keeps sessions comparable)
1. State the question in one line.
2. List the constraints inherited from earlier decisions.
3. Generate at least 4 options, including one deliberately weird one (morphological box).
4. Score the options against the nine shared criteria in `README.md`: cost to consume, resistance to gaming, cold-start behavior, cost per verification, decentralization or capture risk, legal risk, coherence, no hoarding / yes to the rush, simple and self-running.
5. Steelman the strongest objection.
6. Record the outcome as **decide**, **park** or **open (with the evidence that would settle it)** in `decisions.md`.

## Workspace (created after approval, in the workspace)
`README.md` (thesis, status), `glossary.md`, `decisions.md`, `ideas.md` (inbox and triage labels), `questions.md` (open questions), `prior-art.md`, `notes/` (one file per stage or thread), and finally `concept.md`. I'm keeping it lean on purpose so the notes don't become the project.

## Cadence
- **S0:** workspace, **idea dump**, thesis sentence, criteria. Launch the prior-art agents.
- **S1:** read the prior-art matrix together, run the **wildcard** round, and revise the tensions list.
- **Every stage** ends with a short retro: what worked, and what to change in how we brainstorm (D3).
- **S2–S7:** one thread per session (T0–T6). Each starts with idea triage and ends with a log update and a 5-line recap.
- **S8:** adversarial pass, then triage of the ideas it produced.
- **S9:** final review of parked ideas, then converge into `concept.md`.

Optional mini-experiments, only if the author agrees:
- T2: cluster ~10 real stories and their paraphrases or syndicated copies under different keying schemes.
- T6: a paper or spreadsheet toy model of the royalty mechanism under sybil attack.

## Definition of done (`concept.md`)
- Thesis in one sentence.
- Users and the two key journeys (human, agent).
- The mechanism in one text diagram.
- A worked example of a verdict.
- An incentive sketch with its known failure modes.
- A fork table in which every fork is decided or explicitly open, with the evidence that would settle it.
- The top-5 risky assumptions.
- Kill and pivot signals.

## How we know the brainstorm is working
- After S0, the author has accepted a thesis sentence, and `ideas.md` holds the author's full idea dump.
- No idea in `ideas.md` stays without a triage label for more than one session.
- Every thread ends with a logged decide/park/open entry, and no "it depends" without a named dependency.
- All six tensions above have a position or a named owner thread by S9.
- The adversarial pass produces concrete failure modes, each with a mitigation or an explicit acceptance.
- The author can explain the project to a stranger in 60 seconds using `concept.md`.

## First actions after approval
1. Create the workspace files and draft 3 candidate thesis sentences plus the glossary, for the author to pick and edit.
2. Present the six tensions and the shared evaluation criteria for confirmation.
3. Launch the 3 prior-art research agents in parallel and schedule S1 to review their results.
