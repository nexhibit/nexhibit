# Nexhibit

*Called "newscash" until the name was chosen (D78). Its sister project for play is **Beadstreet** (D80).*

A concept for an open, tamper-evident record of what can be known about news claims, so that people and AI agents can check a story *before* they consume it, not in the replies afterwards.

**Start here:** [`concept.md`](concept.md), the current concept (draft 4). Everything else is the trail that led to it.

*By Andreas Goldstein, with Claude (an AI assistant) as a brainstorming partner. One person, spare time, no funding. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

## Status

- **Published:** this repository, and the concept as a page at <https://nexhibit.github.io/nexhibit/>.
- **Concept:** draft 4 (2026-12-21). All threads and stages are closed, except the open forks listed in `concept.md` §11.
- **The clock is running** at github.com/nexhibit/factcheck-clock (D73, D74, D85). It is a daily, Bitcoin-timestamped log of published fact-checks, with a fingerprint of each lead image. It started on 2026-12-20, and its first stamp is in Bitcoin blocks 980967–980972. On 2026-12-22 it held 278 fact-checks.
- **Wedge measurement** (D75, corrected in D86, `notes/12`). Among the media fact-checks of 12 fact-checkers, recycled media were about 75% in 2021 and about 64% in 2026, while AI-generated media went from about 1% to about 18%. The wedge holds, and is shrinking.

## Next

Published on 2026-12-21 (D84). Everything planned before that is done: the bootstrap plan (D73), the privacy and quality review (D76), the name (D78, D83), Beadstreet (D79, D80) and concept draft 4 (D81).

1. **Grants:** check the current calls, deadlines and eligibility of funders such as NLnet and the Prototype Fund, then draft one application.
2. **Allies:** three first messages went out on 2026-12-27 (`notes/12`, section 3). Wait for answers before writing to anyone else.
3. **Design:** the evidence language (O10). Four evidence types are set (D87); the first test on ten fresh cases failed; repaired (D88), they held narrowly in a second (`notes/14`, section 10). No step rests on trust any more (D89); 20 of 26 cases still reach their main finding that way (section 12). Next: have someone else apply the lists.
4. **Check the measurement:** an independent rater, and a panel that is less centred on Asia (D86).
5. **Play:** the first Beadstreet puzzle is built: [The arrest in Toronto](https://nexhibit.github.io/nexhibit/beadstreet/toronto-arrest.html). It doubles as a test of the evidence language by other people. Next: watch someone play it, then build more from the clock's data.

## How to read the trail

- **Decisions are provisional and dated.** A later decision overrides an earlier one, and the table keeps both, so `decisions.md` shows how the design changed: for example, bets became bounties and bonds (D64), and three verbs (D56) became four (D64). **The concept is the current state.**
- **Ideas are marked by source:** "author" for the author's ideas, "claude" for ideas derived by the AI assistant.
- **UNVERIFIED** marks a claim whose source could not be checked, often because a page was blocked to automated access. The concept's source list (§13) was checked in Stage 5. The raw research notes were not.
- **The independent review** (`notes/11`) was written by an AI reviewer asked to take the views of an economist and of a systems engineer. Its findings were accepted, paused or left open in `decisions.md` (D65–D71).

## Files

| File | What it is |
|---|---|
| `concept.md` | The concept: problem, thesis, roles, building blocks, principles, launch, failure modes, legal position, open forks, sources |
| `decisions.md` | Every decision (D0a–D91), with the reason, the alternatives and the evidence still needed |
| `ideas.md` | The idea inbox (#1–55) and how each idea was triaged |
| `questions.md` | Open and answered questions |
| `glossary.md` | Shared vocabulary |
| `PLAN.md` | How the brainstorm was set up: method, stages and threads |
| `prior-art.md`, `notes/prior-art-*.md` | The prior-art survey (Stage 2) |
| `notes/01`–`10` | Thread and stage notes, each with options, an outcome and a retro |
| `notes/04-evidence-research.md` | Report on the nature and variety of evidence |
| `notes/11-independent-review.md` | The AI-written independent review |
| `notes/12-bootstrap.md` | The solo bootstrap: the clock and the wedge measurement |
| `notes/13-beadstreet.md` | Beadstreet, the play project |
| `notes/14-evidence-language.md` | Evidence types and steps, tried on six fact-checks, then tested on ten fresh ones |
| `research_notes/` | Raw research notes behind `notes/04`: partly unverified, kept for the record |
| `research/wedge/` | Scripts and hand labels for the wedge measurement, reproducible from the public feed |
| `docs/index.html` | The concept as a web page, built by `tools/build_page.py` (`python tools/build_page.py <repo-url>`) and served by GitHub Pages |
| `LICENSE` | CC BY 4.0 |

The clock lives in its own repository: github.com/nexhibit/factcheck-clock.

## Evaluation criteria

These were used to score the options in every thread (D6; criterion 9 added in D26).

1. **Cost to consume.** Does the user or agent get the verdict without reading the story or a long explanation?
2. **Resistance to gaming.** Sybils, sponsor bias, collusion, poisoning the store.
3. **Cold-start behaviour.** What happens on a miss, on breaking news, and with few users?
4. **Cost per verification.** Money, time and expertise per claim.
5. **Decentralization and capture risk.** Who can switch it off, buy it, or bend it?
6. **Legal risk.** Defamation, regulation of "truth labels", liability of verifiers.
7. **Coherence.** Does the option reinforce the other parts of the design, or is it bolted on? (#6)
8. **No hoarding, yes to the rush.** Does it avoid anything people can hold until it is valuable and then sell, value disconnected from truth? Does it create an urge to find good evidence *fast* when a possibly relevant story appears? (#7, #23)
9. **Simple and self-running.** Can a participant take part with a one-sentence understanding, and does the platform decide by mechanism rather than by human committees? (D25)

## How the thesis evolved

- **Starting hypothesis** (`PLAN.md`): *verify once, look up many.* Verification is an expensive write; the lookup is a cheap read before the story is rendered.
- **Theses so far:**
  - D5: *Fund the check, sign the verdict, pay for what holds up.*
  - D30: *Find it first, prove it, get paid if it holds.*
  - D62: the current thesis, in `concept.md` §2, with its wording revised in D81.

## Session log

- **S0 (2026-10-22/23).** Workspace set up. 15 ideas logged: 7 from the author, 8 derived by Claude. Main themes: Bitcoin-style coherence without speculation, truth as a dated bet, and claims that age in different ways. The prior-art survey (3 notes plus a synthesis) challenged prefix-cache keying, P2P lookup, royalties on hits and the "before is better" assumption.
- **S1 (2026-10-23/25).** Provisional triage (D3) and thread T0 (D2). Five prior-art tensions (D4). Provisional thesis: sponsor funding, paying only for what holds up (D5). Eight criteria (D6, D7). New ideas: judging evidence and evidence chains (#20), the gold rush for evidence (#23). Retro: the author's by-the-way ideas improved the thesis most, so Claude logs fewer derived ideas.
- **T0 (2026-11-09).** A verdict is an evidence map plus a card plus "holds unless X" (D9). The card's line needs bridging agreement, otherwise it shows "Contested" (D10). Aging works through checkpoints with challenge rounds (D11, D12).
- **T1 (2026-11-09).** Agents first, humans right after (D13). Defences against dependence on AI labs (D14). Never hide information (D15). Human UI out of scope (D16).
- **Review (2026-11-11).** Six suggestions kept (#32–37): pay for information gain, checkable settling questions and the earliest-copy race, stories that ship with evidence, base rates on a miss, agents as scored suppliers, planted tests.
- **T4 (2026-11-22).** Agents are the engine of supply; humans supply primary evidence (D18). Defences for agent supply (D20). The rush opens by demand or by stake (D21). Fast numbers, slow lines (D22).
- **Evidence research (2026-11-22).** `notes/04`. Weigh evidence by what it would cost to fake and by who can check it without trust, not by prestige. The main threats are correlation and withdrawal, not forgery.
- **T6 (2026-11-22/23).** Pay for information gain that holds up (D23). Resolution by mechanism, otherwise unresolved and refunded (D24, D25). Simple and self-running (D26). Money mainly from a consumer pool (D27, D28). Evidence moves the number (D29). Thesis revised (D30).
- **T5 (2026-11-23/24).** A transparency log of fingerprints, not content (D31, D32). Local lookups, anonymous check requests (D33, D34). Eyewitnesses in, with protections (D35). Evidence weighed by forgery cost (D36). Revision: primary evidence from people is never paid, and no bounty may target a person (D37).
- **T7 (2026-11-24).** Claim kinds first: provable now, provable later, matter of judgment (D38, D39). The usage map answers curation (D40, D41). Counter-curation becomes an adjacent project for play (#50).
- **T2 (2026-11-24/29).** Artifacts are keyed by exact hash, claims by a structured fingerprint of the settling question (D42, D43). A motto candidate from Kierkegaard (#51).
- **Stage 4 (2026-11-29 to 12-05).** Pre-mortem and red team. Fixes: standard questions plus a question map (D44); nameless event anchors (D45); evidence, not agent agreement (D46); a formal skeleton in which an angle is a set of assumptions (D47); losses go to the pool and payouts are capped (D48); issuer-only records are treated as assumptions (D49); every challenge is staked (D50).
- **Concept additions (2026-12-05).** From the film *You Can See Everything* and "Who's on First?": ambiguous claims split into readings (D51); claims, not minds (D52); negotiated context (D53). Concept draft 1.
- **Stage 5 (2026-12-06 to 12-14).** Open protocol plus a foundation (D54). Wedge: free notary plus recycled media (D55). Four verbs and five roles (D56, D57). Subsidy (D58). The universal seven and a tiny claim language (D59–D61). Thesis (D62), and the Glasperlenspiel names the play project (D63). Sources checked and two numbers corrected. Legal: bounties and bonds, not bets (D64). Concept draft 2.
- **Independent review (2026-12-20).** Group A accepted (D65–D71): pay for evidence facts, plural evaluators, a charter of powers, decaying standing, spam limits, witness originals outside the foundation, index correlation. Group B (launch strategy) paused for a solo path. Concept draft 3. Publishing plan (D72).
- **Bootstrap (2026-12-20/21).** Order: clock, measurement, publish, then grants and allies (D73). The clock went public (D74). Wedge measurement (D75). Privacy and quality review of the trail.
- **Name, play project and cleanup (2026-12-21).** Asked what is new compared with earlier attempts: structured evidence is the hinge, and the evidence language is the main gap (D77). The record is named **Nexhibit**, from the author's portmanteau idea (D78). The play project: arrangements, provenance puzzles and unasked questions (D79), under the author's name **Beadstreet** (D80). Concept draft 4 (D81).
- **Correction and first contacts (2026-12-22 to 12-27).** The clock's sources were widened (D85). The wedge figures were corrected after the articles themselves were read (D86). First messages went to three possible allies.
- **Evidence language (2026-12-27).** Six real fact-checks written out by hand gave four evidence types and the rule "no file, no fact" (D87), plus a draft list of six steps. A test on ten randomly drawn cases, with rules published beforehand, failed: 5 of 10, or 7 read leniently, against a bar of 8. Repaired in D88; a second test on ten more cases held narrowly, 9 of 10. At the author's objection, *trust* was removed as a step (D89): 20 of 26 cases still reach their main finding, 4 end at "only X says so" (`notes/14`).
