# Prior art B: keying and distributed lookup

Survey date 2026-10-23. Source dates are publication dates where visible; "undated" means none shown. Unconfirmed claims are marked UNVERIFIED.

Limits: the web-search budget ran out mid-survey and arxiv.org, Wikipedia and several Google/Apple pages returned HTTP 403, so many facts come from search-tool summaries. Read directly: vLLM and Anthropic caching docs, NIP-32/73, atproto label lexicon, PDQ/TMK/Clubcard/Cofacts READMEs. Not surveyed: InVID-WeVerify, NewsGuard, Google Password Checkup PSI, BitTorrent BEP 44.

## Summary table

| Item | Status Oct 2026 | Verdict for a news-verdict store |
|---|---|---|
| LLM prefix caching | Mainstream, exact match | Steal chained keys, salts, TTL; exactness does not transfer |
| Semantic caches | Deployed, attacked in 2026 | Shows error and poisoning cost of fuzzy keys |
| IPFS / Kademlia / BitTorrent DHT | IPFS ~25k servers, ~0.3 s lookups | Finds "who has it", not verdicts; poor query privacy |
| Nostr | Alive; NIP-32 labels still draft | Signed events yes; no URL key standard |
| AT Protocol | IETF working group 2026 | Closest model for signed, retractable, issuer-chosen verdicts |
| Safe Browsing | v5 API; Chrome real-time via OHTTP | Best template for read-heavy lookup; prefix privacy weak |
| PIR / PSI / OHTTP | Shipping in iOS; fuzzy still research | Strongest privacy; linear server cost; exact keys |
| simhash / minhash | Old, stable | Cheap, imprecise, attackable |
| PDQ / TMK / C2PA soft binding | Open source; spec 2.4 | Images fine; TMK weak on clips |
| Claim matching | Active; CheckThat 2026 dropped it | 0.8 to 0.96 recall@10, no false-positive evidence |
| Event clustering | Live, mediocre accuracy | Good grouping, weak verdict key |
| Existing lookups | Supply shrinking | URL-to-verdict largely unserved |
| Investigation workspaces (evid.studio) | New, free sign-up | Strong before publication; no outside proof for readers |

## 1. LLM prefix caching and KV reuse

- **What/status.** vLLM hashes each full KV block as hash(parent hash, block tokens, extras such as LoRA id, image hashes, `cache_salt`); sha256 default since v0.11, xxhash optional with stated collision risk. Anthropic keys a cumulative prefix hash (tools, system, messages), requires "100% identical" segments, 5 min TTL (1 h option), workspace-isolated. OpenAI routes on a hash of roughly the first 256 tokens; caches in 128-token steps over 1024. SGLang uses a radix tree with LRU.
- **Solves.** Reuse of expensive work when input is byte-identical from the start; output unchanged.
- **Does not solve.** Position matters: an early edit changes every later key; paraphrase, translation, screenshots never hit. A KV block is a pure function of its prefix, so a hit is always right; a verdict depends on time, evidence and issuer. Non-prefix reuse (CacheBlend, 15% recompute in LMCache) is approximate.
- **Steal.** Cumulative hashing for a hierarchy; per-trust-domain salt; TTL refreshed on use; "approximate hit, then selective recompute".
- **Sources.** vLLM doc, undated, fetched 2026-10-23: https://raw.githubusercontent.com/vllm-project/vllm/main/docs/design/prefix_caching.md . Anthropic, undated, fetched 2026-10-23: https://platform.claude.com/docs/en/build-with-claude/prompt-caching . OpenAI, undated (retention figures conflict, UNVERIFIED): https://developers.openai.com/api/docs/guides/prompt-caching . SGLang, 2023-12: https://arxiv.org/pdf/2312.07104 . LMCache, undated: https://docs.lmcache.ai/kv_cache_optimizations/blending.html

## 2. Semantic caches and their attacks

- **What/status.** Cache keyed by embedding similarity over a threshold (GPTCache and others); in production; attacked in 2026.
- **Solves.** Hits on paraphrases.
- **Does not solve.** Error control: MeanCache found GPTCache's suggested 0.7 threshold suboptimal (best 0.78 to 0.83); vCache says static thresholds have no correctness guarantee. CacheAttack (2026-01) appends adversarial suffixes so another prompt hits a victim's key: 86% hijack hit rate (corrected 2026-12-14: a hit rate, not an attack success rate; an NDSS 2026 paper reports 81–89% attack success), transfers across embedding models; LaCache (2026-08) proposes a defense (results UNVERIFIED). Gu et al. found cross-user cache sharing, detectable by timing, in seven API providers.
- **Steal.** Tenant isolation; per-item learned thresholds with a target error rate; never treat a fuzzy hit as authoritative.
- **Sources.** MeanCache, 2024-03: https://arxiv.org/pdf/2403.02694 . vCache, 2025-02: https://arxiv.org/pdf/2502.03771v4 . CacheAttack, 2026-01: https://arxiv.org/html/2601.23088 . LaCache, 2026-08: https://arxiv.org/pdf/2608.01718 . Gu et al., 2025-02 (ICML 2025): https://proceedings.mlr.press/v267/gu25b.html

## 3. IPFS, Kademlia, BitTorrent DHT, old P2P

- **What/status.** Content addressing plus a Kademlia DHT mapping CID to provider. ProbeLab week 29 2026: 23k to 25k DHT servers, ~400k clients, average lookup just over 0.3 s. Mainline DHT: 15 to 27 million nodes/day in 2013; no recent figure found.
- **Solves.** Ownerless "who has this key"; self-verifying data.
- **Does not solve.** Tail latency (IPFS provider retrieval averaged ~6 s, max 1.5 h in a 2022 study; Mainline median about a minute in 2007, under 200 ms after later fixes, thesis date UNVERIFIED). Sybils (~300k in Mainline, 2012). Privacy: Bitswap broadcasts wants to all connected peers and DHT lookups expose the CID. IPFS added central indexers (IPNI). DHTs point to immutable blobs, not contested verdicts. Old networks: Napster's central index died to litigation (2001); Gnutella flooding did not scale.
- **Steal.** Content addressing for signed records; Peer2PIR shows PIR can be bolted on (private peer routing under 100 ms, provider ads under 1.5 s).
- **Sources.** ProbeLab, 2026-07: https://discuss.ipfs.tech/t/probelab-s-notable-ipfs-performance-results-week-29-2026/20276 . IPFS evaluation, 2022-08: https://arxiv.org/pdf/2208.05877 . Workload study, 2022-12: https://arxiv.org/pdf/2212.07375 . Mainline, 2013: https://www.cl.cam.ac.uk/~lw525/MLDHT/ . KTH thesis, undated: https://people.kth.se/~rauljc/lic . Bitswap monitoring, 2021-04: https://arxiv.org/pdf/2104.09202 . Peer2PIR, 2024-05: https://arxiv.org/pdf/2405.17307 . IPNI: https://probelab.io/ipfs/kpi . P2P history slides, undated: https://courses.cs.washington.edu/courses/cse461/07wi/lectures/lec17.pdf

## 4. Nostr

- **What/status.** Signed events on relays queried by filter. NIP-32 (kind 1985 labels) is still `draft`/`optional`; NIP-73 defines external-content ids (`i` tag, kind `web` for URLs).
- **Solves.** Portable signed assertions, issuer choice, no gatekeeper.
- **Does not solve.** NIP-32 targets are `e`, `p`, `a`, `r`, `t`; URLs are not listed. NIP-73 says URLs are "normalized, no fragment" without defining normalization, so clients can mint different keys for one page. Outbox/NIP-65 scaling is disputed (2024 simulations flag connection overhead). Relays see filters (my inference). 2026 usage figures are inconsistent: UNVERIFIED.
- **Steal.** A kind tag beside the key; reverse-domain label namespaces.
- **Sources.** NIP-32, fetched 2026-10-23: https://raw.githubusercontent.com/nostr-protocol/nips/master/32.md . NIP-73: https://raw.githubusercontent.com/nostr-protocol/nips/master/73.md . Outbox debate, 2024 (secondary): https://opensats.org/topics/outbox

## 5. AT Protocol (Bluesky)

- **What/status.** PDS repos, relay firehose, AppViews, and independent labelers whose labels clients opt into. IETF "atp" working group chartered early 2026, initial scope repo and sync only.
- **Solves.** Signed, attributable, client-chosen verdicts. Label fields: `src` (DID), `uri`, `val` (<=128 chars), `cts` required; `neg` (retract), `exp`, `cid` (pin version), `sig` optional.
- **Does not solve.** `uri` is documented as "AT URI of the record, repository (account), or other resource" with generic uri format; whether AppViews honor web URLs is UNVERIFIED. Built for moderating accounts and posts, not claims. The AppView sees every read.
- **Steal.** The envelope (`src`, `neg`, `exp`, `cid`, `sig`); subscribe-to-issuers; alternative AppViews.
- **Sources.** Label lexicon, fetched 2026-10-23: https://raw.githubusercontent.com/bluesky-social/atproto/main/lexicons/com/atproto/label/defs.json . IETF WG, 2026-04-03: https://www.manton.org/2026/04/03/at-protocol-standardizations-is-officially.html . Moderation architecture, undated: https://docs.bsky.app/blog/blueskys-moderation-architecture

## 6. Google Safe Browsing

- **What/status.** Client keeps local SHA-256 hash prefixes; on a local hit it asks the server for full hashes. v5 requires exactly 4-byte prefixes, <=1000 per request, ~30 typical per URL. Chrome real-time mode (2024-03) sends encrypted prefixes through an Oblivious HTTP relay run with Fastly.
- **Solves.** Read-heavy lookup where nearly all queries miss: the local filter answers without network.
- **Does not solve.** Prefix privacy is weak: Gerbet et al. re-identified small domains and multi-prefix URLs; Trail of Bits (2019) challenged the k-anonymity claim. Keys are exact canonical URL expressions, so copies and paraphrases miss. The Lookup API sends the full URL. OHTTP needs a non-colluding relay; Chrome falls back to hash checks if it is unreachable.
- **Steal.** Base-rate trick; host-suffix/path-prefix hierarchy; prefix-then-full-hash; per-result cache duration. Related: Mozilla Clubcard ships exact set membership for WebPKI revocation in a few megabytes (corrected 2026-12-14: roughly 8 MB, not 6.7 MB).
- **Sources.** v5 API, undated: https://developers.google.com/safe-browsing/reference/rest/v5/hashes/search . Google blog, 2024-03-14: https://security.googleblog.com/2024/03/blog-post.html . Trail of Bits, 2019-10-30: https://blog.trailofbits.com/2019/10/30/how-safe-browsing-fails-to-protect-user-privacy/ . Gerbet et al. (authors UNVERIFIED), c. 2015: https://hal.archives-ouvertes.fr/hal-01120186 . Clubcard, 2025: https://research.mozilla.org/files/2025/04/clubcards_for_the_webpki.pdf

## 7. PIR, PSI, OHTTP (Apple, Checklist, Wally)

- **What/status.** Apple Live Caller ID Lookup (iOS 18) uses homomorphic-encryption PIR. Apple's URL filter API (WWDC25) checks a local Bloom filter, then queries a PIR server only on a possible match; no wildcards or regex. A third-party write-up adds an OHTTP relay (not in Apple's pages). Wally (Apple, 2024) does private nearest-neighbour search with HE, differential privacy and fake queries, >25K QPS claimed.
- **Solves.** Server learns neither key nor (with OHTTP) IP. Checklist (USENIX Sec 2021) in Firefox Safe Browsing cost 3.3x communication and 9.8x server compute.
- **Does not solve.** Cost is linear in database size: YPIR does 12.1 GB/s per core on 32 GB with 2.5 MB communication, about 2.6 core-seconds per query (my arithmetic). Checklist needs two non-colluding servers. Exact keys only; fuzzy private matching is research (Half-Moon Cookie, 2026-04, fuzzy PSI; costs UNVERIFIED). The server still learns a query occurred. An embedding is the text: Vec2Text recovered 92% of 32-token inputs exactly.
- **Steal.** Layering: local filter, OHTTP, PIR on candidate hits.
- **Sources.** Swift HE, 2024 (month UNVERIFIED): https://swift.org/blog/announcing-swift-homomorphic-encryption/ . Apple research, 2024-10-24: https://machinelearning.apple.com/research/homomorphic-encryption . Wally, 2024-06: https://arxiv.org/pdf/2406.06761 . Apple URL filter, 2025: https://developer.apple.com/documentation/networkextension/filtering-traffic-by-url.md ; third party, 2025-06-10: https://textslashplain.com/2025/06/10/apple-url-filter-api/ . Checklist, 2021: https://people.csail.mit.edu/henrycg/pubs/checklist/ . YPIR, 2024: https://eprint.iacr.org/2024/270 . Half-Moon Cookie: https://arxiv.org/pdf/2604.15641 . Vec2Text, 2023: https://ar5iv.labs.arxiv.org/html/2310.06816

## 8. Text near-duplicate hashing

- **What/status.** simhash (Charikar; Manku et al., WWW 2007, used in Google's crawler) gives fingerprints close in Hamming distance; minhash/LSH estimates Jaccard over shingles. Fingerprint size and radius at Google (64-bit, 3): UNVERIFIED.
- **Solves.** Cheap detection of syndicated copies with light edits.
- **Does not solve.** Precision: on 1.6 billion pages Charikar's method scored 0.50, shingling 0.38, a hybrid 0.79; neither worked within one site (boilerplate), which is news-site territory (Henzinger 2006). Paraphrase, LLM rewrite and translation defeat n-gram sketches. LSH is not pre-image resistant, so sketches leak input (FLoC/MinHash attacks, 2023). RETSim (2023-11) claims minhash is open to hash-busting (secondary).
- **Steal.** Sketch as candidate filter, verify with a second signal; sketch paragraphs, not pages.
- **Sources.** Manku et al., 2007: https://www.www2007.cpsc.ucalgary.ca/papers/paper215.pdf . Henzinger, 2006: https://infoscience.epfl.ch/record/99373 . FLoC/LSH, 2023-02: https://arxiv.org/pdf/2302.13635 . RETSim, 2023-11: https://arxiv.org/pdf/2311.17264

## 9. Perceptual media hashes and C2PA soft binding

- **What/status.** PDQ (images) and TMK+PDQF (video), open-sourced by Meta in 2019. C2PA soft-binding API (spec 2.1 to 2.4) resolves a fingerprint or watermark to a manifest (`/matches/byBinding`), with an `alg` field naming the algorithm; Adobe runs a TrustMark resolver.
- **Solves.** Re-encoded, resized, lightly edited copies.
- **Does not solve.** PDQ README: start at Hamming distance 31 or less, quality 50 or more, thresholds empirical, hashes vary with image libraries, no guaranteed rotation invariance. TMK README: built for near-identical full videos, "weak at matching clips", and news video is mostly clips. Attacks: gradient attacks forced NeuralHash collisions on about 90% of images (2021); Madden et al. (2024) find PhotoDNA, PDQ and NeuralHash robust under realistic attacker limits, but a public endpoint is an unlimited-query oracle (my inference). Screenshots need OCR then text matching.
- **Steal.** Algorithm id in every key; resolver API shape (fingerprint in, record ids out).
- **Sources.** PDQ README, fetched 2026-10-23: https://raw.githubusercontent.com/facebook/ThreatExchange/main/pdq/README.md . TMK: https://raw.githubusercontent.com/facebook/ThreatExchange/main/tmk/README.md . Madden et al., 2024-06: https://arxiv.org/html/2406.00918v2 . Struppek et al., 2021-11: https://arxiv.org/pdf/2111.06628 . C2PA 2.4, undated: https://spec.c2pa.org/specifications/specifications/2.4/softbinding/Decoupled.html

## 10. Claim detection, normalization, previously-fact-checked-claim retrieval

- **What/status.** MultiClaim (EMNLP 2023): 28,092 posts in 27 languages, 205,751 fact-checks in 39 languages, 31,305 pairs (4,212 crosslingual); data on request; includes OCR and English translations. SemEval-2025 Task 7 reuses it. CheckThat! 2025 had claim normalization (20 languages, METEOR-scored); the 2026 lab lists source retrieval, numerical claims and article generation, with no normalization or claim-retrieval task. ClaimBuster scores check-worthiness (23,533 US debate sentences).
- **Solves.** Candidate fact-checks across languages. Success@10: ~0.83 for plain E5/T5 on MultiClaim (2025); 0.94 monolingual and 0.81 crosslingual for one SemEval entrant; 0.96 average for the winner. LLM re-ranking was best in Ramponi et al. (EMNLP 2025). CheckThat! 2022 BM25-style baseline: MAP@5 0.82 English, 0.32 Arabic.
- **Does not solve.** Success@10 leaves a human to pick. I found no false-positive rate on posts lacking a fact-check, the real case: Full Fact reports ~10 million daily sentence comparisons yielding dozens of true matches. OCR was too noisy for one group to use. METEOR against one human rewrite is a weak test of claim identity. ClaimBuster is trained on political sentences; no claim-to-fact-check matching found.
- **Steal.** Full Fact's two-stage matcher (BERT match model plus number/person/organisation comparison).
- **Sources.** MultiClaim, 2023-05: https://arxiv.org/pdf/2305.07991 . SemEval-2025 T7, 2025-05: https://arxiv.org/pdf/2505.10740 ; entrant: https://arxiv.org/pdf/2504.16627 . Bias study, 2025-09: https://arxiv.org/pdf/2509.25138 . Ramponi et al., 2025-05: https://arxiv.org/pdf/2505.22118 . CheckThat! 2025: https://arxiv.org/pdf/2503.14828.pdf ; 2026: https://arxiv.org/pdf/2602.09516 ; 2022 baselines: https://codalab.lisn.upsaclay.fr/competitions/4260 . ClaimBuster, 2017: https://ranger.uta.edu/~cli/pubs/2017/claimbuster-kdd17-hassan.pdf . Full Fact, undated: https://fullfact.org/politics/ai-tools-spot-misleading-election-claims/

## 11. Event clustering (GDELT, Event Registry)

- **What/status.** Event Registry clusters news into cross-lingual events (~100k feeds, 15 languages per an undated talk). GDELT codes events every 15 minutes (ONS note, undated). SemEval-2022 Task 8 tested same-story similarity.
- **Solves.** A coarse, stable scope grouping coverage across outlets and languages.
- **Does not solve.** A 2025 study found ~55% accuracy on GDELT's key fields and up to 20% redundancy; 2014 critiques cover coding and geographic bias. Task 8's best system reached 0.818 correlation (humans higher). No published Event Registry accuracy found (UNVERIFIED). One event holds many claims; one verdict per event is the wrong unit.
- **Steal.** Event id as a coarse privacy bucket; multi-dimensional similarity.
- **Sources.** Event Registry, 2014: https://archives.iw3c2.org/www2014/proceedings/companion/p107.pdf ; JAIR, 2016: https://jair.org/index.php/jair/article/view/10981 . GDELT study, 2025-10: https://doaj.org/article/8b06dbbde8ac4947bb9f91a9da2e99d7 . Critique, 2014-02-20: https://politicalviolenceataglance.org/2014/02/20/raining-on-the-parade-some-cautions-regarding-the-global-database-of-events-language-and-tone-dataset/ . SemEval-2022 T8: https://aclweb.org/anthology/2022.semeval-1.156.pdf

## 12. Existing "text or URL in, verdicts out" systems

- **What/status.** Google Fact Check Tools API (`claims:search`, `claims:imageSearch`, v1alpha1, API key) over ClaimReview; Fact Check Explorer (a May 2026 third-party guide says it works; no official 2026 statement found). Google retired ClaimReview rich results in Search in June 2025. Full Fact AI: 40+ groups, 30 countries. Cofacts: CC0 database, LINE chatbot, ~45,000 verified items. X Community Notes: notes attach to a post; since 2023 a note can be scoped to the image or video and follow matching media. Extensions found (FactCheck+, Verify) query the Fact Check API or Google Custom Search by claim text.
- **Solves.** Claim-text search over ~398k ClaimReviews since 2016 (2026-01).
- **Does not solve.** Keys are claim text plus review URL, not the URL where a reader met the story; I found no extension resolving page URL to verdicts (not exhaustive). Supply is shrinking: 441 active projects at end of 2025, 437 on 2026-06-01, with 10 new and 30+ stopped in 2025. Cofacts' matching internals are not in its README (UNVERIFIED). ClaimReview field details (`itemReviewed.appearance`) unconfirmed: schema.org fetch failed.
- **Steal.** Cofacts: open license, replies attached to message objects. Community Notes: explicit scope flag (post vs media), public data and code. ClaimReview: publisher markup as a seed corpus.
- **Sources.** API docs, undated: https://developers.google.com/fact-check/tools/api . Poynter, 2025-07-21 (via search summary): https://www.poynter.org/ifcn/2025/google-claimreview-fact-checks-snippets-removed/ . Reporters' Lab census, 2026-06-12: https://reporterslab.org/latest-news/ . VeriTaS, 2026-01: https://arxiv.org/pdf/2601.08611 . Cofacts impact: https://en.cofacts.tw/impact ; README, fetched 2026-10-23: https://raw.githubusercontent.com/cofacts/rumors-api/master/README.md . Community Notes media, 2023-09 (current status UNVERIFIED): https://www.slashgear.com/1387383/twitter-x-community-note-videos/ . Extensions: https://chromewebstore.google.com/detail/mpclaodmeokneaaajfhdlkdfnipdkogh

## 13. Archives of fact-checks (added 2026-12-22)

Missed in the first survey, and found only after the clock (D74) was running. **The clock is not the first daily archive of fact-checks.** What it may add is independent proof of dates (OpenTimestamps) and image fingerprints.

- **Fact-Check Insights.** 257,884 fact-checks from 188 organisations, tagged with ClaimReview or MediaReview, updated daily. JSON and CSV, CC BY, free after registration.
- **MediaVault.** An archive of images, videos and posts that fact-checkers have examined, filled from MediaReview links and from users. Free for fact-checkers, journalists and researchers after registration.
- **Who runs them.** Duke Reporters' Lab built both in 2023. In 2025 they were transferred to **Full Fact** and **Fundación Maldita.es**.
- **claimreview-data** (Martino Mensio, for MisinfoMe). Collects ClaimReviews daily from Data Commons, the Google Fact Check API and the fact-checkers' own sites, then cleans them and normalises the ratings. 1,875 releases on GitHub, the oldest dated 2020-08-24, the latest 2026-12-21. CC BY-NC-SA 4.0, so its data can't go into the CC0 log.
- **Does not solve.** None of the pages read mention tamper-evident history or proof of dates. MediaVault itself needs a login and was not seen, so this is UNVERIFIED for it.
- **Steal.** Ask before building: both could be stamped as they are, using fingerprints only.
- **Sources**, all read 2026-12-22: https://www.factcheckinsights.org/ ; https://www.factcheckinsights.org/about ; https://www.factcheckinsights.org/guide ; https://reporterslab.org/2024/12/03/locking-up-misinfo-in-the-reporters-lab-vault/ ; https://github.com/MartinoMensio/claimreview-data (README and release list).

## 14. Investigation workspaces: evid.studio (added 2027-01-01)

- **What/status.** A private workspace where a newsroom collects evidence, links people, companies and payments, and writes the report. Apparently made by the investigative journalist and hacker Lilith Wittmann: on 2026-12-31 she announced that the tool she had used for months was now public (bring your own API and AI keys, use at your own risk). Her post's short link was not opened, and evid.studio names nobody, so the match is an inference. Free to sign up.
- **Solves.** Everything before publication. Citations point to a passage, a page area or a second of a recording in a saved version. An editor decides each claim and gives a reason. Competing explanations are compared side by side, without a probability.
- **Agrees with us.** A matching fingerprint can't prove that the contents are true. Copies of one source count as one. An empty search can't establish absence (compare D88, D89).
- **Does not solve.** The reader outside the team. I found no proof of dates from outside, and no public page where anyone can check a case; the evidence package's file list is unsigned. I found no open-source licence either.
- **Steal.** The **shared-origin link**: an editor marks one source as a mirror, translation or derivative of another. The pair then counts as one source for that specific claim, and the link can be undone. It covers copying, not a shared interest, and D89 needs both.
- **For Nexhibit.** Don't build a tool for investigators. Be the public layer after one: stamp a finished evidence package, so that others can check it.
- **Limits.** From the documentation only: 9 of 68 guides read in full, the rest in part or by keyword. The product was not used.
- **Sources**, all read 2027-01-01: https://evid.studio/docs ; https://evid.studio/docs/source-checks ; https://evid.studio/docs/claims ; https://evid.studio/docs/hypotheses ; https://evid.studio/docs/corrections ; https://evid.studio/docs/exhibits ; https://evid.studio/docs/research ; announcement: https://x.com/LilithWittmann/status/2138745522668396747

## Keying options compared

| Key | Matches | Misses | Attacks | Query privacy |
|---|---|---|---|---|
| Exact hash (normalized URL/text) | Same URL after canonicalization; identical text | Any edit, paraphrase, translation, screenshot; canonicalization differs per client (NIP-73 gap) | One-character evasion; SHA-256 collision infeasible | Best: local filter, prefix, PIR. Small-domain keys still re-identifiable |
| simhash / minhash | Syndicated copies, light edits | Paraphrase, rewrite, translation; boilerplate false hits (precision 0.5) | Edit to evade; engineered near-collisions (inference); sketches leak content | Radius search needs server-side neighbor lookup; prefix tricks do not apply directly |
| Embedding | Paraphrase, cross-lingual (0.8 to 0.96 success@10) | Number, negation, entity changes (why Full Fact adds entity checks); calibration | Suffix collisions (86% hijack hit rate in semantic caches; see correction above); no formal error bound | Worst: embedding inverts to text, so the vector is the query |
| Canonical claim form | Same assertion in other wording, if normalizers agree | Multi-claim posts, context; normalizers disagree so hashes differ | Prompt injection into normalizer | Hashable if deterministic (exact-key privacy), else embedding case |
| Event id | All coverage of one event | Claim-level truth; clusters drift; ~55% field accuracy in GDELT | Flood or seed to merge/split clusters (inference) | Large anonymity set, but assignment needs content |
| Hierarchy (domain, URL, event, claim) | Fall-through coarse to fine | Each level keeps its weakness; needs precedence rules | Poison a coarse level to mislabel all below | Query coarse level locally; leak only on descent |
| Perceptual media hash (added) | Re-encodes, resizes | Clips, crops, screenshots of video | Gradient attacks; open oracle removes query limits | Fuzzy, like simhash; C2PA resolver sees the fingerprint |

## Cross-cutting lessons

- Every working system is two-stage: cheap candidates, then a strict check (Safe Browsing full hash, Full Fact entity match, CacheBlend recompute).
- The base rate drives design: most items have no verdict, so a compact local negative filter (Safe Browsing, Clubcard, Apple Bloom stage) answers nearly all queries with no traffic and no leak.
- Query privacy is layered and each layer costs: local filter, OHTTP (non-colluding relay), PIR (linear server work), fuzzy PSI (research). Hash prefixes alone leak.
- A public endpoint is an open oracle: robustness measured under attacker limits does not carry over, and semantic-cache hijacking shows the risk. Prefer signed verdicts from named issuers over anonymous cache entries.
- DHTs answer "where is it", not "what is the verdict": slow tails, Sybils, request leakage; IPFS itself added indexers. Keep signed content-addressed records transport-agnostic; serve reads from replicas.
- A verdict is not a pure function of its key. Carry issuer, scope, time, expiry, retraction (atproto `src`, `exp`, `neg`; Community Notes post-versus-media scope).
- Verdict supply is the bottleneck: ~437 active projects, Google dropped ClaimReview snippets, ~400k ClaimReviews in total. Keying creates no verdicts.
- Benchmarks report recall at 10 on queries with an answer; precision at a realistic 99%-negative rate is unmeasured, so show "possible match" until a strict check passes.

## Surprises that contradict the working hypothesis

- The big shared cache is what LLM vendors avoid: Anthropic isolates per workspace, vLLM offers `cache_salt`, and shared caches leaked through timing in seven providers.
- Prefix caching is exact because its key is position-dependent; that same property makes it useless for edited, syndicated news.
- A DHT is not the privacy-friendly choice; a central service behind OHTTP (in Chrome since 2024) beats DHT or Bitswap on query privacy today.
- Lookup by URL is largely unserved; existing tools key on claim text. The event looks like the least reliable unit (GDELT ~55% field accuracy) next to claim retrieval.
- The research agenda is drifting away: CheckThat! 2026 dropped normalization and claim retrieval.
