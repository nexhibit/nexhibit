import json, re, sys, collections, urllib.parse
MEDIA = re.compile(r"\b(video|videos|photo|photos|photograph|image|images|picture|pictures|pic|pics|clip|clips|footage|visuals?|screenshot|audio|foto|fotos|imagen|imágenes|vídeo|bild|bilder|vidéo|видео|фото|تصویر|عکس|ویدیو|ویدئو|فیلم|فيديو|صورة|صور|वीडियो|तस्वीर|फोटो|வீடியோ|புகைப்பட\w*|படம்|காணொளி|ভিডিঅ'|ভিডিও|ছবি|వీడియో\w*|ఫోటో\w*|గ్రాఫిక్\w*|ವಿಡಿಯೋ|វីដេអូ|រូបភាព)", re.I)
AI = re.compile(r"(\bai\b|a\.i\.|\bai-generated|artificial[- ]intelligence|deep-?fakes?|deepfake|\bgenerated\b|midjourney|dall-?e|\bsora\b|\bveo\b|\bgrok\b|chatgpt|synthetic|\bki\b|ki-generiert|künstliche[rn]? intelligenz|inteligencia artificial|inteligência artificial|hoš ?masnooi|هوش مصنوعی|ذكاء اصطناعي|एआई|कृत्रिम बुद्धि|செயற்கை நுண்ணறிவு|ఏఐ|కృత్రిమ మేధ|បញ្ញាសិប្បនិម្មិត)", re.I)
RECYCLED = re.compile(r"(\bold\b|unrelated|out[- ]of[- ]context|miscaption\w*|misattribut\w*|\bfrom (19|20)\d\d\b|years? ago|\bnot (from|of|related)\b|another (country|incident|event|state)|different (country|incident|event|place|context)|\bpast\b|older|archive|recycled|falsely (linked|shared|attributed|claimed)|shared as|passed off|alter video|alte[sn]? (video|bild|foto)|aus dem jahr|antigu[oa]s?|antig[oa]s?|fuera de contexto|descontextualizad\w*|ancien\w*|hors contexte|قدیمی|قديم|पुराना|पुरानी|पुराने|பழைய|పాత|পুৰণি|পুরনো|ចាស់)", re.I)
EDITED = re.compile(r"(photoshop\w*|doctored|morphed|edited|digitally (altered|manipulated)|manipulated|altered|cropped|spliced|fabricated (image|photo|screenshot)|fake screenshot|bearbeitet|manipuliert|editad[oa]|fotomontaje|montage|morph|ఎడిట్|எடிட்|মৰ্ফ|ফটোশপ|فتوشاپ|فوتوشاپ|دستکاری)", re.I)
STAGED = re.compile(r"(scripted|staged|dramati[sz]\w*|enacted|skit|reel|actors?\b|inszeniert|actuad[oa]|ஸ்கிரிப்ட்|స్క్రిప్ట్)", re.I)

def text(r):
    slug = urllib.parse.urlparse(r["url"] or "").path.replace("-", " ").replace("_", " ").replace("/", " ")
    return " ".join([slug, r.get("claim") or "", r.get("rating") or "", r.get("expl") or ""])

def label(r):
    t = text(r)
    ai, rec, ed, st, med = (bool(p.search(t)) for p in (AI, RECYCLED, EDITED, STAGED, MEDIA))
    if ai: return "ai"
    if not (med or rec or ed or st): return "text"
    if ed and not rec: return "edited"
    if st: return "staged"
    if rec: return "recycled"
    if ed: return "edited"
    return "media_other"

if __name__ == "__main__":
    rows = [json.loads(l) for l in open(sys.argv[1])]
    by = collections.defaultdict(collections.Counter)
    for r in rows:
        by[r["site"]][r["date"][:4]] += 1
    years = ("2021","2022","2023","2024","2025","2026")
    panel = {s for s, c in by.items() if all(c[y] >= 40 for y in years[:-1])}
    for name, sel in (("PANEL (12 sites)", lambda r: r["site"] in panel), ("ALL SITES", lambda r: True)):
        print(name)
        print(f"{'year':6}{'n':>7}{'media%':>8}{'recyc':>7}{'ai':>6}{'edited':>8}{'staged':>8}{'other':>7}   (shares of media items)")
        for y in years:
            c = collections.Counter(label(r) for r in rows if r["date"][:4] == y and sel(r))
            m = sum(v for k, v in c.items() if k != "text"); n = m + c["text"]
            pct = lambda k: f"{100*c[k]/m:5.1f}" if m else "  -"
            print(f"{y:6}{n:7}{100*m/n:7.1f}%{pct('recycled'):>7}{pct('ai'):>6}{pct('edited'):>8}{pct('staged'):>8}{pct('media_other'):>7}")
