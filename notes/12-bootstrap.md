# 12 Bootstrap: the clock and the wedge measurement (2026-12-20/21)

Solo, unfunded start: the author works alone, in spare time, without funding. Order decided in D73: clock, measurement, publish, then grants and allies.

## 1. The clock (D73, D74)

- Public repository: github.com/nexhibit/factcheck-clock (moved from the author's account on 2026-12-22), with MIT code and CC0 data. `clock/` is the local clone.
- It runs daily on GitHub Actions. It reads fact-checkers' feeds, extracts ClaimReview data (claim, rating, *hashed* links to where the claim appeared), fingerprints the lead image (SHA-256 plus dHash), and writes append-only, hash-chained runs stamped with OpenTimestamps. Redaction is by tombstone, and the stamps stay valid.
- First two runs (2026-12-20): 50 fact-checks. The **first stamp is anchored in Bitcoin, blocks 980967–980972**. Nine feeds are active, and `state/feeds-status.txt` shows their health.
- Lessons: "Re-run" repeats an old commit, while "Run workflow" uses the current one. The first run's limit of 80 pages hid the late feeds. Fact-checkers often leave the "appearance" field empty (12 of 44 claims had it).
- **Fix on 2026-12-22 (D85).** The first scheduled run logged only 1 fact-check: one general news feed delivered 100 links without markup and used up most of the page limit. Now the sources take turns, and the clock also reads the public Data Commons ClaimReview feed (last 30 days). Two runs that day added 227 fact-checks, for a total of 278, and 107 were still waiting. The PolitiFact and Correctiv feeds are off, because no markup was found in them, so seven feeds are active.
- **Anyone can use the ClaimReview tag,** and marketing pages do. The clock now requires a claim and a verdict in words. Two marketing pages were logged before that rule, and they stay in the append-only log.
- **Coverage is lopsided:** most entries from the public feed come from Sri Lanka, India, Iran and the Philippines. Any statistics from this log must allow for that.
- **Not the first daily archive.** Fact-Check Insights and claimreview-data also collect fact-checks daily (`notes/prior-art-B.md` §13). What the clock may add is independent proof of dates and image fingerprints.

## 2. The wedge measurement (B)

**Question.** Among published fact-checks of media (images, video, audio), what share is *recycled*, meaning authentic media in a false context, and what share is *AI-generated*, by year? Kill criterion (review §4): recycled media under about 15% and falling.

**Data.** The Data Commons ClaimReview feed (markup from Google's Fact Check Markup Tool and ClaimReview API; CC BY), downloaded on 2026-12-21. It holds 101,003 fact-checks from 1,319 sites, 2016–2026. The volume falls after 2024 (16,097 in 2024, then 9,008 and 3,275), apparently because publishers stopped using the tool.

**Method** (scripts in `research/wedge/`).
1. **Fixed panel.** The 12 sites with at least 40 fact-checks in every year 2021–2025, so that a change in which publishers use the tool can't fake a trend. The sites: factly.in, youturn.in (Tamil and English), Fact Crescendo (Sri Lanka, Tamil, Cambodia), THIP Media, Vera Files, Factrakers, Factnameh, BR24 Faktenfuchs and FactCheck.org. That is about 4,000–5,500 fact-checks a year.
2. **Keyword classifier** over the URL slug, claim, rating and explanation. The slugs are English even on Tamil or Telugu sites. Classes: recycled, AI, edited, staged, other media, text.
3. **Validation by hand.** I (Claude) labelled a random sample of 150 items: 40 media items each from 2022, 2024 and 2026, plus 30 items the classifier called text. From those labels, a confusion matrix corrects the yearly keyword counts.
   - AI: 6 of 6 correct.
   - Recycled: 84% correct.
   - "Other media": in truth 63% recycled. Misattributed media ("this video is not of X") escapes the keywords.

**Result (calibrated shares of media fact-checks, panel):**

| Year | Recycled | AI-generated | Edited | Staged | Unclear |
|---|---|---|---|---|---|
| 2021 | 71% | 0.5% | 12% | 3% | 14% |
| 2022 | 72% | 0.6% | 11% | 3% | 14% |
| 2023 | 68% | 4% | 9% | 3% | 16% |
| 2024 | 67% | 6% | 10% | 4% | 13% |
| 2025 | 60% | 18% | 6% | 4% | 13% |
| 2026 | 56% | 23% | 6% | 3% | 13% |

The hand sample alone agrees: recycled 80%, 66% and 69%, and AI 0%, 3% and 14%, in 2022, 2024 and 2026 (n of about 36–40 per year, so roughly ±15 points). Media make up 45% of the panel's fact-checks in 2021 and 56% in 2026.

**Triangulation.** These come from search-result summaries only; the pages themselves were blocked, so all are UNVERIFIED.
- AMMeBa (Google, arXiv 2405.11697, 135,838 fact-checks up to November 2023): "context manipulations" remained the majority, and AI content rose sharply from spring 2023.
- BOOM (India): AI was 20.5% of its fact-checks in 2025, 30.7% in January–July 2026 and 39.4% in August–October 2026.
- Aos Fatos (Brazil): 16% AI in 2025, up from 7%.
- An Israel–Hezbollah sample (2026): 86% authentic content used deceptively, 11% AI.

These fit our panel. India-heavy sources show AI rising faster.

**Reading.**
- **The wedge holds.** Recycled media is still the majority of media fact-checks, about 56%, far above the 15% kill line.
- **It is shrinking.** Recycled fell about 5 points a year since 2024, while AI rose about 8 points a year. If that pace continued, which is speculative, AI would match recycled around 2028–2029.
- So the **authentic-capture pivot** (concept §7: stamp signed captures early) is not a someday option. It is the second step, due within about 2–3 years.
- **Free fit:** the clock already stamps fact-checked images. The same log can carry "first seen" stamps of authentic captures.

**Caveats.**
- Fact-checks measure what fact-checkers choose to check, not what circulates.
- The panel is South Asia–heavy: 8 of 12 sites are in India, Sri Lanka or Cambodia. Iran, the Philippines, Germany and the US are present; Africa and Latin America are not.
- The feed covers only publishers using Google's tool.
- There was one labeller, an AI reading mostly slugs, with no second rater.
- AI recall is unknown (2–3 "unclear" items may be AI), so the AI shares are lower bounds.
- 2026 is a partial year, to 2026-12-20.

**Not done (later, if useful):** a second human rater on the 150 items; a non-Asian panel; AMMeBa's own data on Kaggle (needs an account).
