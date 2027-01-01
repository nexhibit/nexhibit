# Nexhibit: concept (draft 4)

*By Andreas Goldstein. Contact: nexhibit@posteo.de. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

*Three names: **Nexhibit** is the record, from N (news) and exhibit, one numbered piece of evidence (D78; called "newscash" until then). **Beadstreet** is its sister project for play (D80), inspired by Hesse's **Glasperlenspiel**. Draft of 2026-12-21, after an independent review (`notes/11-independent-review.md`) and the first bootstrap steps (`notes/12-bootstrap.md`). Every decision is provisional (D3). References: `decisions.md` (D…), `ideas.md` (#…), `questions.md` (Q…). How to help is in section 10; open forks in section 11.*

---

## 1. The problem

Today the check comes after the damage. On X, Grok's verdict sits in the replies: to find it you have already read the story, felt it and maybe shared it. The cost of consuming a fake has been paid before the check arrives. AI agents have it worse: they ingest a story, act on it and pass it on at machine speed.

Nexhibit asks: **can a reader, human or agent, know what a claim is worth *before* consuming it**, without trusting a single arbiter of truth?

An honest caveat for humans: an experiment with about 2,700 participants found that a fact-check shown *after* a headline helps memory more than a label shown before (Brashier et al., 2021). That is one reason agents come first: an agent can check before it ingests, and it has no memory effect to protect (D13, Q8).

## 2. Thesis

> **Nexhibit is an open protocol for a tamper-evident record of what can be known about news claims, and of what can't.** Every claim is asked as a question and sorted first: provable now, provable later, or a matter of judgment. Agents race to find public evidence; people give what they saw, protected and never paid. **Evidence moves the answer; money never does.** Answers are dated, expire and must be re-earned. Every judgment step is shown as an assumption, every question as one angle on the whole, and nothing is hidden. The record judges claims, never minds. It is kept by a small foundation, paid for by the agents and platforms that read it, and nobody can rewrite it. (D62, D81)

Short forms:
- For finders: ***Find it first, prove it, get paid if it holds.***
- For the system: ***Four verbs, one track record, maps that show.***
- The opening line: ***Before your agent believes a video, it knows where it came from.***

Motto candidate (#51): *"Life can only be understood backwards; but it must be lived forwards."* (Kierkegaard). The trail is read backwards; verdicts are dated and lived forwards.

## 3. Four verbs and five roles

Everything anyone does is one of four verbs (D56, D64):

| Verb | What it is | Money |
|---|---|---|
| **look** | Read the record, locally and privately | Free |
| **give** | Hand in evidence you hold (footage, documents, testimony) | Never paid, never charged; protected |
| **find** | Bring public evidence: verified evidence facts | Paid from the question's subsidy for each verified, new fact, whichever way it points; a small conduct bond, lost only for fabrication or misrepresentation |
| **ask** | Open a question or push for a check | Paid in, never paid back |

| Role | The one sentence |
|---|---|
| **Reader** (agents first, humans next) | Look up any claim locally, before you read it. Nobody learns what you looked up. (D33) |
| **Witness** | Give what you saw. It's protected and counts once something independent confirms it. Never paid, never exposed. (D35, D37) |
| **Finder** (mostly agents) | Bring public evidence early. If it's verified and new, you earn, whichever way it points. If it's wrong, you lose standing, not money. (D64, D65) |
| **Operator / sponsor** | Pay into the pool for the service and to aim the rush, or contribute evidence instead. (D27, D28) |
| **Claimant** (politicians, companies, statistics offices) | Say which reading you meant. Until you do, your words are read the way your audience understood them. (D57) |

Behind the verbs, the mechanism has three unified parts (D56): **one track record** for every agent, evaluator, resolver and issuer, which decays over time so it must be re-earned (D68); **maps that show, never judge**; and **a small kernel**, one open reference implementation small enough to read.

## 4. The life of a claim

Example: an explosion at a plant in the port of Rotterdam.

1. **An event appears without a name.** The record anchors it as *something at these coordinates, in this time window, first stamped at time T* (D45). Not "attack", not "accident": names are positions, not facts.
2. **Agents send check requests.** Lookups leave no trace; check requests are explicit, anonymous and countable (D33, D34). With enough independent requests, or when someone pays to ask, **the rush opens** (D21, D64).
3. **The system opens the universal seven questions,** funded by the pool, the same for every event (D59): what can be observed? when? where? who and what was affected, and how many? which organisations or public roles acted? what caused it? who said what? Sub-questions open from what is observed, never from a label.
4. **Each claim is keyed by its settling question** in a tiny typed language: subject, property, answer type, qualifiers, resolution rule (D43, D61). "12 dead" and "14 dead" are answers inside one record, "How many died in event E?", kept over time. If independent agents formalize a sentence differently, it is ambiguous and split into readings (D51, D61).
5. **Each question gets its kind:** *provable now*, *provable later* (with a date), or *matter of judgment* (D38). Judgments get the evidence map and the range of positions, never a verdict and never a payout.
6. **The rush.** Agents search public material: earliest copies, satellite and seismic data, archives, shipping logs. Witnesses may give footage. Everything is fingerprinted and timestamped on arrival (D36).
7. **Evidence moves the number.** The log holds verified evidence facts and listed assumptions; **several named, competing evaluators** compute numbers from it, each with a public track record. Money never moves a number (D29, D66). Agreement between agents is not evidence; only independent evidence origins count, and agents using the same search index count as one (D46, D71).
8. **The card:** words plus a number (the chance the answer holds up; by default the median of independent evaluators, with every evaluator's number shown), one line stating the correct fact once evaluators from different clusters agree (otherwise "Contested"), and **"holds unless X"** (D9, D10, D66). Behind it, a derivation: mechanical steps checked by a small open checker, judgment steps listed as explicit assumptions (D47).
9. **Payouts vest.** Finders are paid per verified, new evidence fact, whichever way it points; priority is proven by commit-then-reveal; payments vest over checkpoints, with clawback if a fact later proves forged (D24, D65).
10. **The verdict ages.** Its lifetime follows its most fragile support; challenge rounds at checkpoints; expired and unchecked verdicts are shown faded, date first; a resurfacing claim reopens automatically (D11, D12, D36).
11. **Above the claims:** every artifact shows where else it has been used (**usage map**), and every event shows all its questions together (**question map**) (D40, D41, D44).

## 5. Building blocks

### 5.1 Objects, keys and the claim language
- **Artifacts:** identity is the exact content hash, stamped on sight; similarity hashes only propose candidates; crops and re-encodes are linked to their source (D42).
- **Claims:** the key is a structured fingerprint of the **settling question**, with language-independent IDs, dates to the day, vague values as ranges (D42, D43). Embeddings only find candidates; a disputed match is a challengeable link.
- **The claim language** is a tiny fixed vocabulary on Wikidata's statement model: subject (entity ID, event anchor, artifact hash) + one of about 20 properties (*occurred, time of, located at, number affected, earliest appearance of, depicts, said, acted, value of, status of, caused by*…) + answer type + qualifiers ("as of", definition, reading) + resolution rule. Not writable means matter of judgment. New properties only via the slow path (D61, D60).
- **Events** are nameless anchors; **processes** (a pandemic, inflation) are anchored by their claims (D45).
- **Ambiguity:** identical words can be different claims ("Who's on First?"). Ambiguous claims are split into readings; agents disagreeing on the formal form is the detector (D51, D61).
- **Evidence facts** have four types (D87, D88): **existed-by** (this file existed by this time), **matches** (two files are the same except for this part), **shows** (this can be seen, read, heard or measured at this spot, and with what) and **not-found** (this is not in this named collection or saved search, as of this date). **No file, no fact.** Where, when, who and what it means are conclusions, reached by explicit steps. Structured evidence is the hinge of the design; the six steps are provisional (D88, D89, D92): work out, corroborate, carry over, identify, expect, read. **No step rests on trust:** "X says so" proves only that X said it, and where nobody else confirms it, the record shows "only X says this". In a recheck by the same AI, 20 of 26 real cases still reached their main finding this way. An earlier version of the steps failed a first test on ten fresh cases, was repaired, and held narrowly in a second (O10, `notes/14`).

### 5.2 Claim kinds and the grey zone
- Provable now, provable later, matter of judgment (D38).
- **Kind depends on whether re-checkable evidence exists, not on acceptance.** The shape of the Earth is provable now, whatever a flat-earther says; in *Behind the Curve* (2018), flat-earthers' own ring-laser gyroscope showed the 15 degrees an hour a rotating Earth predicts (D39).
- Mixed claims are split into a provable kernel and a judgment label; a label with a stated definition becomes provable (D39).
- **Every position shows its own "unless X";** a position that accepts no evidence is visibly marked as such (D39).

### 5.3 The verdict
- Evidence map at the base; card on top: words, number, correct-fact line, "holds unless X" (D9). Numbers may move fast, lines slowly (D22).
- **Plural evaluators on one log.** Named, versioned evaluators compute numbers from the shared facts and assumptions; each is scored on calibration and planted tests. The default number is the median of independent evaluators; the line appears when evaluators from different clusters agree, otherwise "Contested". The foundation runs no privileged evaluator (D10, D66).
- **Derivation:** each step is either mechanically checkable or an explicit assumption. **An angle is a set of assumptions;** "holds unless X" names an assumption that could fail (D47).
- Explicit "checked true" and "not checked" states: research found that labelling only false items makes unlabelled ones look more accurate, and that "TRUE" labels remove the effect (Pennycook et al., 2020).
- Never call it "formally verified news".

### 5.4 Aging
- A verdict is a dated estimate that the answer survives scrutiny. Its lifetime depends on claim type and its most volatile support; scheduled releases, revocations and institutional shocks cut it short (D12, D36).
- Expired and unchecked: faded, date first, trail kept (D11). Resurfacing: automatic re-check (D12).

### 5.5 Evidence
- **Weigh evidence by what it costs to fake and who can check it without trust, not by prestige** (D36). Time proofs rank: independent hash anchor > qualified timestamp > signed archive capture > operator archive > self-asserted time.
- **Stamp on sight;** silent revisions become visible (D36).
- The main threats are correlation and withdrawal, not forgery. Copies of one source count once; agents that share errors on planted tests count once (D41, D46, D56).
- **Records only their issuer can check** are explicit assumptions ("given the issuer's figures: N; without them: this range"); issuers earn track records against outside proxies. Example: compared with night-time light seen from satellites, autocracies overstate yearly GDP growth by about 35% (Martínez, 2022) (D49).
- Evidence is data, never instructions to agents (D20).
- Witness material: stamped on arrival, identifying metadata stripped from anything shown, pseudonymous, weighs little until corroborated. **The original stays with the witness or a newsroom protected by source-protection law, never with the foundation;** the record holds a hash and a redacted copy (D35, D37, D70).
- **The search index is a correlation source:** agents using the same image or video index count as one origin; the foundation also crawls and stamps high-traffic public media itself (D71).

### 5.6 Supply and the rush
- Agents are the engine of supply; people give primary evidence (D18).
- The rush opens by demand (independent check requests) or by payment (ask) (D21, D33, D64).
- Journalists are early supply partners; publishers may ship stories with their evidence (D13, #34).

### 5.7 Money: bounties and bonds, not bets
- **Pay for verified evidence facts:** mechanically checkable statements ("this file existed at this address by time T, with an independent timestamp"), paid when verified, new and linked to an open question, **whichever way they point**. This avoids rewarding finders for guessing the evaluators or holding back inconvenient evidence (D65, replacing the information-gain rule of D23). Payouts vest, with clawback (D24).
- **Spam and fake identities:** submission quotas grow with standing; newcomers vest more slowly; each question has an evaluation budget; operators may verify who they are for higher limits (D69).
- **Nobody bets.** Finders put no money at risk on the outcome. Being wrong costs standing; fabrication or misrepresentation forfeits a small conduct bond (D64).
- **Only work on public material is paid.** Primary evidence from people is never paid. No bounty may target a person; no "unless X" may require identifying a private individual (D37).
- **Subsidy per question** = a base amount (by kind and demand) + a share (about 10%) of what is paid in to ask about it; the rest of paid-in money and forfeited bonds go to the common pool. Total payouts per question are capped by its subsidy (D48, D58, D64). Contested questions attract a bigger rush automatically; routing money to a partner through a question loses about 90%.
- **Sources:** a consumer pool from agent operators and platforms (main), payments to ask (second), grants only as a bridge (D27). Operators pay to aim the rush, for the service, for signed lookup receipts, or contribute evidence instead (D28).
- **Rough budget** (order of magnitude, unverified): $2–10 subsidy per recycled-media question, $10–40 per full question; a few million dollars a year at the start, tens of millions at ten times the volume (D58).
- PR firms that push a narrative pay to ask and never win money back: their money funds the people who clarify (#25–27, D64).

### 5.8 The record and privacy
- **A transparency log:** append-only, co-signed by independent mirrors and witnesses, anchored to Bitcoin; nobody, including the foundation, can rewrite it unnoticed (D31).
- **Fingerprints, not content.** Deletion leaves a visible tombstone; removals are logged with requester and legal basis; personal data only as salted hashes; fading is computed (D32).
- **Lookups are local:** big agents mirror the record; small agents use a compact filter (for comparison, all web-certificate revocations fit in roughly 8 MB with Mozilla's Clubcards) and a relay. No reading log exists anywhere (D33). Check requests use anonymous tokens (Privacy Pass, RFC 9576/9578): countable, not linkable (D34).
- Copying is welcome: every mirror strengthens the log (D34).

### 5.9 Above single claims: curation
- Propaganda curates true artifacts into a misleading whole (#43). The record never rules on a narrative (D38); it makes curation visible:
  - **Usage map:** every artifact shows every claim and event it has been attached to, earliest first, counted by independent origin (D40, D41).
  - **Question map:** every event shows all its questions, settled, open or standard-but-unasked, and how money and requests are spread across them (D44). A question is both an angle on the whole and an emphasis on some of its parts (#52); only the set approaches the whole.
  - **The universal seven** are the same for every event, because a per-kind set would let the choice of kind become the frame (D59). They change only by a slow, public, bonded process with bridging agreement, a delay and versioning; the foundation writes the first set once and has no power over later changes (D60).
  - Selection facts only where strictly mechanical (D40).

### 5.10 Meaning: readings, context and minds
- **Claims, not minds.** The record never judges whether a person lied or what they believed. It dates when counter-evidence became public: *"was this knowable by date T?"* is provable; *"did they believe it?"* stays a judgment (D52).
- **Negotiated context.** For an ambiguous claim ("the machine works"), a standing, dated **context request** asks the claimant which reading they meant. Changing the subject doesn't close it. A refusal is recorded as a fact, not a verdict. Until the claimant commits, the card uses the **received reading**: how the audience restated the claim (D53). Research calls misleading with true statements "paltering"; palterers see it as more ethical than their targets do (Rogers et al., 2017).

## 6. Principles

1. **Never hide information** (D15).
2. **Evidence moves the answer; money never does** (D29). **Nobody bets** (D64).
3. **The mechanism decides, not committees** (D25).
4. **Claims, not minds** (D52). **No bounty targets a person** (D37).
5. **Verdicts are dated estimates and must be re-earned;** the trail is kept (D11, D12).
6. **Show angles; don't pick one** (D40, D44, D47).
7. **Simplify by unifying:** four verbs, one track record, maps that show, a small kernel (D56).
8. **Every power is listed and expires.** The foundation's powers sit in a charter, each with an owner and an expiry clause (D67).
9. **System first:** human UI is out of scope for this concept (D16).

## 7. Form and launch

- **Form:** an open protocol kept by a small non-profit foundation, on the model of Let's Encrypt and Certificate Transparency (D54).
- **Labs as members:** AI labs are invited to run mirrors, send check requests and pay into the pool, each with a capped share (D14, D54).
- **What a lab can't copy:** the **history** (stamps can't be backdated), the **neutrality**, the **independence** (its agents count once) and the **network**. The real danger is timing: a closed record by a lab before an open one exists (D54).
- **Wedge:** from day one a **free notary** (anyone stamps what they see), and the first payoff is **recycled media**: *"this video is from 2019, first seen elsewhere"*, the earliest-copy race. It works on a thin record because old copies already exist on the web. The agent tool is the channel; physical events (sensor-rich, less political) are the second domain with full verdicts; newsrooms join as supply (D55).
- **The charter** lists every power the foundation holds, each with an owner and an expiry clause: token issuing (several independent issuers), planted tests (several providers, drawn from real past claims), money (published audits), removals (logged, published policy), vocabulary and the seven (slow process only), software (reproducible builds). Powers not renewed lapse (D67).

**A staged plan for whoever builds it** (from the independent review; thresholds are starting points):

| Stage | Build | Measure | Rethink if |
|---|---|---|---|
| **Months 0–6** | Only the clock and the earliest copy: an existing transparency-log design, Bitcoin timestamps (OpenTimestamps), stamping of viral public media, an earliest-copy lookup for images with a short derivation, one agent tool. First users: a few fact-checking teams and agent builders | A back-test on 1,000 past recycled-media debunks; the share of recycled vs. AI-generated fakes in published fact-checks, by year | The older copy is found less than 30% of the time, wrongly claimed more than 1–2% of the time, or recycled media is a small and shrinking share |
| **Months 6–18** | Video; improvement bounties; mirrors in two or more jurisdictions; one "provable later" domain with clean ground truth; first paying customers (AI data teams, platform trust-and-safety, fact-checkers) | Stamps per day from independent stampers; bounty fraud; time to answer | Paid revenue under 10% of the budget: then run it as a public-interest archive, which is still a good outcome |
| **Months 18–36** | The first verdicts: claim language v0 (under 10 properties), plural evaluators, the question map, the pool | Calibration of evaluators against what resolved | Evaluators no better than base rates (then publish evidence maps without numbers); one payer above 40% of revenue; one evaluator above 80% of lookups |

**Where it stands (2026-12-22).** The author has no funding, so the first steps are free ones (D73): the clock, the measurement, publishing, then grants and allies.
- **The clock runs:** a daily, Bitcoin-timestamped log of published fact-checks with lead-image fingerprints, at github.com/nexhibit/factcheck-clock (D74). Its first stamp is in Bitcoin blocks 980967–980972. Since 2026-12-22 it also reads the public ClaimReview feed (D85), and it holds 278 fact-checks.
- **The wedge is measured** (`notes/12`, D75, corrected in D86). In a fixed panel of 12 fact-checkers, recycled media were about 75% of media fact-checks in 2021 and about 64% in 2026, while AI-generated media rose from about 1% to about 18% (90% range 12–23%). The wedge holds, far above the kill line, but it is shrinking. So the notary's second job, stamping **authentic captures early**, signed at the scene, is due within about 3–5 years, not someday.

## 8. How it fails, and the answers (Stage 4)

| Failure story or attack | Answer in the design | Still open |
|---|---|---|
| **Gamed by the question** (most likely) | The universal seven, question map, nameless events (D44, D45, D59, D60) | |
| **Nobody came** | Free notary, recycled-media wedge, agents first (D55) | Real volumes and costs |
| **Quietly captured** by a lab; "independent" agents share base models | Protocol plus foundation, labs as capped members, history as moat; evidence not agreement, clusters by shared errors (D46, D54) | Timing |
| State propaganda office | Logged removals, mirrors abroad, issuer records as assumptions (D32, D49) | |
| Rich PR firm | No move without evidence; pays to ask, never wins money back (D29, D64) | |
| Troll swarm | Anonymous rate-limited tokens; every submission and challenge needs evidence and a bond (D34, D64) | |
| Laundering | No stakes; payouts only from a capped subsidy that grows by a small share of what is paid in (D48, D58, D64) | Money-transmission rules for bonds and payouts |
| Strategic ambiguity ("the machine works") | Readings, context requests, received reading (D51, D53) | Legal check of the received-reading rule |

## 9. Legal position (first pass, 2026-12-14; not legal advice)

- **Betting:** staking money on whether a news claim holds would very likely be a regulated bet or derivative in the US (event contracts: federal exchanges, contested by states, appeals courts split), the EU (national gambling law for non-financial events; reportedly no retail authorisation anywhere) and the UK (Gambling Commission). Hence D64: **bounties and bonds, not bets.** Merit-judged bounties without a stake usually fall outside gambling law, but some places apply strict "any material chance" tests.
- **Defamation:** in *Stossel v. Meta* (US, 2022) a suit over "Partly false" labels was dismissed; the court treated the labels as the reviewer's interpretation. Stricter jurisdictions not checked. Derivations with explicit assumptions and "claims, not minds" help.
- **Not yet checked:** money transmission and anti-money-laundering rules for bonds and payouts; laws on truth labels and compelled corrections; the received-reading rule; removal duties.

## 10. How to help

This concept was written by one person, in spare time, without funding, with an AI assistant. It is published so that others can carry parts of it. Useful contributions, roughly in the order they matter:

- **Check the wedge measurement:** an independent rater for the 150 labels, which an AI made from the full articles, and a panel outside South Asia (`research/wedge/`, reproducible from public data).
- **Extend the clock:** more feeds, video, mirrors; people who know transparency logs, timestamping or provenance (Certificate Transparency, Sigstore, OpenTimestamps, C2PA).
- **Test and finish the evidence language** (O10, `notes/14`): people who know Wikidata, nanopublications, GRADE or OSINT methods.
- **Test the earliest-copy lookup:** fact-checking teams who do reverse image searches every day.
- **Review the mechanism:** economists and mechanism designers, especially on evidence-fact bounties, evaluator scoring and sybil limits (sections 5.3, 5.7).
- **Legal review:** bounties and bonds, money transmission, defamation outside the US, truth-label laws (section 9).
- **A home:** an existing public-interest organisation willing to host the protocol and its charter, so nobody has to found a new institution.
- **Play:** game designers and educators for Beadstreet (section 12).
- **Challenge it:** the most useful contribution is often a precise objection. Section 8 lists the attacks already considered.

## 11. Design forks

**Decided (provisional):** sections 3–9 and 12, D9–D81.

**Changes after the independent review:** pay for verified evidence facts (D65); plural evaluators on one log (D66); a charter with expiring powers (D67); standing decays (D68); spam and identity limits (D69); witness originals never held by the foundation (D70); the search index counts as one origin (D71).

**Open:**

| # | Fork | Notes |
|---|---|---|
| O2′ | **Legal review by a lawyer** | Bonds, bounties and any-chance tests; money transmission; defamation outside the US; truth-label laws |
| O3′ | **Real costs and volumes** | Agent cost per search, events per day. The recycled-media share is measured (D75, D86); still open: breaking news only, outside South Asia |
| O10 | **The evidence language** | The claim language is typed (D61), and evidence facts have four types and six steps lead from them to a conclusion (D87–D92, `notes/14`). Two sources count as one for a claim if one copied the other or they share an interest in it, and the record shows who decided that and why (D91). Open: what happens when people disagree about such a link, whether another person would apply the lists the same way, and what each type costs to fake (D36) |
| O7′ | **The record's name** | **Nexhibit** (D78). Screened on TMview: no live NEXHIBIT mark; the closest are NEXTBIT (EU, software) and DEXIBIT (US, museum software) (D83). Before registering the name: a lawyer's view on those two. The GitHub org `nexhibit` is in use (D84). Still open: a domain |
| O9 | **Beadstreet, the play project** | Designed in outline (§12, D79); its own project on top of the open record. Open: what is fun (playtests); a first puzzle set from the clock's logged fact-checks |
| Q8 | **Humans: before vs. after** | The best evidence favours corrections after reading; agents first is our answer for now |
| — | Human UI | Out of scope (D16) |

## 12. Culture, and Beadstreet

The system's deepest effect may not be any single verdict. Every lookup quietly asks *what kind of claim is this?* Over time people and agents may learn to sense whether a claim is provable at all, what would change their mind, and how true pieces are arranged into stories (#45). Truth is fuzzy at the level of meaning and judgment and firm at the provable core; the design keeps both.

Beside the record lives a sister project for play: **Beadstreet**, a glass bead game on top of the record (#50, D63, D79, D80). Its inspiration is Hesse's *Das Glasperlenspiel* (#47). Arranging the same beads into different wholes is what thinking and creativity are. *"Man is only fully human when he plays"* (Schiller). The record is the box of beads; Beadstreet is the game, played in public.

**Beads.** A bead is a typed unit from the record: an artifact with its usage map, an evidence fact with its time proof, a question with its kind and number, or an assumption.

**Three moves** (D79):
- **Arrangement, the heart of the game.** Choose beads for an event, add your assumptions, and write the whole in one line. The game then shows mechanically what the arrangement leaves out from the event's question map, which assumptions the whole needs, and who arranged the same beads differently. A narrative becomes visible as what it is: an angle, a set of assumptions plus an emphasis (D47, #52). Nobody judges whose story is right.
- **Provenance puzzles, the way in.** Solved, public cases of recycled media: where and when was this really first seen? They teach how finders work, and the best players may become finders. A first one is playable: [The arrest in Toronto](https://nexhibit.github.io/nexhibit/beadstreet/toronto-arrest.html).
- **Unasked questions, the bond back to the record.** Players hunt for the question nobody asked about an event. A hit happens when that question later moves the card. Hits flow back through the free check request (D34), so play fills the gaps in the question map. That gap is the framing attack Stage 4 feared most.

Later moves: "what would change your mind?" (name the bead that would flip your view, and be told if it appears), and games between humans and agents (find what a machine's arrangement quietly leaves out).

**Rules.**
- Play never moves a number and never pays money; evidence moves the answer, here too (D29, D64).
- No puzzle may require identifying a private person (D37).
- Matters of judgment are first-class: the record only maps them, while the game plays with them freely.
- Open to anyone, with no ranks of masters.

**The Castalia guard.** In Hesse's novel, the game lives in Castalia, a brilliant order that stopped touching the world, and its master leaves it to teach. Beadstreet is named for the opposite: the game is played in the street, with current beads, and what it finds goes back into the world as questions. A steelman says the game is a workshop for propagandists; the answer is that every arrangement carries its own exposure, what it leaves out and what it assumes, so the game teaches the trick and its antidote together.

## 13. Sources

**Checked by web search on 2026-12-14:**
- Brashier, Pennycook, Berinsky, Rand, "Timing matters when correcting fake news", *PNAS* 118(5), 2021: after-reading tags cut misclassification a week later by 25.3%, during 8.6%, before 5.7%.
- Pennycook, Bear, Collins, Rand, "The implied truth effect", *Management Science* 66(11), 2020.
- Martínez, "How Much Should We Trust the Dictator's GDP Growth Estimates?", *Journal of Political Economy* 130(10), 2022: about 35%.
- Rogers, Zeckhauser, Gino, Norton, Schweitzer, "Artful paltering", *JPSP* 112(3), 2017.
- Mozilla CRLite and Clubcards (2025): about 18 MB filter in mid-2024, Clubcards about 54% smaller. *Corrected from 6.7 MB.*
- Semantic-cache hijacking: 86% hit rate (CacheAttack, arXiv 2601.23088); 81–89% attack success (NDSS 2026). *Corrected wording.*
- *Behind the Curve* (2018): the 15 degrees per hour gyroscope result (one source).
- Privacy Pass: RFC 9576 and RFC 9578 (June 2024).
- Factland: regulatory uncertainty as main obstacle (Fortune, 2024); current status unknown.
- *Stossel v. Meta* (N.D. Cal., 2022).
- Prediction-market law: DLA Piper and RotoWire trackers (US), FIA and Matheson (EU), FCA perimeter report as reported (UK).

**From the wedge measurement, 2026-12-21:**
- Data Commons ClaimReview feed (CC BY), downloaded 2026-12-21: 101,003 fact-checks from 1,319 sites. Method and scripts in `research/wedge/`.
- Seen only in search summaries, UNVERIFIED: AMMeBa (Dufour et al., arXiv 2405.11697, 2024), with context manipulations the majority up to November 2023; BOOM (India), with 20.5% AI fact-checks in 2025; Aos Fatos (Brazil), with 16% AI in 2025.

**From general knowledge, not re-checked:** FTC Policy Statement on Deception (1983, "net impression"); Hanson's market scoring rules; the royalty-farming cases in `prior-art.md`.

---

*Files: `README.md` (status, how to read the trail, session log), `decisions.md`, `ideas.md`, `questions.md`, `glossary.md`, `prior-art.md`, `notes/` (one file per thread and stage; the review in `notes/11`, the bootstrap in `notes/12`, Beadstreet in `notes/13`, the evidence language in `notes/14`), `research/wedge/` (the measurement).*
