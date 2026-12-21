# Prior art C: incentives and adjudication

Survey date: 2026-10-23. Method: web search only. Page fetches were blocked by the sandbox network policy ("Approval required"), so every fact below comes from search-result summaries, not from reading the primary page. UNVERIFIED means one secondary source, conflicting sources, or not found. INFERENCE means my reasoning, not a sourced claim.

## Summary table

| Item | Status (Oct 2026) | One-line lesson |
|---|---|---|
| UMA optimistic oracle (Polymarket) | Live, busy, fix paused | Cheap when unchallenged; token vote on contested facts is captured |
| Kleros | Alive, tiny (~$7.5M token cap) | Good backstop, not a throughput path |
| Augur / Reality.eth | Augur deliberate test fork Apr 2026; Reality.eth UNVERIFIED | The last-resort fork costs months |
| Chainlink-style oracles | Live for prices only | No ground-truth feed for news |
| Prediction markets | Booming, litigated | Markets consume verdicts; they do not produce them |
| Optimism Retro Funding | Live in 2025; 2026 UNVERIFIED | Retro payment works until it is lobbied or metric-gamed |
| Gitcoin / QF | Reduced; Passport spun out | Per-head payouts attract sybils |
| Assurance/dominant assurance, crowdfunded news | Mostly dead for news | Pledges encode the sponsor's choice, i.e. selection bias |
| Staking, slashing, peer prediction | Mostly theory | Slashing needs an adjudicator; peer prediction has bad equilibria |
| Community Notes | Live on X, Meta, TikTok | Legitimate, free, but >90% of notes never shown |
| Content ID, collecting societies | Live, vetted-club model | Reuse royalties work only with vetted claimants |
| Micropayments (BAT, Coil, Flattr, Blendle) | Mostly shut | Human per-item payment fails |
| AI-era pay-per-use (Wikimedia, Cloudflare, RSL, x402) | Early, small | Machine payers and bulk licences are the live version |
| Crowd verification (Wikipedia, Cofacts, annotation) | Live, unpaid | Cofacts is the closest working "verify once, look up many" |
| Professional fact-checking | Shrinking | One-platform funding collapsed |
| Token-incentivized news networks | All dead or unknown | Token plus news did not find users |

## 1. UMA optimistic oracle and Polymarket
- **Is:** Anyone proposes an answer with a bond (about $750 on Polymarket), with a 2-hour challenge window. A second dispute goes to a UMA token-holder vote (48-96 h, sources differ). In 2026, 1,150+ Polymarket markets reached arbitration by June, more than all of 2025. Bloomberg reports the effort to improve or replace the process is paused.
- **Solves:** Fast, cheap resolution of the ~99.8% of markets nobody contests (Polymarket says 0.2% trigger a vote).
- **Does not solve:** Contested or ambiguous facts. WSJ (May 2026): the top 10 wallets hold over 50% of votes in most disputes, at least 60% of active voters link to Polymarket accounts, and in 300+ disputes a voter held a stake in the outcome. Bloomberg: nine wallets hold about half and nearly always side with the winner. UMA's market cap (~$95M, Jul 2025) was below the volume of the markets it judged ($242M).
- **Incidents:** Ukraine minerals (Mar 2025, $7M, resolved Yes with no deal; "whale cast 25% of votes" is an UNVERIFIED allegation). Zelensky suit (Jul 2025, $237M, "No"). Venezuela "invasion" (Jan 2026, $10.5M, capture ruled not an invasion). Strategy BTC sale (Jun 2026, $85-175M depending on source; 32 BTC sold by 31 May but disclosed 1 June; reported settled "No" at 98.6%).
- **Steal:** Optimistic default (the answer stands unless someone posts a bond to challenge). Proposer whitelist: 5+ proposals in 6 months and over 95% accuracy (UMIP-189, Aug 2025; "37 addresses" UNVERIFIED).
- **Trap:** Token-weighted final votes. Rule-text ambiguity is where the money and the disputes are.
- Src: https://www.theblock.co/news/markets/2025-08-12-polymarket-uma-oracle-update-366507 (2025-08-12); https://docs.uma.xyz/using-uma/default-proposer-whitelist (undated); https://www.financemagnates.com/fintech/polymarkets-arbitration-model-faces-conflict-of-interest-questions/ (WSJ, May 2026; date of article UNVERIFIED); https://defirate.com/news/polymarket-trader-loses-500k-loss-after-rules-change-microstrategy-btc-market/ (Jun 2026); https://decrypt.co/329210/polymarket-rules-no-237m-controversial-bet-over-zelenskyys-suit (2025-07); https://www.theblock.co/post/348171/polymarket-says-governance-attack-by-uma-whale-to-hijack-a-bets-resolution-is-unprecedented (2025-03).

## 2. Kleros
- **Is:** Jurors are drawn at random weighted by PNK stake. Coherent jurors earn fees, incoherent lose stake, appeals use larger juries. V2 runs on Arbitrum; Certora review dated 2026-03-03. About 900+ disputes since 2018 and 800+ jurors (April 2026 secondary analysis); PNK about $0.008, market cap about $7.5M (Oct 2026).
- **Solves:** Small subjective disputes with legible rules (escrow, listings).
- **Does not solve:** Volume. 900 cases in 8 years is not a news-claim pipeline. Ruling latency and per-case fees: not found. The token cap bounds corruption cost (INFERENCE). Schelling-point payouts are open to p+epsilon bribery (Buterin 2015, theory; I found no documented attack on Kleros).
- **Steal:** Appeals with growing juries; coherence-based rewards; use as the last rung only.
- **Trap:** Making it the main path.
- Src: https://www.certora.com/reports/kleros-v2 (2026-03-03); https://cryptorank.io/price/kleros (Oct 2026); https://blog.ethereum.org/2015/01/28/p-epsilon-attack (2015-01-28).

## 3. Augur and Reality.eth
- **Augur:** On 2026-04-08 a community member deliberately escalated a dispute ("did Artemis II lift off?", correct answer Yes) to test the fork backstop. Migration deadline was about 1 Aug; only 33.6% of REP had migrated by late July; Kraken delisted REP (notice 2026-07-17). Post-deadline outcome UNVERIFIED.
- **Reality.eth:** Answers carry bonds; a higher bond overrides; an optional arbitrator (often Kleros) settles. Current 2026 status UNVERIFIED. One analyst warns of dollar-auction escalation.
- **Solves:** Makes lying cost money in proportion to the stake.
- **Does not solve:** Speed. The fork backstop took about four months for a question with an obvious answer.
- **Steal:** Escalating bonds. **Trap:** Forks as a routine path.
- Src: https://cryptobriefing.com/augur-rep-migration-deadline-coinbase/ (Jul 2026); https://support.kraken.com/zh-hant/articles/augur-migration (2026-07-17); https://github.com/kleros/cross-chain-realitio-proxy (undated).

## 4. Chainlink-style oracles
- **Is:** Chainlink Data Streams and Automation settle Polymarket price markets (announced Sept 2025; vendor claims under 5 min vs 1-2 h). For subjective events Chainlink says it is "building" a hybrid with data providers and AI models; UMA still handles disputes.
- **Solves:** Objective, machine-readable facts.
- **Does not solve:** News claims. There is no ground-truth feed; someone chooses the sources.
- **Steal:** Route deterministic checks automatically, escalate only the subjective remainder. **Trap:** Calling a source-picker an oracle.
- Src: https://www.theblock.co/post/370444/polymarket-turns-to-chainlink-oracles-for-resolution-of-price-focused-bets (Sept 2025).

## 5. Prediction markets: Polymarket, Kalshi, Manifold, Metaculus
- **Is:** Polymarket (crypto, UMA-resolved), Kalshi (CFTC-regulated; rulebook has an Outcome Review Committee and no independent appeal), Manifold (play money), Metaculus (reputation, grant-funded: $2.75M Open Phil 2024, $750K SFF 2025).
- **Solves:** Aggregates belief on well-specified future events; price is a continuous confidence signal.
- **Does not solve:** Verdicts on news claims. Markets resolve by reading "credible reporting", so they are downstream of journalism. That creates pressure on sources: after a Times of Israel report (Mar 2026, $14M contract), bettors demanded the reporter change "hit" to "intercepted" and threatened him; Polymarket banned the accounts.
- **Manipulation:** Intrade 2012 (one trader about a third of Romney bets, lost ~$4M, Rothschild and Sethi 2015). Columbia preprint (Nov 2025, not peer reviewed): about 25% of Polymarket trades 2022-25 likely wash trades. Maduro wallet (Jan 2026): ~$32K turned into $400K+; insider status unproven. Kalshi "death carveout" class action (Mar 2026); NFL win-total misgrading (Jan 2026).
- **Steal:** Publish the resolution source rule up front; show a price as a confidence number next to a verdict. **Trap:** Using a market as the oracle for a claim store.
- Src: https://www.theblock.co/post/393790/polymarket-bettors-death-threats-reporter-missile-report-prediction-market (Mar 2026); https://fortune.com/2025/11/07/polymarket-wash-trading-inflated-prediction-markets-columbia-research (2025-11-07); https://www.csc2.ncsu.edu/faculty/mpsingh/local/Social/f15/wrap/readings/Rothschild+Sethi-prediction-markets-2015.pdf (2015); https://defirate.com/?p=5575 (Kalshi rulebook, undated).

## 6. Optimism RetroPGF / Retro Funding
- **Is:** Retroactive grants for past impact. Round 1: $1M, 58 projects, 22 badgeholders. Round 3 (Jan 2024): 30M OP, 501 projects, ~150 badgeholders. Round 4 onward: metrics-based, renamed "Retro Funding" (criticized for dropping "public goods"). Season 8 ran 31 Jul-24 Dec 2025 (budget proposal up to 20M OP, down 31% in ETH terms). 2026 status UNVERIFIED.
- **Solves:** "Easier to agree on what was useful than what will be useful" (Buterin): pay after outcomes are visible.
- **Does not solve:** Round 3 became a popularity contest: reviewing 640 projects was unrealistic, live ballot tallies invited lobbying, and projects messaged badgeholders to be listed.
- **Steal:** Pay on observed downstream use; hide tallies until close; constrain scope. **Trap:** Subjective judging at scale, and metrics that can be farmed (INFERENCE).
- Src: https://gov.optimism.io/t/retropgf-round-3-feedback-thread/6177 (early 2024); https://gitcoin.co/research/retropgf-impact-measurement-evolution (Nov 2024); https://gov.optimism.io/t/budget-board-proposal-for-retro-funding-for-season-8/10097 (2025-07); https://unchainedcrypto.com/optimisms-3-billion-retroactive-funding-round-draws-criticism-for-name-change/ (2024; date UNVERIFIED).

## 7. Gitcoin and quadratic funding
- **Is:** Matching funds scale with the number of donors. Grants Stack and Grants Lab sunset May 2025; Passport moved to human.tech; rounds continue. GG24 (Oct 2025) required Passport score above 50 or 15+ stamps, $1+ donations, COCM matching. Over $68M disbursed since 2019.
- **Solves:** Surfaces broad small-donor preference.
- **Does not solve:** Sybils. Payout per head makes fake heads profitable, the same shape as a royalty per cache hit (INFERENCE). Passport cut flagged addresses ~60% in GG23; collusion among real identities is harder to catch.
- **Steal:** Cluster-aware matching (COCM), scored identity, paid human review of flagged accounts. **Trap:** Assuming an identity layer ends the arms race.
- Src: https://gov.gitcoin.co/t/gg24-oss-quadratic-funding-results/24782 (late 2025); https://human.tech/blog/defending-gitcoin-grants (2025); https://gov.gitcoin.co/t/focusing-gitcoins-future-sunsetting-grants-stack-eol-may-2025/20333 (2025-04).

## 8. Assurance contracts, dominant assurance, bounties, crowdfunded news
- **Is:** Kickstarter is all-or-nothing, 41.4% success (624,712 projects, undated). Tabarrok's dominant assurance contract (1998) pays pledgers a bonus if the threshold fails; I found no real deployment. Critique: entrepreneur profit scales with square root of consumers, and parameters need information (LessWrong, undated). News: Spot.us (2008; 160 funded projects by early 2011; sold 2011, success fell), Beacon Reader and Contributoria shut, WikiTribune cut paid staff 2019. No data found on fact-check bounties.
- **Solves:** Coordinates who pays by pre-commitment and reveals demand.
- **Does not solve:** Pledges are the sponsor's choice, which is selection bias by construction. A stored verdict is non-excludable, so everyone waits for someone else to pay.
- **Steal:** Pledge, threshold, refund, with visible demand per claim. **Trap:** Treating DACs as proven.
- Src: https://en.wikipedia.org/wiki/Assurance_contract; https://mason.gmu.edu/~atabarro/PrivateProvision.pdf (1998); https://www.lesswrong.com/posts/5mEiLkG2vcAbwFcz4/scaling-laws-for-dominant-assurance-contracts (undated); https://poynter.org/?p=119940 (2011-02).

## 9. Staking, slashing, peer prediction
- **Is:** EigenLayer separates objectively attributable faults (slashable on-chain) from intersubjective ones (resolved by EIGEN "forking", a "last-resort nuclear option"; CoinDesk May 2024 said forking was not finished). Peer prediction (Bayesian Truth Serum, Peer Truth Serum) pays agents for agreeing with peers when no ground truth exists.
- **Does not solve:** News verdicts are intersubjective, so slashing needs an adjudicator and the regress returns. Peer prediction needs a common prior or many agents, and uninformative equilibria (everyone reports the same signal) can pay more than truth (Kong and Schoenebeck, 2016). Collusion: not found in my sources.
- **Steal:** Score against ground truth that arrives later (retroactive). **Trap:** Peer prediction in small adversarial pools.
- Src: https://blog.eigencloud.xyz/eigen/ (undated); https://www.coindesk.com/tech/2024/05/01/the-protocol-eigenlayers-intersubjective-forking-is-objectively-not-done (2024-05-01); https://arxiv.org/abs/1603.07751 (2016).

## 10. Community Notes (bridging, no payment)
- **Is:** Matrix factorization over note-rater data; a note shows only if raters who usually disagree both rate it helpful (shown at score above 0.40). Contributors are unpaid. Live on X, Meta US (Mar 2025; 1.4M contributors and 50,000+ notes after ~1.5 years), TikTok Footnotes (Jul 2025, ~80K contributors, weeks to appear). On X, 24 of 27 enrolled AI accounts wrote 31,464 notes (7.4% of volume), Sep 2025-Mar 2026 (R Street).
- **Solves:** Legitimacy without a paid arbiter or a sponsor; open algorithm and data.
- **Does not solve:** Coverage and timing. DDIA (1.76M notes, Jan 2021-Mar 2025): over 90% never published; English publication rate fell from 9.5% (2023) to 4.9% (early 2025). Notes attach after a post spreads, not before. Threshold manipulation: up to 10.7% of low-quality notes pushed over the bar with under 10 ratings (UNVERIFIED, one paper).
- **Steal:** Agreement across disagreeing raters as the legitimacy test for contested items; AI drafts with human ratings. **Trap:** Expecting a verdict at lookup time.
- Src: https://www.malaymail.com/news/tech-gadgets/2025/07/10/stuck-in-limbo-over-90pc-of-xs-community-notes-fact-checks-never-reach-the-public/183435 (2025-07-10); https://arxiv.org/pdf/2210.15723 (2022-10); https://arxiv.org/pdf/2512.19947 (2025-12); https://www.rstreet.org/research/ai-writers-on-community-notes-an-evaluation-of-seven-months-of-data/ (2026); https://techpolicy.press/meta-brings-community-notes-to-latam-without-showing-what-success-looks-like (2026; date UNVERIFIED); https://techcrunch.com/2025/07/30/tiktoks-crowdsourced-fact-checks-called-footnotes-launch-in-the-u-s (2025-07-30).

## 11. YouTube Content ID, music collecting societies
- **Is:** Fingerprint match, automatic claim, revenue split. Over $12B paid to rightsholders to Dec 2024; over 90% of claims monetized rather than blocked; 2.2B claims in 2024; access limited to a few thousand vetted partners; 65%+ of 2024 disputes went the uploader's way. US MLC received $424M of unmatched "black box" royalties (Feb 2021); about 50% was still unpaid in Oct 2024.
- **Solves:** A stable identity, automatic attribution and payout on reuse, at scale. This is the closest structural precedent for the author's royalty idea.
- **Does not solve:** It is a vetted club with a dispute path. Open claiming is abused: a DOJ case where falsely claiming unmonetized music took $24M. Unmatched money piles up.
- **Steal:** Vet claimants; default to "monetize, don't block"; a dispute path with release on silence. **Trap:** Open royalty claims. Streaming fraud shows it: Michael Smith used ~1,040 bot listeners and thinly spread plays, took ~$8M, pleaded guilty Mar 2026.
- Src: https://www.digitalmusicnews.com/2025/05/23/youtube-content-id-payouts/ (2025-05-23); https://www.themlc.com/news/billboard-mlc-receives-over-424m-unmatched-black-box-streaming-royalties (2021-02); https://www.hypebot.com/mlc-black-box-funds/ (2024-10); https://thesource.com/2026/03/20/north-carolina-man-pleads-guilty-in-8-million-ai-streaming-botting-fraud-scheme/ (2026-03-20).

## 12. Micropayments for content: Brave BAT, Coil, Flattr, Blendle
- **Status:** Brave BAT live; Roadmap 4.0 (2026-07-09) adds agentic payments and a Creator Contribution Protocol; earlier creator grants ~$5 of BAT each. Coil closed early 2023; Web Monetization is still a proposal (WICG), no adoption data found. Flattr closed Nov 2023. Blendle ended Dutch micropayments 2019 and US/German in 2023: of 1M+ registered, ~150K ever paid.
- **Why they fail:** Mental transaction cost (Szabo, Shirky): each purchase forces a decision, whatever the price. Subscription, bundle and subsidy beat per-item. Two-sided cold start.
- **Steal:** Bundle: consumers (feeds, agents) pay flat; split by measured use. Machine payers have no decision cost. **Trap:** Per-lookup charges to humans.
- Src: https://www.niemanlab.org/2023/08/the-poster-child-for-micropayments-for-news-is-getting-out-of-the-micropayments-business/ (2023-08-10); https://chriscoyier.net/2024/01/24/what-happened-with-the-web-monetization-api/ (2024-01-24); https://en.wikipedia.org/wiki/Flattr; https://marginalrevolution.com/marginalrevolution/2003/09/an_argument_why.html (2003).

## 13. Missed: AI-era pay-per-use (Wikimedia Enterprise, Cloudflare, RSL, x402)
- **Is:** Wikimedia Enterprise now has Amazon, Meta, Microsoft, Mistral, Perplexity (Jan 2026; terms undisclosed). Cloudflare pay-per-crawl uses HTTP 402 (beta vs folded into AI Crawl Control: sources conflict). RSL licence standard announced 2025-09-10 (pay-per-crawl, pay-per-inference). x402 (Linux Foundation): ~165M cumulative transactions, ~$50M, 69K agents by Apr 2026 per Coinbase via secondary; one March 2026 analysis put daily volume near $28K.
- **Steal:** Bulk licence with attribution; 402 handshake for agents. **Trap:** Counting transactions as revenue.
- Src: https://sumsub.com/media/news/wikipedia-makes-ai-licensing-deals-with-tech-giants/ (2026-01-19); https://www.spark.money/research/x402-protocol-ai-agent-payments (2026; date UNVERIFIED).

## 14. Crowd verification: Wikipedia, Hypothes.is / Web Annotation, Cofacts, crowd studies
- **Cofacts (Taiwan, 2016):** Users forward a suspicious LINE message; volunteers reply; the database keeps every reply, so repeat reports need no new work. 400 editors (2018); 87K+ reports and 2K+ contributors (2022). Funded by civic grants and crowdfunding, not platforms. This is the closest working "verify once, look up many".
- **Crowd rating (Allen et al., Sci. Adv., 2021-09):** 1,128 raters judged 207 articles from headline and lede only; 12-20 balanced raters matched fact-checkers; about $0.90 per story. Open participation invites partisans.
- **Web Annotation:** W3C Recommendation 2017-02-23 (JSON-LD), still a base for new work (EPUB profile Feb 2026). Hypothesis's own 2026 status: UNVERIFIED.
- **Steal:** Claim-keyed reuse; balanced small crowds; a portable annotation format. **Trap:** Volunteer-only cannot meet breaking-news latency (INFERENCE).
- Src: https://taiwaninsight.org/2022/10/12/the-bot-fighting-disinformation-the-story-of-cofacts/ (2022-10-12); https://www.niemanlab.org/2018/08/line-is-another-chat-app-rife-with-spam-scams-and-bad-information-the-volunteer-supported-cofacts-is-fact-checking-them-in-the-open/ (2018-08); https://pmc.ncbi.nlm.nih.gov/articles/PMC8442902 (2021-09); https://lists.w3.org/Archives/Public/public-review-announce/2026Feb/0012.html (2026-02).

## 15. Professional fact-checking economics
- **Status:** Duke Reporters' Lab (2026-06-12): 437 projects, down from 464 in 2024; 10 launched vs 30+ stopped in 2025. IFCN 2025 report (Mar 2026): 45.3% saw revenue fall, 76% vulnerable or in crisis; Meta's share of revenue 34.3% (45.5% in 2024); grants are now top source. Meta ended the US program in 2025. Google removed ClaimReview snippets (Jun 2025; they had 120M EU views in H1 2024). Logically (~£30M raised) went through a pre-pack sale in 2025 (single source).
- **Unit cost:** 4 hours to 1 day per claim (Reporters' Lab estimate, via 2021 slides); one outlet's arithmetic: ~$1,000 per article paid by Facebook (2018, UNVERIFIED). Crowd benchmark ~$0.90.
- **Lesson for sponsors:** The sponsor was one platform and it left. The standard shared verdict store (ClaimReview) lost its biggest consumer.
- Src: https://reporterslab.org/?p=4294 (2026-06-12); https://www.poynter.org/wp-content/uploads/2026/03/2026-State-of-Fact-Checkers-4.pdf (2026-03); https://www.niemanlab.org/2025/06/google-kills-the-fact-checking-snippet/ (2025-06); https://sifted.eu/articles/anti-misinformation-startup-logically-lays-off-dozens-in-global-cost-cutting-drive (2025-02).

## 16. Token-incentivized news verification
- **Civil (2018-2020):** Token sale reached ~$1.4M against an $8M floor, 82% from ConsenSys; refunded Oct 2018; shut Jun 2020, staff to ConsenSys.
- **TruStory (2018-2020):** Staked-token debates, $3M raised; shut Jan 2020, "unsustainable".
- **WikiTribune (2017-2019):** see item 8.
- **Fact Protocol (2022, Polygon, FACT token planned):** status UNVERIFIED. **Factland DAO:** random juries plus betting; Fortune (Oct 2024) said tokenomics unfinished and CFTC derivatives risk; current status UNVERIFIED. *Follow-up search 2026-11-09: CEO called it beta and "a DAO in name only, at the moment" (Jan 2024); its "Bad News" newsletter was relaunched as a standalone project; no 2025-26 news found.* **Userfeeds** ($800K seed, 2017): outcome UNVERIFIED.
- **Lesson:** None found at scale. Failures: token demand needs users first, one funder dominates, derivatives law bites.
- Src: https://fortune.com/2018/10/16/civil-blockchain-media-startup-cancels-ico-offering-full-refund-bought-tokens (2018-10-16); https://www.theblock.co/news/ecosystems/2020-06-02-blockchain-media-startup-civil-shuts-down-67235 (2020-06-02); https://www.theblock.co/news/ecosystems/2020-01-30-vc-backed-token-project-trustory-is-shutting-down-because-of-unsustainable-business-model-54504 (2020-01-30); https://fortune.com/crypto/2024/10/07/factland-twitter-x-election-crypto-misinformation-wired-musk (2024-10-07).

## Failure modes catalog
- **Whale/governance capture:** UMA Ukraine minerals, Mar 2025 (alleged 25% of votes; UNVERIFIED).
- **Conflicted voters:** WSJ May 2026, 300+ disputes with a voter holding a stake.
- **Rule-lawyering on ambiguity:** Zelensky suit; Venezuela "invasion"; Strategy sale date vs disclosure date.
- **Pressure on the source of truth:** Bettors threatening a reporter, Mar 2026.
- **Price manipulation and wash trading:** Intrade 2012; Polymarket ~25% (preprint).
- **Insider information:** Maduro wallet, Jan 2026 (unproven).
- **Sybil heads in per-head payouts:** Gitcoin QF; Passport flagged ~60% fewer addresses.
- **Popularity and lobbying:** RetroPGF 3.
- **Fabricated reuse to farm royalties:** Spotify bots (~$8M); Content ID false claims ($24M).
- **Unclaimed pool:** MLC $424M black box.
- **Funder capture and single-funder collapse:** Civil (82% ConsenSys); fact-checkers (Meta 45.5% of revenue in 2024).
- **Non-resolution:** Community Notes, over 90% never shown.
- **Bond escalation past profitability:** Reality.eth dollar-auction warning.
- **Truth-telling not the best equilibrium:** peer prediction (theory).

## Cross-cutting lessons
- Resolve cheaply by default, and make challenge cost money (optimistic pattern). Keep humans for the contested few percent.
- The contested tail breaks every mechanism: token votes get captured, juries are slow, forks take months, bridging often returns nothing.
- Every system that pays per unit of reuse or per head got farmed. Any royalty needs vetted claimants, caps, and detection (Content ID is the survivor).
- Who writes the question text matters most. Ambiguity, not malice, produced most disputed payouts.
- Permissioned-with-track-record (UMA whitelist, Content ID partners) is what actually shipped after open designs failed.
- Human micropayments fail on decision cost; bulk licences and machine payers are the live models.
- Single-funder dependence kills: Meta, ConsenSys, Google's ClaimReview.
- Resolution depends on independent reporting, and money creates pressure on reporters.

## Surprises: things that contradict the working hypothesis
- **A royalty on cache hits is the exact structure that was farmed** (streaming bots, Content ID claims, QF sybils). The sybil-sponsor worry is not hypothetical.
- **The expensive part may not be computing verdicts.** A balanced crowd costs ~$0.90 per story vs ~$1,000 professional; the binding cost is legitimacy and latency on contested items. Community Notes shows the typical outcome is no verdict.
- **Storage already exists and the consumer left.** ClaimReview exists; Google dropped the display in 2025. Lookup integration is the weak link. Cofacts already does claim-keyed reuse with volunteers and no money.
- **Sponsor demand is fragile.** The one real sponsor (Meta) pulled back; token-funded attempts failed to raise even $8M.
- **Open adjudication drifted to a permissioned list** (UMA whitelist). Openness did not survive contact with money.
- **Prediction markets sit downstream of verdicts**, not upstream, and their resolvers have been captured more than once.
- **Payers are shifting to machines in bulk** (Wikimedia, Cloudflare, x402), which fits agent lookups better than per-hit royalties to individual sponsors, though volumes are still tiny.
