# Wedge measurement (D75, notes/12)

Share of recycled vs. AI-generated media among published fact-checks, by year.

1. Download the Data Commons ClaimReview feed (CC BY): `https://storage.googleapis.com/datacommons-feeds/claimreview/latest/data.json`. The copy used here was downloaded on 2026-12-21.
2. `python flatten.py data.json rows.jsonl` writes one line per ClaimReview.
3. `python classify.py rows.jsonl` gives the keyword shares by year, for the 12-site panel and for all sites.
4. `python sample.py rows.jsonl > sample.txt` rebuilds the 150-item validation sample (seed 42). `hand.txt` holds the hand labels in the same order.
5. Copy `rows.jsonl` into this folder and run `python calibrate.py .`. It prints the confusion matrix and the calibrated shares.

**Second rater.** The 150 labels in `hand.txt` were made by an AI (Claude) from the URL, claim, rating and explanation, not from the full articles. To check them, a person labels 50 of them blind: open `second-rater.html` in a browser (don't look at `hand.txt` first), save the exported lines to a file, and run `python second_rater.py compare <file>`. `python second_rater.py page` rebuilds the page.

`sample.txt` lists only fact-check URLs, not the claim text, because the claims name private people from viral posts. The feed is updated daily, so a later download can give slightly different numbers.
