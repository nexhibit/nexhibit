#!/usr/bin/env python3
"""Build docs/index.html (the public page) from concept.md.

    pip install markdown
    python tools/build_page.py [REPO_URL]

REPO_URL is where the repository will live; file paths in the concept
(`notes/...`, `decisions.md`) become links into it. docs/ can be served
as-is by GitHub Pages ("Deploy from a branch", folder /docs).
"""
import html, re, sys
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent.parent
REPO = (sys.argv[1] if len(sys.argv) > 1 else "https://github.com/nexhibit/nexhibit").rstrip("/")
CLOCK = "https://github.com/nexhibit/factcheck-clock"

src = (ROOT / "concept.md").read_text()
title_line, rest = src.split("\n", 1)
title = title_line.lstrip("# ").strip()

# Link `path` spans that name a file or folder in the repository.
def link_path(m):
    path = m.group(1)
    target = ROOT / path.split("#")[0]
    if target.exists():
        kind = "tree" if target.is_dir() else "blob"
        return f"[`{path}`]({REPO}/{kind}/main/{path})"
    return m.group(0)
rest = re.sub(r"`([A-Za-z0-9_./-]+\.md|[A-Za-z0-9_-]+/(?:[A-Za-z0-9_./-]*)?)`", link_path, rest)
rest = rest.replace("github.com/nexhibit/factcheck-clock", f"[github.com/nexhibit/factcheck-clock]({CLOCK})")

md = markdown.Markdown(extensions=["tables", "toc", "sane_lists"],
                       extension_configs={"toc": {"toc_depth": "2"}})
body = md.convert(rest)
toc = md.toc

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="An open protocol for a tamper-evident record of what can be known about news claims, and of what can't. Before your agent believes a video, it knows where it came from.">
<style>
:root {{
  --bg: #fdfcf9; --fg: #1f1f1d; --muted: #6b6a64; --rule: #e4e1d8;
  --accent: #2f5d50; --code: #f2f0ea; --table-head: #f5f3ee;
}}
@media (prefers-color-scheme: dark) {{
  :root {{ --bg: #161615; --fg: #e8e6e1; --muted: #9c9a93; --rule: #33322f;
          --accent: #8cc2b0; --code: #22211f; --table-head: #1e1d1b; }}
}}
* {{ box-sizing: border-box; }}
html {{ -webkit-text-size-adjust: 100%; }}
body {{ margin: 0; background: var(--bg); color: var(--fg);
       font: 17px/1.6 Charter, "Bitstream Charter", "Iowan Old Style", Georgia, serif; }}
main {{ max-width: 46rem; margin: 0 auto; padding: 3rem 1.25rem 4rem; }}
header {{ border-bottom: 1px solid var(--rule); margin-bottom: 2rem; padding-bottom: 1.5rem; }}
header h1 {{ font-size: 2.4rem; line-height: 1.15; margin: 0 0 .5rem; letter-spacing: -.01em; }}
.lede {{ font-size: 1.25rem; color: var(--muted); margin: 0 0 1rem; font-style: italic; }}
.links {{ font: 15px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif; margin: 0; }}
.links a {{ margin-right: 1rem; }}
nav.toc {{ font: 15px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif;
           border: 1px solid var(--rule); border-radius: 6px; padding: .75rem 1.25rem; margin: 0 0 2.5rem; }}
nav.toc ul {{ margin: .25rem 0; padding-left: 1.1rem; }}
nav.toc > div > ul {{ columns: 2; column-gap: 2rem; }}
@media (max-width: 34rem) {{ nav.toc > div > ul {{ columns: 1; }} }}
h2 {{ font-size: 1.5rem; margin: 2.75rem 0 .75rem; padding-top: .5rem; border-top: 1px solid var(--rule); }}
h3 {{ font-size: 1.15rem; margin: 1.75rem 0 .5rem; }}
a {{ color: var(--accent); text-underline-offset: 2px; }}
blockquote {{ margin: 1.25rem 0; padding: .25rem 0 .25rem 1.25rem; border-left: 3px solid var(--accent); }}
code {{ font: .85em/1.4 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
        background: var(--code); padding: .1em .3em; border-radius: 3px; }}
.table-wrap {{ overflow-x: auto; margin: 1.25rem 0; }}
table {{ border-collapse: collapse; width: 100%; font: 14.5px/1.45 system-ui, -apple-system, "Segoe UI", sans-serif; }}
th, td {{ text-align: left; vertical-align: top; padding: .5rem .6rem; border-bottom: 1px solid var(--rule); }}
th {{ background: var(--table-head); font-weight: 600; }}
hr {{ border: 0; border-top: 1px solid var(--rule); margin: 2rem 0; }}
hr + h2 {{ border-top: 0; margin-top: 0; }}
footer {{ font: 14px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif; color: var(--muted);
          border-top: 1px solid var(--rule); margin-top: 3rem; padding-top: 1rem; }}
</style>
</head>
<body>
<main>
<header>
<h1>{html.escape(title)}</h1>
<p class="lede">Before your agent believes a video, it knows where it came from.</p>
<p class="links"><a href="{REPO}">The full trail on GitHub</a><a href="{CLOCK}">The clock (running)</a><a href="{REPO}/blob/main/decisions.md">All decisions</a></p>
</header>
<nav class="toc" aria-label="Contents">{toc}</nav>
{body}
<footer>
<p>Licensed under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Generated from <a href="{REPO}/blob/main/concept.md">concept.md</a>.</p>
</footer>
</main>
</body>
</html>
"""
page = page.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
(ROOT / "docs").mkdir(exist_ok=True)
(ROOT / "docs" / "index.html").write_text(page)
print(f"docs/index.html written ({len(page) // 1024} KB), links into {REPO}")
