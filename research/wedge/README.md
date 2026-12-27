# Wedge measurement (D75, D86, notes/12)

Share of recycled vs. AI-generated media among published fact-checks, by year.

1. Download the Data Commons ClaimReview feed (CC BY): `https://storage.googleapis.com/datacommons-feeds/claimreview/latest/data.json`. The copy used here was downloaded on 2026-12-21.
2. `python flatten.py data.json rows.jsonl` writes one line per ClaimReview.
3. `python classify.py rows.jsonl` gives the keyword shares by year, for the 12-site panel and for all sites.
4. `python sample.py rows.jsonl > sample.txt` rebuilds the 150-item validation sample (seed 42).
5. `python calibrate.py rows.jsonl` compares the two sets of labels and prints the calibrated shares with their ranges.

**Labels**, in the order of `sample.txt`, both made by an AI (Claude): `hand.txt` from the URL, claim, rating and explanation; `hand-articles.txt` from the full articles, on 2026-12-27. The published figures use the second. An independent rater would be welcome: label the URLs in `sample.txt` without looking at either file first.

`sample.txt` lists only fact-check URLs, not the claim text, because the claims name private people from viral posts. The feed is updated daily, so a later download can give slightly different numbers.
