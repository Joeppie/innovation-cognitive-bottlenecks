# innovation-cognitive-bottlenecks

Five historical cases where a technological innovation produced results faster than
humans could model, understand, or verify them — and the technique stack that applies
the same fixes to software engineering in the age of AI-generated code.

Live site: https://joeppie.github.io/innovation-cognitive-bottlenecks/

Provenance — prompts, procedure, models, hardware, stack, and agentic
instructions behind the article: [PROVENANCE.md](PROVENANCE.md)

## The research questions

These are the questions this repository answers, in the order they were asked:

1. **Five examples of cognitive bottlenecks.** Situations where technological
   innovation created a cognitive bottleneck — results produced at a rate or level
   of complexity that people could not model, understand, or verify as fast as
   before — with 2–3 ways each was addressed.
2. **The software-engineering analogue.** Software engineers are reduced to
   "checking": reviews happen, but between them AI-generated code accumulates,
   architecture drifts, and bugs stay undiscovered or ununderstood. Harvest
   candidate techniques (BDD, mutation testing, and others), and for each one ask:
   - what can be done to reach a more manageable, higher-level understanding that
     keeps engineers in control and able to catch up with AI-made change?
   - how to continue steering the process?
   - what things to monitor, and what to address when they change?
3. **Combinations.** Which combination of techniques can approximate or achieve the
   same kind of solution that the original five cases' fixes delivered?
4. **Presentation.** Per-technique sources, background and concrete examples;
   illustrations where they carry meaning; an article-quality HTML and PDF.

## What is here

| Path | Contents |
| --- | --- |
| `index.html` | The built deliverable (layout B: rail TOC, cards, linked cross-references). Also the GitHub Pages entry point. |
| `se-deliverable.pdf` | The built PDF (weasyprint: running heads, page numbers, bookmarks). |
| `docs/se-deliverable-enriched.md` | Canonical source of the deliverable (the single document the site renders). |
| `docs/cognitive-bottlenecks.md` | The five historical cases, each researched independently. |
| `docs/se-candidates.md` | Phase 1: the 16 candidate techniques with pattern matches and stubs. |
| `docs/se-analysis.md` | Phase 2: per-technique understanding / steering / monitoring. |
| `docs/se-combinations.md` | Phase 3: combinations, the overall stack, failure modes. |
| `docs/se-framework-research.md` | Per-technique framework research: ease/effect ratings and usage statistics (GitHub stars, npm/PyPI/crates.io downloads, recency) collected 2026-12-07; unverifiable vendor figures marked (unverified). |
| `docs/se-glossary-links.md` | Glossary URL map: 67 of 70 entries linked, every URL verified HTTP 200 on 2026-12-07; the three entries without a canonical source are listed in its Notes. |
| `docs/se-adoption-research.md` | Adoption research behind the overview table's "Used by (examples)" column: named adopters per technique with primary-source URLs, every URL curl-verified 200 on 2026-12-07; dropped bot-blocked sources listed in Notes. |
| `docs/figure-plan.md` | Where each figure belongs and why. |
| `figures/` | D2 sources, rendered SVGs, and the two drawing scripts (source artifacts; SVGs are build outputs). |
| `images/` | Photographs and diagrams for the five historical cases, with per-image credits: public domain or CC-licensed via Wikimedia Commons; captions state what is actually in frame. |
| `tooling/build_doc.py` | Markdown → HTML + PDF build (rail TOC, cards, chips, print CSS, weasyprint). |
| `tooling/publish.sh` | Rebuild, commit, push — the update flow. |

## Build

Requires Python with `markdown` and `weasyprint` (a venv works fine):

```bash
uv venv .venv && uv pip install --python .venv/bin/python markdown weasyprint
.venv/bin/python tooling/build_doc.py          # writes index.html and se-deliverable.pdf
```

Optional visual checks used during development: chromium headless screenshots of
`index.html` at desktop and 400px widths, and `pdftoppm` page renders of the PDF.

## Update flow

Edit `docs/se-deliverable-enriched.md` (or the phase documents), then:

```bash
./tooling/publish.sh
```

which rebuilds `index.html` and the PDF, commits, and pushes; GitHub Pages republishes
within a minute.

## Layout notes

Screen: sticky rail table of contents (collapses to a "Contents" row below 760px),
top bar, one card per technique / analysis / combination, chip-numbered headings,
all cross-references are internal hyperlinks. Print/PDF: single column, A4, running
head per section, page numbers, PDF bookmarks from heading levels.