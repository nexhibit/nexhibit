import json, sys, collections, urllib.parse
d = json.load(open(sys.argv[1]))
out = open(sys.argv[2], "w")
n = 0
for el in d["dataFeedElement"]:
    for it in (el.get("item") or []) if isinstance(el.get("item"), list) else [el.get("item")]:
        if not isinstance(it, dict): continue
        if it.get("@type") != "ClaimReview": continue
        rr = it.get("reviewRating") or {}
        ir = it.get("itemReviewed") or {}
        au = it.get("author") or {}
        row = {"url": it.get("url"), "date": (it.get("datePublished") or "")[:10],
               "claim": it.get("claimReviewed"), "rating": rr.get("alternateName"),
               "expl": rr.get("ratingExplanation"), "pub": au.get("name") if isinstance(au, dict) else None,
               "site": urllib.parse.urlparse(it.get("url") or "").netloc,
               "lang": it.get("inLanguage"), "n_app": len(ir.get("appearance") or []) if isinstance(ir.get("appearance"), list) else (1 if ir.get("appearance") else 0)}
        out.write(json.dumps(row, ensure_ascii=False) + "\n"); n += 1
print(n, "claim reviews")
