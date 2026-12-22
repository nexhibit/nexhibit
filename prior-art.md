# Prior art: synthesis (Stage 2)

Full notes, with sources: `notes/prior-art-A.md` (fact-checking and labels), `notes/prior-art-B.md` (keying and lookup), `notes/prior-art-C.md` (incentives and adjudication). Survey date: 2026-10-23.

**Sourcing caveat.** The sandbox blocked most page fetches, so most facts come from search-result summaries. Weak claims are marked UNVERIFIED in the notes. Any number that goes into `concept.md` gets re-checked against its primary source first.

## Matrix
Each row: the precedent, which part of our idea it is closest to, why it wasn't enough, and what to steal (→ thread).

| Precedent | Closest to | Why it wasn't enough | Steal → thread |
|---|---|---|---|
| Grok on X | On-demand check | Recomputed per asker, not stored, shown *after* the post. ~1.67M check requests Feb–Sep 2025 | "Someone asked" as a demand signal → T4, T6 |
| X Community Notes | Plural legitimacy (bridging) | >90% of notes never shown; median ~10 h to first note; keyed to one post | Bridging for contested items; AI draft plus human rating → T4, T5 |
| **Cofacts** (Taiwan) | **Verify once, look up many**, claim-keyed | Volunteer latency; tied to LINE | Open (CC0) database; answers reused on repeat reports, no money needed → T2, T6 |
| **Fact-Check Insights / MediaVault** (added 2026-12-22) | **The clock**; archive of checked media | Pages read mention no tamper-evident history or proof of dates (UNVERIFIED: MediaVault itself not seen); registration needed | A possible ally, not a rival: offer timestamps for their archive → clock |
| **claimreview-data** (added 2026-12-22) | **The clock**: a daily public collection of ClaimReviews | Dated releases, but no independent proof of dates; no image fingerprints described; non-commercial licence | Stamping each release is one extra step; its history starts in 2020 → clock |
| ClaimReview + Google Fact Check API | Shared verdict feed | Claim is a text string, not an identity; Google retired the display in 2025 | Seed corpus (~400k reviews); rating with text plus number → T2, T3 |
| Professional fact-checkers / IFCN | Expert verdicts | Slow (hours to a day per claim), few (~437 projects), platform-funded and shrinking | Accreditation as a verifier layer → T4, T5 |
| NewsGuard (claim catalog API, chatbot) | Machine-facing claim catalog; publisher revenue share | Source-level, proprietary, political target; 50-50 split is a vendor claim | AI firms as paying customers; funder becomes a target → T1, T6 |
| Bluesky labelers | Signed, plural verdicts; reader picks the issuer | Keyed to a post or URI; built for moderation; opt-in | Label envelope: `src`, `val`, `cid`, `neg`, `exp`, `sig` → T3, T5 |
| C2PA | Provenance | Proves origin, not truth; metadata stripped in transit | Signer identity plus trust list → T5 |
| LLM prefix caching | The original intuition | Exact and position-dependent; a KV block is a pure function of its prefix, a verdict isn't; vendors isolate caches | Chained hashes for a hierarchy; TTL; per-trust-domain salt → T2 |
| Semantic caches | Fuzzy hits on paraphrase | 86% hit rate for response hijacking (CacheAttack, 2026); 81–89% attack success (NDSS 2026); no error bound | Never treat a fuzzy hit as authoritative → T2 |
| DHT / IPFS / Nostr | P2P intuition | Answers "who has it", not "what is the verdict"; slow tails, sybils, leaked queries | Signed content-addressed records, transport-agnostic → T5 |
| Safe Browsing / PIR / OHTTP | Read-heavy private lookup | Exact keys; hash-prefix privacy is weak on its own | A local negative filter answers most queries offline; layered privacy → T5 |
| Claim-matching research | Semantic claim key | Measured on recall (0.8–0.96 success@10), not false positives | Two stages: candidate match, then strict check; show "possible match" → T2, T3 |
| UMA / Kleros / Augur | Adjudication with stakes | Captured by big holders; slow; forks take months | Optimistic default plus bonded challenge; proposer whitelist → T4, T6 |
| Prediction markets | Truth as a bet (#10) | Sit *downstream* of verdicts; bettors pressured reporters | Price as a confidence number; publish the resolution rule up front → T3, T6 |
| Content ID / streaming royalties | Royalty on reuse (#2) | Farmed whenever claims were open (bot streams ~$8M, false claims $24M) | Vetted claimants, caps, dispute path → T6 |
| Retro funding / quadratic funding | Pay after impact (#11) | Lobbying, sybils | Score once ground truth arrives → T6 |
| Micropayments (Blendle, Flattr, Coil) | Per-lookup fees | Each per-item payment forces the human to decide whether it's worth it | Bundles for humans; machine payers (x402, Wikimedia Enterprise) → T6 |
| SponsorBlock / DeArrow (added 2026-11-09, from an HN thread) | **Pre-consumption crowd overlay** in a browser extension | YouTube only; segments and titles, not truth claims; volunteer-run | Proof that people install tools that change what they see *before* consuming; open database plus voting → T1, T3 |
| Token news networks (Civil, TruStory) | Token incentives (#7, #9) | All died; token demand needs users first; one funder dominated | Cautionary → T6 |

## What the evidence says about the working hypothesis

**Supported**
- The cost of consuming a fake is real. One exposure raises believability even when the item carries a warning (illusory truth), and corrections reduce but don't erase belief (continued influence). Your core motivation holds.
- Verify-once reuse works where it exists (Cofacts, fact-check archives).
- Signed, plural, expiring verdict formats exist and can be adopted.

**Challenged** (each is a candidate tension for S1)
1. **Before vs. after.** One study found a label after reading worked better than one before (Brashier 2021). It didn't test hiding a story or agents. (T1, T3)
2. **The expensive part is not the computing.** Crowds cost about $0.90 per story, and AI writes about half of visible Community Notes. The scarce part is legitimacy and speed on contested claims. (T4)
3. **Royalty on hits is the structure that gets farmed.** It needs vetted claimants and/or scoring on survival. (T6)
4. **Prefix caching doesn't transfer.** The key has to be two-stage and probably hierarchical. (T2)
5. **P2P is the wrong layer for lookup.** It may still suit replicating signed records, but query privacy is better served by a local filter plus a relay plus PIR (private information retrieval). (T5)
6. **The consumer left before.** Google's ClaimReview display was switched off for low use, so distribution is the weak link. Agents, as machine payers, may be the better first consumer. (T1, Stage 5)
7. **An empty cache reads as "verified".** We need a visible "not checked" state. (T3)
8. **Verdict supply is shrinking.** Keying creates no verdicts. Where do verdicts come from at scale? (T4)

## Questions for S1
- Which of the eight challenges join the tensions list, and which threads do they change?
- Is a fourth thesis candidate needed that combines what survived? A sketch: plural signed attestations (C), dated bets scored later (#10, #11), served privately via a local filter, with agents as the first consumer.
- Which numbers must be verified against primary sources before we lean on them?
