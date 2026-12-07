#!/usr/bin/env python3
"""Build the deliverable HTML + PDF from the enriched markdown source.

Paths default relative to the repository root; override with --src/--html/--pdf.
"""

import argparse
import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).resolve().parents[1]

ap = argparse.ArgumentParser()
ap.add_argument("--src", default=str(ROOT / "docs" / "se-deliverable-enriched.md"))
ap.add_argument("--html", default=str(ROOT / "index.html"))
ap.add_argument("--pdf", default=str(ROOT / "se-deliverable.pdf"))
ARGS = ap.parse_args()

text = open(ARGS.src, encoding="utf-8").read()
body = markdown.markdown(text, extensions=["tables", "fenced_code", "attr_list", "toc"])

# tables get a horizontal scroll wrapper so narrow screens do not overflow
body = body.replace("<table>", '<div class="table-scroll"><table>').replace(
    "</table>", "</table></div>"
)

# numbered chip inside candidate/analysis/combination headings
body = re.sub(
    r'(<h3 id="[^"]+"[^>]*>)\s*(\d+)\.\s+', r'\1<span class="chip">\2</span> ', body
)

# wrap every h3-led section (candidates, analyses, combinations) in a card
body = re.sub(
    r'(<h3 id="[^"]+"[^>]*>.*?)(?=<h[23] id=|</body>)',
    lambda m: '<div class="card">' + m.group(1) + "</div>",
    body,
    flags=re.S,
)


# separate styled badge after every external citation: the Internet Archive
# favicon linking to the Wayback capture, instead of glued "[arch]" text
def arch_badge(m):
    href, inner = m.group(1), m.group(2)
    if href.startswith("https://web.archive.org/"):
        return m.group(0)
    if "github.com/Joeppie/" in href or "joeppie.github.io" in href:
        return m.group(0)
    return (
        m.group(0)
        + '<a class="arch" href="https://web.archive.org/web/2026/'
        + href
        + '" aria-label="Archived copy at the Internet Archive" title="Archived copy at the Internet Archive"><img src="images/wayback-icon.png" alt="" width="16" height="16"></a>'
    )


body = re.sub(
    r'<a href="(https?://[^"]+)"[^>]*>(.*?)</a>', arch_badge, body, flags=re.S
)

# rail TOC from the document's own headings
heads = [
    (int(m.group(1)), m.group(2), re.sub(r"<[^>]+>", "", m.group(3)))
    for m in re.finditer(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>', body, flags=re.S)
]
rail = ['<details class="rail"><summary>Contents</summary>']
current = None
for lvl, hid, htext in heads:
    htext = htext.replace("​", "").strip()
    if lvl == 2:
        if current:
            rail.append("</div>")
        rail.append(f'<a class="lvl1" href="#{hid}">{htext}</a><div class="subs">')
        current = hid
    else:
        rail.append(f'<a class="lvl2" href="#{hid}">{htext}</a>')
rail.append("</div></details>")
rail = "\n".join(rail)

title = re.search(r"<h1[^>]*>(.*?)</h1>", body, flags=re.S).group(1)
nfig = body.count("<figure>")
topbar = (
    f'<div class="topbar"><h1>{title}</h1>'
    f'<div class="meta">16 techniques · {nfig} figures · 70 glossary entries · December 2026</div></div>'
)

CSS = """
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { margin:0; font-family:'DejaVu Sans', system-ui, sans-serif; font-size:15px; line-height:1.6; color:#1a1a1a; background:#fff; overflow-wrap:break-word; }
a { color:#0b5cad; text-decoration:none; }
a:hover { text-decoration:underline; }
h1 { font-size:1.35rem; margin:0 0 .2rem; }
h2 { font-size:1.3rem; margin:1.8rem 0 .7rem; color:#102a43; border-bottom:2px solid #102a43; padding-bottom:.25rem; }
h3 { font-size:1.05rem; margin:.2rem 0 .6rem; color:#102a43; }
p { margin:.7em 0; }
ul, ol { margin:.5em 0 .9em; padding-left:1.4em; }
li { margin:.25em 0; }
code { font-family:'DejaVu Sans Mono', monospace; font-size:.85em; background:#eef1f4; padding:.05em .35em; border-radius:3px; overflow-wrap:anywhere; }
strong { color:#111; }
.card p > strong:first-child { color:#102a43; }
figure { background:#fff; border:1px solid #d8dee4; border-radius:6px; padding:.8rem; margin:1.2rem 0; break-inside:avoid; }
figure img { display:block; max-width:100%; height:auto; margin:0 auto; }
a.arch { margin-left:.3em; text-decoration:none; opacity:.7; }
a.arch:hover { opacity:1; }
a.arch img { width:16px; height:16px; vertical-align:-2px; border:0; }
figcaption { font-size:.8rem; color:#555; margin-top:.5rem; }
table { border-collapse:collapse; width:100%; font-size:.92em; }
th, td { border:1px solid #ccc; padding:.35rem .5rem; text-align:left; }
th { background:#eef1f4; }
blockquote { margin:1em 0; padding:.4em 1em; border-left:3px solid #102a43; background:#f6f8fa; color:#333; }
blockquote p { margin:.5em 0; }
@media screen {
  .layout { display:flex; gap:1.5rem; max-width:82rem; margin:0 auto; padding:1rem; align-items:flex-start; }
  main > h1:first-of-type { display:none; }
  .rail { flex:0 0 235px; position:sticky; top:1rem; max-height:calc(100vh - 2rem); overflow:auto;
          font-size:.8rem; border-right:1px solid #e2e2e2; padding-right:.9rem; }
  .rail a { display:block; color:#444; margin:.18em 0; }
  .rail summary { font-weight:700; color:#102a43; cursor:pointer; margin:.2em 0 .4em; }
  .rail a.lvl1 { font-weight:700; color:#102a43; margin-top:.7em; }
  .rail .subs a.lvl2 { margin-left:.8em; font-size:.95em; }
  main { flex:1; min-width:0; max-width:58rem; }
  .topbar { background:#102a43; color:#fff; padding:.8rem 1rem; border-radius:8px; margin-bottom:1.2rem; }
  .topbar h1 { color:#fff; }
  .topbar .meta { font-size:.75rem; color:#bcd; }
  .card { border:1px solid #d8dee4; border-radius:8px; padding:1rem 1.2rem; margin:1.2rem 0; background:#fbfcfd; }
  .chip { display:inline-block; min-width:1.6em; text-align:center; background:#102a43; color:#fff;
          border-radius:999px; font-size:.75em; padding:.15em .55em; margin-right:.5em; }
  .table-scroll { overflow-x:auto; }
  .table-scroll table { min-width:40rem; }
}
@media screen and (max-width: 760px) {
  .layout { display:block; }
  .rail { position:static; max-height:none; border-right:none; border-bottom:1px solid #ddd; padding:0 0 .8rem; margin-bottom:1rem; }
}
@media print {
  body { font-size:10.5pt; line-height:1.5; }
  .layout { display:block; padding:0; max-width:none; }
  .rail, .topbar { display:none; }
  main { max-width:none; }
  .card { border:1px solid #888; border-radius:4px; padding:.6rem .8rem; margin:.8rem 0; background:#fff; break-inside:auto; }
  .chip { display:inline-block; min-width:1.4em; text-align:center; background:#102a43; color:#fff; border-radius:999px; font-size:.75em; padding:.1em .5em; margin-right:.4em; }
  a { color:#111; }
  a.arch { display:none; }
  h2 { break-after:avoid; }
  h3 { break-after:avoid; }
}
@page {
  size: A4; margin: 16mm 14mm 18mm 14mm;
  @bottom-center { content: counter(page) " / " counter(pages); font-size:8pt; color:#666; font-family:'DejaVu Sans', sans-serif; }
  @top-left { content: string(parttitle); font-size:8pt; color:#666; font-family:'DejaVu Sans', sans-serif; }
}
h2 { string-set: parttitle content(); bookmark-level:1; }
h3 { bookmark-level:2; }
"""

RAILSYNC = (
    "<script>(function(){var d=document.querySelector('details.rail');"
    "function s(){d.open=window.innerWidth>760;}"
    "addEventListener('resize',s);s();})();</script>"
)

html = (
    f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
{CSS}
</style>
</head>
<body>
<div class="layout">
{rail}
<main>
{topbar}
{body}
</main>
</div>
</body>
</html>
"""
    + RAILSYNC
)
open(ARGS.html, "w", encoding="utf-8").write(html)
print("html bytes:", len(html))

from weasyprint import HTML

HTML(string=html, base_url=str(ROOT)).write_pdf(ARGS.pdf)
print("pdf written:", ARGS.pdf)
