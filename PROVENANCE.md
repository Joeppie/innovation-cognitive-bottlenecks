# Provenance: how this article was generated

This document records, for transparency, the prompts, procedure, models, hardware,
software stack, and agentic instructions behind the published article. Personal
identifiers, internal network addresses, credentials, and absolute home paths are
deliberately excluded.

## The research questions, in the order asked

1. "Give me 5 examples of situations where technological innovation created a
   cognitive bottleneck where it was difficult for people to model/understand and
   verify the results being produced at a higher rate than previously, and 2-3 ways
   for each in which this was addressed; list the 5 examples, but don't fully
   elaborate, let a sub-agent handle that."
2. "I wanted subagents so they'd work INDEPENDENTLY and not cross-contaminate.
   throw away your result and try again." (After this, one subagent per historical
   case, run with no shared context.)
3. "Using this document as input; the problem software engineers have is that they
   are just 'checking' and unable to properly take into account reviews, code
   changes, and architecture drift ... Start a sub-agent and collect different
   ideas people have (e.g. BDD), mutation tests, and other things; make a list of
   potential candidates. Then start a sub-agent, with both documents as input and
   write, for each individual element: 1: what can be done to come to a more
   manageable and 'higher level' understanding for software engineers to keep them
   in control and able to catch up with the software changes made by AI systems?
   2: how to continue steering this process? 3: what things to monitor and address
   if they change? Then, finally, start another sub-agent and see what combination
   of techniques can approximate/achieve the same kind of solutions that the
   original scope of 5 issues promised."
4. "Make a single deliverable document. Management summary on top, produce that
   after making the document."
5. "Cite sources for each of the techniques and elements and provide short
   background + illustrations, compile an HTML and a PDF out of it ... Take a pass
   first, and identify where images should be added, and then in a second pass
   (subagent?) add in images where they should exist. Also ... in the management
   summary, add (hyperlinked) references to the low-hanging fruit/conclusion."
6. "The HTML is lacking proper formatting for what should be internal hyperlinks,
   also, wtf is 'Candidate 13'?" (Led to: every cross-reference a named internal
   hyperlink.)
7. "The overall HTML layout is rather lacking and hard to read ... Check how a
   better document could be created." (Led to: three layout mockups presented for
   choice; layout B — navigable docs — selected.)
8. "The bold text feels and looks like it should have been subparagraphs?" (Led to:
   the five bold blocks per technique converted from folded bullets to standalone
   sub-paragraphs.)
9. "I want it on a github io page ... place it into a new github repo ... and host
   it through joeppie github account as a github pages."
10. "It would be helpful to have a nice table for their characteristics in how easy
    to implement they are, and their effect, and a short summary of WHAT it is ...
    name actual frameworks that have relevant/recent activity and score well in
    google search/usage statistics ... Appendix — Glossary should also have links to
    actually visitable sites."

## Procedure

1. **Five historical cases.** A first single-agent run produced all five sections
   from one prompt; the user rejected it as cross-contaminated and it was thrown
   away. Redone as five subagents, one case each, identical self-contained prompts
   with no shared context; each wrote its own file; the main session assembled them
   verbatim (verified: stripping the assembled figures reproduces the phase files
   byte-for-byte; heading counts unchanged).
2. **Consolidation.** The three phase documents were folded into one deliverable;
   the management summary was written only after the body existed, then placed on
   top.
3. **Software-engineering analogue.** Three sequential subagents: candidate
   harvest (16 techniques with pattern matches and stubs); per-technique analysis
   (understanding / steering / monitoring); combinations, overall stack, failure
   modes.
4. **Enrichment and figures.** One subagent added per-technique background,
   concrete examples, sources, and a glossary (diff-verified: zero altered lines).
   The main session wrote the figure plan; a second subagent drew 11 figures
   (D2 sources + native SVG), audited them, and inserted them at the planned
   anchors.
5. **Readability passes.** Internal cross-references converted to named internal
   hyperlinks (verified: zero dead targets; click-tested in headless chromium);
   list-structure bugs fixed (python-markdown folds lists that follow prose
   without a blank line); bold blocks converted to sub-paragraphs. Later, every
   bare domain, URL and DOI in the sources and prose (97 tokens on 37 lines) was
   converted to a hyperlink, each target verified reachable by curl the same day;
   two broken paths were replaced (GitHub Copilot code-review docs moved to
   /concepts/agents/code-review; gitscm.com → git-scm.com). Bot-blocked targets
   (IEEE 202, ACM/crates.io/Medium 403 to curl) were kept: the URLs are canonical
   and resolve in a browser.
6. **Layout.** Three mockups presented for choice; layout B implemented as a
   parameterized build script (rail TOC from document headings, cards, chips,
   screen/print CSS).
7. **Verification loop** (after every change): chromium headless screenshots at
   desktop and 400px widths; puppeteer overflow probes (scrollWidth == clientWidth)
   and click tests; pdftoppm page renders of the PDF looked at; PDF bookmarks
   counted programmatically (pypdf); SVG audits (xmllint + scene-drawing audit
   scripts) before figure insertion.
8. **Publication.** Git repository under the joeppie account; GitHub Pages from
   `main` at `/`; `tooling/publish.sh` rebuilds, commits, pushes.
9. **Overview, frameworks, glossary links.** An overview table (what it is / ease /
   effect / link) was added at the top of Part II, and a "Named frameworks and
   tooling" paragraph inside each technique section. The framework statistics were
   collected 2026-12-07 by a research subagent via the authenticated GitHub API,
   the npm registry, PyPI and crates.io; closed-core products carry qualitative
   recency evidence marked (unverified), and no figure was invented
   (`docs/se-framework-research.md`). Glossary entries were linked to reference
   sites, every URL verified HTTP 200 by curl the same day (67 of 70 entries;
   Drift, Ephemeral environment and Round-trip property have no canonical source
   and were left unlinked — `docs/se-glossary-links.md`).
10. **Questions and method section.** At the owner's request, a "How this
    document was made" section was added high in the document (right after the
    management summary): what the document explores, the phase-by-phase approach
    including the discarded contaminated first run, and an explicit
    scope-and-limits note separating sourced claims from extrapolation. The
    questions the owner asked are recorded in the list above; the owner removed
    the quoted-question subsection and the presentation-requests paragraph from
    the published section afterwards. The owner asked for this section under
    discarded contaminated first run, and an explicit scope-and-limits note
    separating sourced claims from extrapolation. The owner asked for this under
    a plain name: "methodology" or whatever makes best sense, "because thats a
    bad word".
11. **Adoption column.** At the owner's request, the overview table gained a
    "Used by (examples)" column: named organizations per technique linking to the
    adopter's own blog, repo, or docs (two vendor case-study links are marked as
    such in the cell). Research in `docs/se-adoption-research.md`; every URL
    curl-verified 200 on 2026-12-07, bot-blocked sources dropped rather than
    shipped unverified.
12. **Foreword.** At the owner's request, a foreword was added as the opening
    section: humans as the fixed bottleneck; the Valley Falls 1853 railway
    collision and the 1960 Staten Island air collision — both anecdotes taken
    from the sourced cases in Part I, none invented; the conclusion that in
    neither case was the bottleneck eliminated but addressed, that a similar
    approach is inevitable for AI-generated change, and that this document
    explores what the techniques might be.
13. **Images and example artifacts.** At the owner's request, photographs were
    added for the five historical cases from Wikimedia Commons under public-domain
    or Creative-Commons licenses (credits in each caption; captions corrected to
    describe what is actually in frame after checking the Commons file
    descriptions), and a short "Example artifact" block was added to each of the
    16 technique sections (scenario, ADR, ArchUnit rule, mutation report, property
    test, Pact contract, review summary, triage rules, commit trailers, journey
    test, observability queries, flag config, audit finding, cleanup diff, TLA+
    theorem — all written for this document). No image of the Valley Falls
    collision itself exists on Commons; an era engraving stands in, stated as such
    in the caption. The images live in `images/` at the repository root; every
    caption names its author, license, and Commons origin.
14. **Image swaps, flowchart, durable links.** (Owner-directed, 2026-12-07.)
    The Valley Falls era engraving (item 13) was replaced by the actual 1853 wreck
    image (Providence & Worcester Railroad, L. Wright; public domain via Wikimedia
    Commons, the image Wikipedia's Valley Falls article uses), shown at 480px; the
    Staten Island case now shows the crash-site photograph (FAA, dated 1960-12-16)
    via the public-domain Commons copy of the same photograph, because Picryl and
    loc.gov bot-block this machine; the ENIAC image was also reduced. Every caption
    now states what is in frame, when, by whom, and under which license, including
    the owner-supplied attribution for the Fornebu radar photograph (Leif Krohn
    Ørnelund, 2 June 1967). The old Figure 9 (stack-summary wall of text) was
    replaced by a hand-built clickable SVG flowchart (five stages; chips link to
    their sections; failure-evidence feedback path into intake; ★ minimal five)
    plus a per-element ease table; the freed number 9 was reused. Every external
    citation was given a durable link: first as glued "[arch]" Wayback text
    markers, then, at the owner's request, replaced by a separate styled badge —
    the Internet Archive favicon linking to the Wayback capture, hidden in print.
    Three citations gained DOIs resolved via Crossref; 18 homepage-only publisher
    links were redirected to the article actually cited on their line. A
    Save-Page-Now sweep over the 189 unique external URLs the document references
    was triggered the same day; the per-URL log ships in `docs/wayback-saves.log`
    and failures are retried via their resolved targets. Six citations resolve to
    publisher pages that resist anonymous saves: the two IEEE targets captured with
    real content, the Elsevier target captured as a thin redirect stub, and the
    three ACM targets captured empty because the publisher answered the crawler;
    the per-citation capture state is recorded in the log, not hidden.
15. **What now section.** (Owner-directed, 2026-12-07.) A closing section,
    "What now — Implementing the stack in your own repository", was added between
    Part IV and the glossary: adoption in pipeline order with a PR walkthrough;
    the standing-up performed by AI agents under the checker-independence invariant
    one level up (propose/approve only, calibration against ground truth, versioned
    and reviewed artifacts); the brownfield warn-to-block ramp; the honest degraded
    backstop where flag infrastructure is absent; distribution of the standard as a
    pinned, reviewed, owned artifact with reviewed cross-repository feedback; and
    explicit bounds (the auto-merge lane unchanged per candidate 9, no effort
    estimates). The owner's framing: leverage AI to implement the techniques, do
    not hide from them. The material was mined by a subagent from the owner's
    separate "AI-assisted code review" chat session; the owner directed that it be
    folded into the document rather than shipped as a standalone report or a new
    numbered candidate. The mining report ships in `docs/workflow-suggestions.md`;
    it discloses that the mining agent read the document in full except the Part I
    case narratives and the detail sections for candidates 5–7 and 11–12.

## Model and inference

- All content generation ran on a **local** inference engine (basalt), no cloud LLM
  API. Session model id `basalt-current`; served alias `qwen3.8-flash-next-unsloth-ud-q4_k_xl`;
  per-slot context 500,000 tokens; engine service name "basalt".
- Every subagent ran on the same model. Web search and web fetch were used for
  source verification; the websearch integration was down during the first two
  phases, so sources were gathered by direct fetch.

## Hardware

- Single-GPU workstation: NVIDIA GeForce RTX 5090 (32,607 MiB), local engine with
  2 batch slots (main session + 2 concurrent subagents by user instruction).

## Software stack

- CachyOS Linux; OpenCode agent harness; OpenChamber app for chat, file panel, and
  browser-panel attempts.
- Build: python-markdown 3.x; weasyprint 70 (PDF: running heads, page numbers,
  bookmarks); chromium 157 headless (screenshots, raster checks); puppeteer-core
  (overflow probes, click tests); D2 0.10.1 and the scene-drawing skill's SVG audit
  scripts; pdftoppm/pypdf for PDF checks.
- Publication: git, GitHub CLI, GitHub Pages.

## Agentic instructions used

- OpenCode `AGENTS.md` core rules: slot budget (main + concurrent subagents),
  background-by-default for shell work, scoped searches only, blast-radius stated
  before state-changing commands, plain literal wording, and the integrity rule:
  verify the claimed signal, not a proxy — report what a check does not measure.
- Skills loaded: `basalt-server` (live slot/context state before sizing subagents),
  `scene-drawing` (diagram toolchain and SVG passes discipline), `verify-web-work`
  (serve, look, check, fix, re-check loop).
- Subagent protocol: fresh context per agent; identical self-contained prompts
  differing only in topic; independence enforced to prevent cross-contamination;
  diff- and heading-count integrity checks after every in-place edit.

## Honesty notes

- The first five-case run was discarded for contamination, per the user.
- One tasking prompt carried a wrong attribution hint (EARS notation); the
  enrichment agent verified the correct origin (Mavin, Wilkinson, Harwood & Novak,
  RE '09) and cited that instead.
- The browser panel could not be driven from the web client, so visual verification
  used headless chromium screenshots and page renders instead; this is stated in
  the working notes, not hidden.
- This repository's published commits contain the author's personal email address
  in commit metadata; that exposure was surfaced to the owner before any history
  rewrite was considered, and the owner chose to keep the email as-is.