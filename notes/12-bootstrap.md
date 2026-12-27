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
3. **Validation.** I (Claude) labelled a random sample of 150 items: 40 media items each from 2022, 2024 and 2026, plus 30 items the classifier called text. From those labels, a confusion matrix corrects the yearly keyword counts.
   - First pass (2026-12-21): from the URL, claim, rating and explanation only (`hand.txt`).
   - **Second pass (2026-12-27): from the articles themselves** (`hand-articles.txt`), without consulting the first labels, though they had been visible earlier in the same session, so this was not a strictly blind test. Two articles were not available. The two passes agree on 82% (kappa 0.70). One label (item 065) was corrected after the comparison, from the article's own text.
   - Keyword label against the second pass: AI 5 of 6 correct, recycled 57 of 63 (90%). "Other media" is recycled in 27 of 38 cases, because misattributed media ("this video is not of X") escapes the keywords. 4 of the 30 "text" items were about media.

**Result (shares of media fact-checks, panel; 90% range in brackets):**

| Year | Recycled | AI-generated | Edited | Staged | Other |
|---|---|---|---|---|---|
| 2021 | 75% (66–84) | 1% (0–3) | 18% (9–27) | 4% | 2% |
| 2022 | 76% (67–84) | 1% (0–3) | 17% (9–26) | 3% | 2% |
| 2023 | 74% (65–82) | 4% (2–6) | 16% (9–25) | 3% | 3% |
| 2024 | 72% (65–80) | 5% (3–7) | 16% (8–23) | 4% | 2% |
| 2025 | 67% (60–75) | 14% (10–18) | 12% (6–17) | 4% | 2% |
| 2026 | 64% (56–72) | 18% (12–23) | 12% (7–19) | 3% | 2% |

From 2021 to 2026, recycled fell by 11 points (5 to 17) and AI rose by 17 (10 to 21). The ranges cover the chance in drawing the sample, not mistakes in the labels. Media make up about 50% of the panel's fact-checks in 2021 and 59% in 2026.

**Correction (D86).** The first published version said recycled 71% → 56% and AI 0.5% → "at least 23%". The AI figure was too high, and "at least" was wrong: the first pass counted all six AI keyword hits as AI, but one article was mainly about old videos, and small numbers like these need a range. The recycled figure was too low, because many "unclear" items turned out to be recycled once the article was read.

**Triangulation.** These come from search-result summaries only; the pages themselves were blocked, so all are UNVERIFIED.
- AMMeBa (Google, arXiv 2405.11697, 135,838 fact-checks up to November 2023): "context manipulations" remained the majority, and AI content rose sharply from spring 2023.
- BOOM (India): AI was 20.5% of its fact-checks in 2025, 30.7% in January–July 2026 and 39.4% in August–October 2026.
- Aos Fatos (Brazil): 16% AI in 2025, up from 7%.
- An Israel–Hezbollah sample (2026): 86% authentic content used deceptively, 11% AI.

These fit our panel. India-heavy sources show AI rising faster.

**Reading.**
- **The wedge holds.** Recycled media is still the majority of media fact-checks, about 64%, far above the 15% kill line.
- **It is shrinking.** Since 2024, recycled fell about 4 points a year, while AI rose about 6 points a year. If that pace continued, which is speculative, AI would match recycled around 2030–2031.
- So the **authentic-capture pivot** (concept §7: stamp signed captures early) is not a someday option. It is the second step, due within about 3–5 years.
- **Free fit:** the clock already stamps fact-checked images. The same log can carry "first seen" stamps of authentic captures.

**Caveats.**
- Fact-checks measure what fact-checkers choose to check, not what circulates.
- The panel is South Asia–heavy: 8 of 12 sites are in India, Sri Lanka or Cambodia. Iran, the Philippines, Germany and the US are present; Africa and Latin America are not.
- The feed covers only publishers using Google's tool.
- Both passes were made by the same AI. The second read the articles, but it is not an independent check. Many articles are in Tamil, Telugu, Sinhala, Persian or Kannada.
- Some labels are judgement calls: a film scene, a game or a simulation passed off as real counts as recycled; a clip that mixes old and AI videos counts by its larger part.
- Only 6 AI items are in the sample, so the AI share rests on few cases.
- 2026 is a partial year, to 2026-12-20.

**Not done (later, if useful):** an independent human rater on the 150 items; a non-Asian panel; AMMeBa's own data on Kaggle (needs an account).

## 3. Allies: first messages (2026-12-27)

Drafted with Claude, sent by the author.

| To | How | Question | Answer |
|---|---|---|---|
| GADMO / TU Dortmund (German-Austrian fact-checking network) | Direct message, in German | Do the recycled and AI shares fit what they see in German-language fact-checks? Would someone label the sample independently? | Open |
| Fact-Check Insights / MediaVault (Full Fact and Maldita.es) | Email | Do the archives already keep tamper-evident proof of dates? If not, would it be useful? | Open |
| claimreview-data (Martino Mensio) | [Public issue #5](https://github.com/MartinoMensio/claimreview-data/issues/5) | Would timestamps on the daily releases be welcome, as a pull request? | Open |
