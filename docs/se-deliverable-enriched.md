# Keeping software engineers in control of AI-generated change

Candidates, analysis, and combinations for the review bottleneck created by AI-generated code.

## Foreword

Humans are the bottleneck, but the work does not stop. Change has to keep flowing,
and the people who can judge it are a fixed number. When the rate of change
outruns the rate at which humans can understand and verify it, the result is not
faster software but ununderstood software: drift, latent bugs, decisions no one
holds in mind.

This has happened before. In August 1853 two trains met head-on at Valley Falls
because the conductors' watches were set to different local times; fourteen people
died. Nobody was slow or careless in the old sense — the new timetable linked
towns whose solar times no human could hold and convert reliably at speed. The
fix was not faster clock-readers: one standard time fixed by agreement,
distributed automatically by telegraph signal, and written into law so no local
deviation could erode it.

The sky met the same limit a century later. Jets and radar densified and
quickened traffic while controllers identified each blip by radio and tracked it
by hand-moving paper strips — they could not move fast enough by hand. In 1960 a
collision over Staten Island killed 134 people, and an FAA task force reported the
following year that controllers were already at capacity. The fix again was not
faster controllers: consolidation under a single authority, aircraft
transponders auto-reporting identity and altitude, computerized flight-data
displays replacing the strips, and separation reduced to explicit mechanical
rules a machine enforces. Air traffic today keeps its density with humans
supervising exceptions rather than tracking every object by hand.

In both cases the bottleneck was not eliminated. Humans still decide the
standard, review the exceptions, and own the consequences. What changed is the
machinery around them: output shrank to the form a human works with, verification
moved into automated independent processes, and the standard was fixed centrally
and codified so that compliance does not depend on a human judging every
instance.

Working with AI-generated code is the same shape of problem, probably worse:
larger combinatorics, higher output rate, and behavior observable mainly through
tests and telemetry rather than direct inspection. The same approach is
inevitable — not because it is fashionable, but because it is what worked when
the gap first appeared. This document explores what those techniques might be:
the [candidate techniques](#part-ii-candidate-techniques) matched to the
historical fixes, the [per-technique analysis](#part-iii-per-technique-analysis)
of understanding, steering, and monitoring, and the [combinations and the
overall stack](#part-iv-combinations-and-the-overall-stack) that approximate the
scope the original fixes promised.

## Management summary

**Problem.** AI systems now change code faster than human engineers can model, understand, or verify it. Reviews still happen, but between them code accumulates, architecture drifts, and bugs stay undiscovered or ununderstood. This is the same cognitive bottleneck that hit railways in the nineteenth century, weather prediction in the 1950s, air traffic control in the jet age, quantitative finance before 2008, and deep learning from 2012 — probably worse: higher output rates, a combinatorial domain, and system behavior observable only through tests and telemetry.

**What this document contains.** [Part II](#part-ii-candidate-techniques) lists sixteen candidate techniques harvested from current practice (2024–2026), each matched to one of the eight solution patterns the five historical cases used. [Part III](#part-iii-per-technique-analysis) analyzes every candidate against three questions: what higher-level understanding it gives engineers and when they see it, how to keep steering it, and what to monitor — with healthy versus degraded states and the action each change should trigger. [Part IV](#part-iv-combinations-and-the-overall-stack) maps combinations of candidates onto what each historical fix actually delivered, states what each combination still does not deliver, assembles one pipeline-ordered stack, and names the failure modes that would silently defeat it.

**Key findings.**

- The historical fixes never made humans faster. They shrank output to human scale, moved verification into automated independent processes, and codified standards centrally so local deviation cannot erode them. The same moves apply here.
- The single most important invariant: the checker must not collapse into the producer. When AI writes the code, the tests, and the reviews, every automated verdict is itself a model with an error rate. Each stage's verdict must be calibrated against ground truth independent of the producing agent — reviewer false-positive rates tracked against human outcomes, auditors benchmarked on golden repositories, mutation scores checking the suite the agent wrote — or the stack degrades into self-attestation, the software form of risk management becoming risk justification.
- A minimal viable stack exists: five candidates — spec constitution, conformance rules, AI review with semantic summaries, risk-based triage, canary delivery — expanded in tiers toward the full sixteen ([Part IV §6 — "Minimal viable version from zero"](#6-the-overall-stack)). Each deferred candidate only pays on top of working gates.

**Recommended first steps.** Adopt the [minimal five](#6-the-overall-stack); wire failure evidence from every stage back into the specs, the rule list, the reviewer's configuration, and the triage scores; and watch the [three named failure modes](#7-failure-modes) — Goodharted metrics, alert fatigue, stale specs — whose earliest signals are specified per technique in Part III. Honest limit: no combination proves absence of bugs; every green gate must be paired with a measured checker error rate, never with trust.

## How this document was made

This document maps five historical cases — situations where a technological
innovation produced results faster than people could model, understand, or verify
them — onto a stack of software-engineering techniques for the same problem in
its current form: AI-generated code accumulating faster than human review can
absorb it. It explores what the original cases' fixes actually did, which current
techniques reproduce that effect in software engineering, how easy each is to
adopt, and which combinations approximate the scope the original solutions
promised.

### The approach

- **Five historical cases:** a first single-agent run was discarded because the
  five sections cross-contaminated; redone as five subagents, one case each,
  identical self-contained prompts with no shared context (owner instruction:
  independent, no cross-contamination).
- **Candidate harvest:** one subagent collected current practice and research
  ideas (BDD, mutation testing, property-based testing, contract testing, AI
  review, progressive delivery, formal methods, …) into 16 candidates, each with
  a pattern match against the five cases' fixes and a stub extrapolation.
- **Per-technique analysis:** one subagent, both documents as input, answered the
  three questions per technique — understanding, steering, monitoring.
- **Combinations:** one subagent mapped technique combinations onto the five
  cases' solution scopes, plus the overall stack and its failure modes.
- **Enrichment and figures:** per-technique background, concrete examples,
  sources and a glossary added by one agent; a figure plan written first, then
  the figures drawn and inserted by another.
- **Verification:** every in-place edit diff-checked; internal links
  dead-target-checked and click-tested; layout checked by headless-browser
  screenshots at desktop and phone widths; PDF page renders and bookmarks
  inspected; external reference URLs checked reachable.
- **Inference:** all generation ran on a local model on local hardware; no cloud
  LLM API. Web sources were fetched directly for verification.

### Scope and limits

- The technique entries are stubs and extrapolations from the five cases'
  patterns, not evaluated solutions; each entry marks what is sourced and what is
  extrapolation.
- Usage statistics for the named frameworks were collected on 2026-12-07 and
  move; closed-core products carry qualitative recency evidence marked
  (unverified).
- The historical cases are retellings from the published sources cited per case,
  not re-derivations.

## Part I — The problem and the historical pattern

**Problem statement.** AI systems now write and change code faster than human engineers can model, understand, or verify it. Engineers are reduced to checking: pull-request reviews happen, but between reviews changes accumulate, architecture drifts, and bugs stay undiscovered or ununderstood. The domain is combinatorial (any change can interact with any other), output rates are far higher than in the five historical cases, and system behavior is observable mainly through tests and telemetry rather than direct inspection. This is the same cognitive drift as railway time, numerical weather prediction, jet-age ATC, pre-2008 risk models, and deep-learning black boxes — probably worse.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 460" width="100%" style="max-width:100%;height:auto" role="img" aria-label="Production-versus-verification gap: AI output rate rises steeply while human checking capacity stays flat; the shaded gap is drift — unreviewed changes, architecture drift, undiscovered bugs."><title>The production-vs-verification gap</title>
<g id="f1-frame">
<line x1="70.0" y1="370.0" x2="690.0" y2="370.0" fill="none" stroke="#94a3b8" stroke-width="1.5"/>
<line x1="70.0" y1="40.0" x2="70.0" y2="370.0" fill="none" stroke="#94a3b8" stroke-width="1.5"/>
<text x="380.0" y="394" text-anchor="middle" font-size="12.5" fill="#374151" font-family="system-ui, sans-serif">Time</text>
<text x="24" y="205.0" text-anchor="middle" font-size="11.5" fill="#64748b" font-family="system-ui, sans-serif" transform="rotate(-90 24 205.0)">Code changes per unit time</text>
</g>
<g id="f1-gap"><path d="M 412.40 256.42 C 417.03 254.22 430.91 247.83 440.16 243.19 C 449.41 238.55 458.67 233.69 467.92 228.60 C 477.17 223.51 486.43 218.19 495.68 212.63 C 504.93 207.07 514.19 201.28 523.44 195.24 C 532.69 189.21 541.95 182.94 551.20 176.42 C 560.45 169.90 569.71 163.14 578.96 156.12 C 588.21 149.11 597.47 141.85 606.72 134.34 C 615.97 126.82 625.23 119.06 634.48 111.04 C 643.73 103.01 652.99 94.74 662.24 86.20 C 671.49 77.66 685.37 64.20 690.00 59.80 L 690.00 244.60 C 685.37 244.80 671.49 245.39 662.24 245.78 C 652.99 246.18 643.73 246.57 634.48 246.96 C 625.23 247.36 615.97 247.75 606.72 248.15 C 597.47 248.54 588.21 248.93 578.96 249.33 C 569.71 249.72 560.45 250.12 551.20 250.51 C 541.95 250.90 532.69 251.30 523.44 251.69 C 514.19 252.09 504.93 252.48 495.68 252.87 C 486.43 253.27 477.17 253.66 467.92 254.06 C 458.67 254.45 449.41 254.84 440.16 255.24 C 430.91 255.63 417.03 256.22 412.40 256.42 Z" fill="#b45309" fill-opacity="0.14" stroke="none"/></g>
<g id="f1-curves" fill="none" stroke-linecap="round">
<path d="M 70.00 271.00 C 77.38 270.69 99.52 269.74 114.29 269.11 C 129.05 268.49 143.81 267.86 158.57 267.23 C 173.33 266.60 188.10 265.97 202.86 265.34 C 217.62 264.71 232.38 264.09 247.14 263.46 C 261.90 262.83 276.67 262.20 291.43 261.57 C 306.19 260.94 320.95 260.31 335.71 259.69 C 350.48 259.06 365.24 258.43 380.00 257.80 C 394.76 257.17 409.52 256.54 424.29 255.91 C 439.05 255.29 453.81 254.66 468.57 254.03 C 483.33 253.40 498.10 252.77 512.86 252.14 C 527.62 251.51 542.38 250.89 557.14 250.26 C 571.90 249.63 586.67 249.00 601.43 248.37 C 616.19 247.74 630.95 247.11 645.71 246.49 C 660.48 245.86 682.62 244.91 690.00 244.60" stroke="#1e40af" stroke-width="2" stroke-dasharray="7 5"/>
<path d="M 70.00 323.80 C 77.38 323.70 99.52 323.69 114.29 323.19 C 129.05 322.69 143.81 321.97 158.57 320.79 C 173.33 319.62 188.10 318.13 202.86 316.16 C 217.62 314.20 232.38 311.85 247.14 309.00 C 261.90 306.15 276.67 302.88 291.43 299.07 C 306.19 295.27 320.95 291.01 335.71 286.19 C 350.48 281.38 365.24 276.07 380.00 270.19 C 394.76 264.31 409.52 257.91 424.29 250.92 C 439.05 243.93 453.81 236.39 468.57 228.24 C 483.33 220.10 498.10 211.38 512.86 202.04 C 527.62 192.70 542.38 182.77 557.14 172.20 C 571.90 161.62 586.67 150.44 601.43 138.61 C 616.19 126.77 630.95 114.31 645.71 101.17 C 660.48 88.04 682.62 66.70 690.00 59.80" stroke="#111827" stroke-width="2.5"/>
</g>
<g id="f1-annotations" font-family="system-ui, sans-serif">
<text x="688" y="49.80" text-anchor="end" font-size="12.5" font-weight="bold" fill="#111827">AI output rate</text>
<text x="688" y="262.60" text-anchor="end" font-size="12.5" fill="#1e40af">Human checking capacity</text>
<text x="575.60" y="192.56" text-anchor="middle" font-size="12.5" font-weight="bold" fill="#92400e">drift:</text>
<text x="575.60" y="207.56" text-anchor="middle" font-size="11.5" fill="#92400e">unreviewed changes ·</text>
<text x="575.60" y="221.56" text-anchor="middle" font-size="11.5" fill="#92400e">architecture drift ·</text>
<text x="575.60" y="235.56" text-anchor="middle" font-size="11.5" fill="#92400e">undiscovered bugs</text>
</g>
</svg>
<figcaption><strong>Figure 1.</strong> The production-vs-verification gap: AI output rate rises steeply while human checking capacity stays flat; the shaded gap is drift — unreviewed changes, architecture drift, undiscovered bugs.</figcaption>
</figure>

### The five cases in brief

1. **Railways (nineteenth century).** Timetables linked many towns, each keeping its own local solar time; no passenger, stationmaster, or guard could hold and convert a dozen times reliably — in August 1853 two trains met head-on at Valley Falls because the conductors' watches were set to different times, killing fourteen. The fix: one standard fixed by agreement (the Railway Clearing House decreeing GMT in 1847; five US hourly zones adopted 18 November 1883), distributed automatically by telegraph time signals, and codified in law (1880, 1918).
    <figure>
    <img src="images/railway-era.jpg" alt="Mid-nineteenth-century engraving of the Britannia tubular bridge railway">
    <figcaption><strong>Scene and era.</strong> Mid-nineteenth-century railway: the Britannia tubular bridge, engraving by W. H. Lizars, public domain, via Wikimedia Commons. No image of the Valley Falls collision itself is known on Commons; this sets the scene in which local solar times met at speed.</figcaption>
    </figure>
2. **Numerical weather prediction (1950s–1980s).** The ENIAC's 1950 forecasts took about 24 hours of machine time each — the team could just keep pace with the weather — and later reanalysis found persistence (no forecast at all) beat them in three of four cases. Raw gridpoint output was unusable at station scale. The fix: Model Output Statistics translating grid values into the elements forecasters deliver (1972), probabilistic ensembles (Epstein 1969, Leith 1974), and objective verification scores checked continuously against observations.
    <figure>
    <img src="images/eniac.jpg" alt="Two engineers programming the ENIAC computer in a room full of cabinets">
    <figcaption><strong>The machine that could not keep pace with the weather.</strong> Programming ENIAC at the Ballistic Research Laboratory, public domain, via Wikimedia Commons. The 1950 forecasting team could keep pace at roughly 24 machine-hours per forecast; later reanalysis found persistence beat them in three of four cases.</figcaption>
    </figure>
3. **Jet-age air traffic control (1950s–1970s).** Jets and radar densified and quickened the sky while controllers identified each blip by radio and tracked it by hand-moving paper strips; the 1960 Staten Island collision (134 dead) showed the new limit, and an FAA task force reported controllers already at capacity in 1961. The fix: FAA consolidation (1958), transponders auto-reporting identity and altitude (adopted circa 1961), computerized displays (ARTS, 1966–1970), and separation reduced to explicit mechanical rules.
    <figure>
    <img src="images/atc-collision.jpg" alt="Photograph documenting the 1960 Staten Island mid-air collision">
    <figcaption><strong>The 1960 Staten Island collision.</strong> Photograph: Stabbur's Master, CC BY-SA 2.0, via Wikimedia Commons. Controllers tracked blips by radio and hand-moved paper strips; they could not move fast enough by hand.</figcaption>
    </figure>
    <figure>
    <img src="images/atc-radar.jpg" alt="Radar surveillance equipment and display">
    <figcaption><strong>How the sky is kept safe now.</strong> Radar surveillance, photo: Leif Ørnelund, CC BY-SA 3.0, via Wikimedia Commons. Automated self-reporting, computerized displays, and mechanical separation rules let humans supervise exceptions instead of tracking every object.</figcaption>
    </figure>
4. **Quantitative risk models before 2008.** VaR systems and the Gaussian copula priced CDO tranches from one unobservable correlation parameter; model output grew faster than anyone could check it, and Moody's rated nearly 45,000 mortgage-related securities triple-A between 2000 and 2007 — 83% of its 2006 triple-A ratings were later downgraded. The fix: common regulator-designed stress scenarios (SCAP 2009, stressed VaR), a complete model inventory with independent validation and "effective challenge" (SR 11-7, 2011), and a simple model-independent backstop (the Basel III leverage ratio).
    <figure>
    <img src="images/gaussian-copula.png" alt="Plot of the Gaussian copula density">
    <figcaption><strong>The single parameter everything leaned on.</strong> The Gaussian copula density used to price CDO tranches from one unobservable correlation parameter. Plot: Matteo Zandi, CC BY-SA 3.0, via Wikimedia Commons.</figcaption>
    </figure>
5. **Deep learning's black boxes (2012–present).** Networks outperformed hand-built methods while their internal logic outgrew human tracing — AlphaGo's move 37 against Lee Sedol was "an emergent phenomenon from the training… out of our hands," and individual neurons carry no distinct meaning. The fix: post-hoc explanation tools (LIME 2016, SHAP 2017), behavioral testing and adversarial probing in place of inspection, mechanistic interpretability of the few structures where behavior is decided, and documentation standards making checkable claims (Model Cards).
    <figure>
    <img src="images/alphago-board.jpg" alt="Go board position from the 2016 AlphaGo versus Lee Sedol match">
    <figcaption><strong>A board from the match where the logic outgrew tracing.</strong> Board position from the 2016 AlphaGo–Lee Sedol match (Game 4 per the Commons file); diagram: Wesalius, CC BY-SA 4.0, via Wikimedia Commons. Move 37, in Game 2, was the moment described as "out of our hands".</figcaption>
    </figure>

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 470" width="100%" style="max-width:100%;height:auto" role="img" aria-label="Timeline from the 1840s to the 2020s with five stops: railways, numerical weather prediction, jet-age air traffic control, quantitative risk models, and deep-learning black boxes; each stop lists its trigger event and its fix."><title>Five cases on a timeline, 1840s–2020s</title>
<g id="f2-axis">
<line x1="30.0" y1="250.0" x2="682" y2="250.0" fill="none" stroke="#1f2937" stroke-width="1.8"/>
<polygon points="682,245.5 691,250 682,254.5" fill="#1f2937" stroke="none"/>
<text x="32.0" y="272" font-size="12" fill="#64748b" font-family="system-ui, sans-serif">1840s</text>
<text x="688" y="272" text-anchor="end" font-size="12" fill="#64748b" font-family="system-ui, sans-serif">2020s</text>
</g>
<g id="f2-ticks">
<line x1="75.64" y1="243" x2="75.64" y2="257" fill="none" stroke="#1f2937" stroke-width="1.5"/>
<circle cx="75.64" cy="250.0" r="3.5" fill="#1f2937" stroke="none"/>
<line x1="416.17" y1="243" x2="416.17" y2="257" fill="none" stroke="#1f2937" stroke-width="1.5"/>
<circle cx="416.17" cy="250.0" r="3.5" fill="#1f2937" stroke="none"/>
<line x1="451.28" y1="243" x2="451.28" y2="257" fill="none" stroke="#1f2937" stroke-width="1.5"/>
<circle cx="451.28" cy="250.0" r="3.5" fill="#1f2937" stroke="none"/>
<line x1="619.79" y1="243" x2="619.79" y2="257" fill="none" stroke="#1f2937" stroke-width="1.5"/>
<circle cx="619.79" cy="250.0" r="3.5" fill="#1f2937" stroke="none"/>
<line x1="633.83" y1="243" x2="633.83" y2="257" fill="none" stroke="#1f2937" stroke-width="1.5"/>
<circle cx="633.83" cy="250.0" r="3.5" fill="#1f2937" stroke="none"/>
</g>
<g id="f2-leaders">
<line x1="75.64" y1="243.00" x2="116.00" y2="198.00" fill="none" stroke="#94a3b8" stroke-width="1"/>
<line x1="416.17" y1="257.00" x2="410.00" y2="302.00" fill="none" stroke="#94a3b8" stroke-width="1"/>
<line x1="451.28" y1="243.00" x2="430.00" y2="198.00" fill="none" stroke="#94a3b8" stroke-width="1"/>
<line x1="619.79" y1="257.00" x2="600.00" y2="302.00" fill="none" stroke="#94a3b8" stroke-width="1"/>
<line x1="633.83" y1="243.00" x2="608.00" y2="198.00" fill="none" stroke="#94a3b8" stroke-width="1"/>
</g>
<g id="f2-cards" font-family="system-ui, sans-serif">
<rect x="34.00" y="89.00" width="164" height="109.00" rx="8" fill="#ffffff" stroke="#374151" stroke-width="1.2"/>
<text x="42.00" y="108.50" font-size="12" font-weight="bold" fill="#111827">Railways (19th century)</text>
<text x="42.00" y="124.50" font-size="10" fill="#374151">Valley Falls, 1853 —</text>
<text x="42.00" y="137.00" font-size="10" fill="#374151">head-on collision; watches</text>
<text x="42.00" y="149.50" font-size="10" fill="#374151">on different local times</text>
<text x="42.00" y="165.00" font-size="10" fill="#1e40af">Fix: GMT 1847/1883 ·</text>
<text x="42.00" y="177.50" font-size="10" fill="#1e40af">telegraph time signals ·</text>
<text x="42.00" y="190.00" font-size="10" fill="#1e40af">codified in law</text>
<rect x="328.00" y="302.00" width="164" height="123.00" rx="8" fill="#ffffff" stroke="#374151" stroke-width="1.2"/>
<text x="336.00" y="321.50" font-size="12" font-weight="bold" fill="#111827">Numerical weather</text>
<text x="336.00" y="335.50" font-size="12" font-weight="bold" fill="#111827">prediction (1950s–80s)</text>
<text x="336.00" y="351.50" font-size="10" fill="#374151">ENIAC 1950 forecasts:</text>
<text x="336.00" y="364.00" font-size="10" fill="#374151">~24 h machine time each;</text>
<text x="336.00" y="376.50" font-size="10" fill="#374151">persistence beat them</text>
<text x="336.00" y="392.00" font-size="10" fill="#1e40af">Fix: MOS 1972 ·</text>
<text x="336.00" y="404.50" font-size="10" fill="#1e40af">ensembles · continuous</text>
<text x="336.00" y="417.00" font-size="10" fill="#1e40af">verification scores</text>
<rect x="348.00" y="75.00" width="164" height="123.00" rx="8" fill="#ffffff" stroke="#374151" stroke-width="1.2"/>
<text x="356.00" y="94.50" font-size="12" font-weight="bold" fill="#111827">Jet-age air traffic</text>
<text x="356.00" y="108.50" font-size="12" font-weight="bold" fill="#111827">control (1950s–70s)</text>
<text x="356.00" y="124.50" font-size="10" fill="#374151">Staten Island, 1960 —</text>
<text x="356.00" y="137.00" font-size="10" fill="#374151">134 dead; controllers at</text>
<text x="356.00" y="149.50" font-size="10" fill="#374151">capacity by 1961</text>
<text x="356.00" y="165.00" font-size="10" fill="#1e40af">Fix: transponders ·</text>
<text x="356.00" y="177.50" font-size="10" fill="#1e40af">ARTS displays · mechanical</text>
<text x="356.00" y="190.00" font-size="10" fill="#1e40af">separation rules</text>
<rect x="518.00" y="302.00" width="164" height="123.00" rx="8" fill="#ffffff" stroke="#374151" stroke-width="1.2"/>
<text x="526.00" y="321.50" font-size="12" font-weight="bold" fill="#111827">Quantitative risk</text>
<text x="526.00" y="335.50" font-size="12" font-weight="bold" fill="#111827">models (pre-2008)</text>
<text x="526.00" y="351.50" font-size="10" fill="#374151">2006–09 crisis — 83% of</text>
<text x="526.00" y="364.00" font-size="10" fill="#374151">Moody's 2006 triple-A</text>
<text x="526.00" y="376.50" font-size="10" fill="#374151">ratings later downgraded</text>
<text x="526.00" y="392.00" font-size="10" fill="#1e40af">Fix: SCAP / stressed VaR ·</text>
<text x="526.00" y="404.50" font-size="10" fill="#1e40af">SR 11-7 inventory ·</text>
<text x="526.00" y="417.00" font-size="10" fill="#1e40af">leverage backstop</text>
<rect x="526.00" y="75.00" width="164" height="123.00" rx="8" fill="#ffffff" stroke="#374151" stroke-width="1.2"/>
<text x="534.00" y="94.50" font-size="12" font-weight="bold" fill="#111827">Deep-learning black</text>
<text x="534.00" y="108.50" font-size="12" font-weight="bold" fill="#111827">boxes (2012–present)</text>
<text x="534.00" y="124.50" font-size="10" fill="#374151">ImageNet era, 2012 —</text>
<text x="534.00" y="137.00" font-size="10" fill="#374151">internal logic outgrew</text>
<text x="534.00" y="149.50" font-size="10" fill="#374151">human tracing</text>
<text x="534.00" y="165.00" font-size="10" fill="#1e40af">Fix: LIME / SHAP ·</text>
<text x="534.00" y="177.50" font-size="10" fill="#1e40af">behavioral testing ·</text>
<text x="534.00" y="190.00" font-size="10" fill="#1e40af">model cards</text>
</g>
<g id="f2-takeaway" font-family="system-ui, sans-serif" font-style="italic">
<text x="360.0" y="444" text-anchor="middle" font-size="11.5" fill="#374151">The fixes never made humans faster — they shrank output to human scale,</text>
<text x="360.0" y="459" text-anchor="middle" font-size="11.5" fill="#374151">moved verification into automated independent processes, and codified standards centrally.</text>
</g>
</svg>
<figcaption><strong>Figure 2.</strong> Timeline 1840s–2020s: five cases, each with its trigger event and fix keyword. The fixes never made humans faster — they shrank output, automated verification, and codified standards centrally.</figcaption>
</figure>

The five fixes never made humans faster. They share eight recurring patterns:

### Solution patterns from the five cases

The patterns below are cited as P1–P8 in Parts II–IV.

1. **Shrink output to human scale.** Convert raw machine output into the form a human actually works with, so checking does not require holding the raw form in mind. Cases: Model Output Statistics translating gridpoint data into surface-weather elements (weather), computerized flight-data displays replacing hand-moved strips (ATC), LIME/SHAP explaining one prediction locally (deep learning).
2. **Move verification into automated, independent processes.** Replace manual conversion and identification steps with automatic ones that run continuously and independently of the producer. Cases: telegraph time signals replacing manual clock conversion (railway), transponders auto-reporting aircraft identity/altitude (ATC), SR 11-7's required independent model validation and "effective challenge" (finance).
3. **Institutional standards, fixed centrally and codified.** A central body fixes one standard across independent parties and writes it into rules or law so local deviation cannot erode it. Cases: Railway Clearing House decreeing GMT and the 1880 Statutes (Definition of Time) Act (railway), the Federal Aviation Act creating the FAA and unifying airspace control (ATC), SR 11-7 requiring a complete inventory of every model (finance), Model Cards as a documentation standard (deep learning).
4. **Continuous scoring against reality.** Score machine output continuously against observed outcomes or adverse scenarios, not once at adoption. Cases: objective verification scores such as the S1 index checked against observations (weather), the 2009 SCAP common adverse scenario and stressed VaR (finance).
5. **Behavioral testing instead of inspection.** When internal logic cannot be traced by humans, verify outputs by testing behavior across many cases. Case: deep learning — with no way to inspect why an output occurred, checking shifted to behavioral testing (adversarial examples, eval suites).
6. **Represent uncertainty instead of a single unverifiable number.** Give a measure of spread so output can be checked against a distribution of futures rather than one future. Case: probabilistic ensembles from perturbed initial states (Epstein 1969, Leith 1974) and probability-of-precipitation guidance (weather).
7. **Simple backstops independent of the model being checked.** A hard limit that does not rely on the model at all, protecting against model error and measurement error. Case: Basel III's non-risk-based leverage ratio (finance).
8. **Explicit mechanical rules replacing case-by-case judgment.** Encode constraints as rules a machine can enforce, so compliance does not depend on a human judging each instance. Cases: separation standards reduced to 3–5 miles enforced by automated displays (ATC), legal codification of a single time (railway).
## [Part II](#part-ii-candidate-techniques) — Candidate techniques

Sixteen candidates harvested from current practice and the patterns above. Each carries its pattern match (P1–P8) and a stub for application to the AI-code bottleneck.

<!-- overview-table -->
Quick overview before the detail: what each technique is, how easy it is to
implement, and what it catches or prevents. The technique name links to its full
section.

| Technique | What it is | Ease | Effect | Used by (examples) |
| --- | --- | --- | --- | --- |
| [1 · Executable specifications](#1-executable-specifications-bdd-acceptance-criteria-with-requirement-traceability) | Acceptance criteria as executable GIVEN-WHEN-THEN scenarios, with requirement IDs tying scenarios, tests and commits together. | Medium | Blocks behavior changes no human reviewed as scenarios; untraced requirements and spec-vs-code drift fail at merge. | [Cabify](https://tech.cabify.com/blog/engineering/acceptance-testing-go-services-using-aceptadora) · [Endjin](https://endjin.com/blog/2022/09/gherkin-executable-specifications-bdd-data-and-analytics) |
| [2 · Spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl) | A structured spec (requirements, design, tasks) plus constitution, written before code and kept as the source of truth. | Medium | Catches agents building the wrong thing or drifting from agreed intent; intent stays reviewable at human scale. | [AWS · Kiro](https://kiro.dev/docs/) · [GitHub · spec-kit](https://github.com/github/spec-kit) |
| [3 · ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base) | A decision record per architectural choice plus a repo-local docs/ knowledge base; AGENTS.md as table of contents. | High | Decisions and debt become an inventory agents and new hires can read; silent re-litigation stops. | [OpenAI · harness post](https://openai.com/index/harness-engineering/) |
| [4 · Conformance tooling](#4-architecture-conformance-tooling-and-static-analysis) | Architecture tests, linters and SAST on every PR; violations are build failures, not review comments. | Medium | Layering and boundary violations are caught at commit time instead of months later. | [CADDi](https://caddi.tech/2025/04/16/093000) · [FINOS Waltz](https://waltz.finos.org/blog/waltz/dev/2019/01/20/arch-unit.html) |
| [5 · Mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests) | Inject faults into code; a mutation-score threshold on changed code gates the merge; survivors become fix seeds. | Medium | Blocks tests that pass but prove nothing; "tests pass" becomes a checkable number. | [Atlassian](https://www.atlassian.com/blog/atlassian-engineering/rovo-dev-cli-and-mutation-testing-to-write-better-tests) · [Sentry](https://blog.sentry.io/mutation-testing-js-sdks) |
| [6 · Property-based testing](#6-property-based-testing-at-boundaries) | Invariants stated once; the framework generates hundreds of random inputs and shrinks any counterexample. | Medium | Edge-case defects in parsers, serializers and state machines fail loudly at the boundary. | [Anthropic](https://red.anthropic.com/2026/property-based-testing) · [Hetzner](https://www.hetzner.com/blog/cloud-api-backend-rewrite-and-property-based-testing/) · [Row Zero](https://rowzero.com/blog/property-based-testing) |
| [7 · Contract testing](#7-consumer-driven-contract-testing) | Consumers declare the interactions they expect; the provider pipeline replays those contracts. | Medium | An agent "improving" one side of an API cannot silently break a consumer in another PR. | [eBay](https://innovation.ebayinc.com/tech/engineering/api-evolution-with-confidence-a-case-study-of-contract-testing-adoption-at-ebay) · [GOV.UK Pay](https://technology.blog.gov.uk/2019/01/29/lessons-learnt-using-contract-testing-in-gov-uk-pay) |
| [8 · AI review + agent loops](#8-ai-assisted-code-review-with-agent-to-agent-loops) | An AI reviewer first-passes every PR with a semantic summary; authoring agents iterate; humans see escalations. | High | Thousand-line diffs shrink to what human attention holds; the reviewer's own error rate is tracked. | [Cloudflare](https://blog.cloudflare.com/ai-code-review/) · [Swiggy (case study)](https://www.coderabbit.ai/case-studies/how-coderabbit-is-helping-swiggy-ship-faster) · [trivago (case study)](https://www.coderabbit.ai/case-studies/trivago-raises-the-floor-for-code-review-with-coderabbit) |
| [9 · Risk-based triage](#9-risk-based-pr-triage-and-human-attention-routing) | PRs scored by risk and business impact; attention routed by score; auto-merge only in the low-risk lane. | Medium | The queue is ordered by where failure would be worst; misroutes become a visible rate. | [TradersPost](https://blog.traderspost.io/article/risk-proportional-review-for-ai-agents) |
| [10 · Provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes) | Commit trailers (author kind, tool, model) plus SLSA/in-toto attestations and an AI bill of materials. | Medium | AI authorship becomes auditable; policy tiers and incident-to-model joins become possible. | [Red Hat](https://developers.redhat.com/articles/2025/05/15/how-we-use-software-provenance-red-hat) · [Datadog](https://www.datadoghq.com/blog/engineering/software-supply-chain-policy-enforcement/) · [AdaCore](https://www.adacore.com/blog/adacore-software-supply-chain-security-evolution) |
| [11 · Golden journeys](#11-goldenrepresentative-test-suites-and-agentic-regression-journeys) | Curated representative user journeys run on every path-touching change, with recordings and logs as evidence. | Medium | User-visible regressions are caught with evidence bundles, not unit-level green checks. | [mabl](https://www.mabl.com/blog/why-our-pr-gate-has-17-tests) · [Apollo](https://netlify.apollo.io/tech-blog/how-we-enabled-reliable-testing-and-iteration-for-apollos-ai-assistant) |
| [12 · Ephemeral runtime](#12-per-change-ephemeral-runtime-with-agent-queryable-observability) | A bootable per-change application instance with queryable logs, metrics and traces for verifying agents. | Low | Verification observes what the change did instead of inferring it from code. | [Vercel · preview deployments](https://vercel.com/docs/deployments/preview-deployments) |
| [13 · Progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes) | Flags, shadow and canary stages with automated rollback; fault injection against high-churn modules. | Medium | Wrong behavior assumptions surface at small traffic exposure, not during incidents. | [Netflix · Chaos Monkey](https://github.com/Netflix/chaosmonkey) · [Google · SRE book](https://sre.google/sre-book/release-engineering/) |
| [14 · Audit agents](#14-continuous-autonomous-audit-agents) | An always-on agent scans merges against the threat model; sandbox-validated findings reach humans. | Medium | Confirmed exploits, not speculative warnings, land in the inbox. | [OpenAI · Aardvark](https://openai.com/index/introducing-aardvark/) · [openai/codex-security](https://github.com/openai/codex-security) |
| [15 · Cleanup agents](#15-garbage-collection-agents-and-golden-principle-enforcement) | Standing scan-and-fix agents open small diff-capped fix-up PRs that auto-merge on green checks. | Medium | Entropy is controlled daily instead of in a weekly manual ritual. | [OpenAI · harness post](https://openai.com/index/harness-engineering/) |
| [16 · Formal methods](#16-formal-methods-for-critical-invariants-tla-alloy) | The few catastrophic invariants specified as mathematical models and exhaustively model-checked. | Low | Design-level counterexamples are found before implementation exists. | [AWS · S3](https://aws.amazon.com/blogs/storage/how-automated-reasoning-helps-us-innovate-at-s3-scale) · [MongoDB](https://www.mongodb.com/company/blog/engineering/conformance-checking-at-mongodb-testing-our-code-matches-our-tla-specs) · [Microsoft](https://commandline.microsoft.com/agentic-software-engineering-large-scale-code-migration-language-modernization-spec-driven-development/) |

Ease scale: high = easiest to adopt, low = hardest, rated for a team already using
AI coding agents (setup effort plus process change). Usage figures cited in the
sections below were collected 2026-12-07 from GitHub (gh api), the npm registry,
PyPI and [crates.io](https://crates.io); closed-core products carry qualitative recency evidence
instead of numbers, marked (unverified).

### 1. Executable specifications (BDD acceptance criteria with requirement traceability)
Behavior is written as GIVEN-WHEN-THEN scenarios that are both human-readable and executed as tests; each scenario cites a requirement ID, so requirements, specs, tests, and commits form a traceability matrix.

**Pattern match:** P1 (humans review the scenario, not the code) + P2 (CI executes the spec automatically on every change) + P8 (the spec is a mechanical rule the change must satisfy).

**Stub/extrapolation:** Require every AI-generated change to add or modify acceptance scenarios in the repo's spec directory before its code is merged, and run those scenarios in CI on every PR. Human review time goes to the scenario diff; the code diff is checked by conformance tooling instead of by reading. Number requirements (Kiro-style 1.1, 1.2) and require tasks, tests, and commits to cite them, so any change can be traced to the requirement it claims to satisfy.

**Background.** Behavior-driven development (BDD) was introduced by Dan North around 2003 as an alternative to test-driven development and described in his 2006 article "Introducing BDD"; the GIVEN-WHEN-THEN scenario template (Given = initial context, When = event, Then = expected outcome) was developed with Chris Matts and Liz Keogh around 2004 so acceptance criteria could be written in business language. Tool families in the JBehave, RSpec, and Cucumber line execute these scenarios as tests; in .NET the tool is SpecFlow (2009–2024; end-of-life December 31, 2024, community fork Reqnroll) — a BDD test-execution tool, not to be confused with the spec-driven-development tools spec-kit, Kiro, and Tessl of [technique 2 — spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl). Before AI-generated code, the practice solved the problem of requirements living only in people's heads and tests being written only by programmers: scenarios became shared, executable acceptance criteria that non-programmers could review, and requirement IDs tied each scenario to the requirement it implements, forming the traceability matrix. A related sentence-level notation is EARS (Easy Approach to Requirements Syntax; Mavin et al., 2009), which constrains each requirement to templates such as "WHEN <event> THE SYSTEM SHALL <response>"; Kiro's acceptance criteria use it.

**Concrete example.** An agent changes invoice proration and must add a scenario citing requirement REQ-114 to `specs/requirements/invoice-proration.md`: "Scenario: prorated refund within the grace period — GIVEN a subscription inside its 14-day grace period WHEN the user cancels THEN ensure the refund is prorated to the cancellation day." The commit message cites REQ-114 as well, and CI executes the scenario on every PR. On pass, the merge proceeds and the human reviewer reads only the scenario diff; on fail, the PR is blocked and the failing scenario is shown. A behavior change without a scenario edit or requirement ID is rejected by the traceability gate before any human review.

**Example artifact.**

`
`
`
g
h
e
r
k
i
n


S
c
e
n
a
r
i
o
:
 
p
r
o
r
a
t
e
d
 
r
e
f
u
n
d
 
w
i
t
h
i
n
 
t
h
e
 
g
r
a
c
e
 
p
e
r
i
o
d


 
 
G
i
v
e
n
 
a
 
s
u
b
s
c
r
i
p
t
i
o
n
 
i
n
s
i
d
e
 
i
t
s
 
1
4
-
d
a
y
 
g
r
a
c
e
 
p
e
r
i
o
d


 
 
W
h
e
n
 
t
h
e
 
u
s
e
r
 
c
a
n
c
e
l
s


 
 
T
h
e
n
 
e
n
s
u
r
e
 
t
h
e
 
r
e
f
u
n
d
 
i
s
 
p
r
o
r
a
t
e
d
 
t
o
 
t
h
e
 
c
a
n
c
e
l
l
a
t
i
o
n
 
d
a
y


 
 
#
 
r
e
q
u
i
r
e
m
e
n
t
 
R
E
Q
-
1
1
4
;
 
c
i
t
e
d
 
b
y
 
t
e
s
t
 
T
-
2
0
7
 
a
n
d
 
c
o
m
m
i
t
 
9
a
b
1
2
e
f


`
`
`

**Named frameworks and tooling.** The reference Gherkin runners: [cucumber-js](https://github.com/cucumber/cucumber-js) (≈5.4k GitHub stars, last push 2026-12-06; ≈10.9M npm downloads in the month to 2026-12-06) and [cucumber-jvm](https://github.com/cucumber/cucumber-jvm) (≈2.8k stars, push 2026-12-03); [pytest-bdd](https://pypi.org/project/pytest-bdd/) (≈4.2M PyPI downloads/month) for Python; for .NET, [Reqnroll](https://github.com/reqnroll/Reqnroll) (≈800 stars, push 2026-11-05) continues SpecFlow after Tricentis declared SpecFlow end-of-life on 2024-12-31.

**Sources.** Dan North, "Introducing BDD," [dannorth.net/blog/introducing-bdd/](https://dannorth.net/blog/introducing-bdd/), 20 September 2006 (first appeared in Better Software magazine, March 2006). Cucumber, "History of BDD," [cucumber.io/docs/bdd/history/](https://cucumber.io/docs/bdd/history/) (accessed 2026); Agile Alliance glossary entry "BDD," [agilealliance.org/glossary/bdd/](https://agilealliance.org/glossary/bdd/). Alistair Mavin, Philip Wilkinson, Adrian Harwood, Mark Novak, "Easy Approach to Requirements Syntax (EARS)," RE '09 (IEEE, 2009), pp. 317–322, doi:[10.1109/RE.2009.9](https://doi.org/10.1109/RE.2009.9). Kiro docs, "Feature Specs," [kiro.dev/docs/specs/feature-specs/](https://kiro.dev/docs/specs/feature-specs/) (EARS-format acceptance criteria; accessed 2026).

<figure>
<svg xmlns="http://www.w3.org/2000/svg" data-d2-version="v0.10.1" preserveAspectRatio="xMinYMin meet" viewBox="0 0 656 1293" id="f3" width="100%" style="max-width:100%;height:auto" role="img" aria-label="Traceability chain: requirement ID to GIVEN-WHEN-THEN scenario to test to commit, with the no-scenario-edit-no-merge gate and the incident query path"><title>Traceability chain — candidate 1</title><svg class="d2-2021446521 d2-svg" width="656" height="1293" viewBox="-101 -101 656 1293"><rect x="-101" y="-101" width="656" height="1293" fill="#FFFFFF" class=" fill-N7" stroke-width="0"/><style>#f3 .d2-2021446521 .text-bold{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-weight:700}#f3 .d2-2021446521 .text-italic{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-style:italic}#f3 .shape{shape-rendering:geometricPrecision;stroke-linejoin:round}#f3 .connection{stroke-linecap:round;stroke-linejoin:round}#f3 .d2-2021446521 .fill-N2{fill:#676C7E}#f3 .d2-2021446521 .fill-N7{fill:#FFFFFF}#f3 .d2-2021446521 .stroke-B2{stroke:#0D32B2}#f3 .appendix text.text{fill:#0A0F25}</style><g class="cmVx"><g class="shape"><rect x="84" y="216" width="287" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="227.5" y="251.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="227.5" dy="0">Requirement ID</tspan><tspan x="227.5" dy="14.333333">REQ-114</tspan><tspan x="227.5" dy="14.333333">specs/requirements/invoice-proration.md</tspan></text></g><g class="c2Nlbg=="><g class="shape"><rect x="40" y="420" width="374" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="227" y="455.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="227" dy="0">GIVEN-WHEN-THEN scenario</tspan><tspan x="227" dy="14.333333">acceptance criteria citing REQ-114</tspan><tspan x="227" dy="14.333333">GIVEN grace period · WHEN cancel · THEN prorated refund</tspan></text></g><g class="dGVzdA=="><g class="shape"><rect x="136" y="624" width="183" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="227.5" y="659.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="227.5" dy="0">CI test</tspan><tspan x="227.5" dy="14.333333">the scenario is executed</tspan><tspan x="227.5" dy="14.333333">on every PR</tspan></text></g><g class="Z2F0ZQ=="><g class="shape"><rect x="128" y="812" width="198" height="75" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="227" y="847.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="227" dy="0">Traceability gate</tspan><tspan x="227" dy="15">no scenario edit, no merge</tspan></text></g><g class="bWVyZ2U="><g class="shape"><rect x="250" y="1003" width="204" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="352" y="1038.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="352" dy="0">Merge proceeds</tspan><tspan x="352" dy="14.333333">reviewer reads the scenario</tspan><tspan x="352" dy="14.333333">diff only</tspan></text></g><g class="YmxvY2tlZA=="><g class="shape"><rect x="16" y="1010" width="174" height="75" rx="8" stroke="#b91c1c" fill="#fef2f2" style="stroke-width:2;"/></g><text x="103" y="1045.5" fill="#7f1d1d" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="103" dy="0">PR blocked</tspan><tspan x="103" dy="15">failing scenario shown</tspan></text></g><g class="Y29tbWl0"><g class="shape"><rect x="275" y="7" width="144" height="75" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="347" y="42.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="347" dy="0">Commit message</tspan><tspan x="347" dy="15">cites REQ-114</tspan></text></g><g class="cXVlcnk="><g class="shape"><rect x="0" y="0" width="215" height="88" rx="8" stroke="#64748b" fill="#f8fafc" style="stroke-width:2;"/></g><text x="107.5" y="35.5" fill="#0f172a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="107.5" dy="0">During an incident:</tspan><tspan x="107.5" dy="14.333333">query REQ-114 → every linked</tspan><tspan x="107.5" dy="14.333333">scenario, test and commit</tspan></text></g><g class="KHJlcSAtJmd0OyBzY2VuKVswXQ=="><marker id="mk-2021446521-1jj6lql_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#374151" class="connection" stroke-width="2"/></marker><path d="M 227.25 306 C 227.25 350.399994 227.25 373.600006 227.25 416" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2021446521-1jj6lql_)" mask="url(#d2-2021446521)"/><text x="227.5" y="366" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px">cites</text></g><g class="KHNjZW4gLSZndDsgdGVzdClbMF0="><path d="M 227.25 510 C 227.25 554.400024 227.25 577.599976 227.25 620" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2021446521-1jj6lql_)" mask="url(#d2-2021446521)"/><text x="227.5" y="570" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px">executed as</text></g><g class="KHRlc3QgLSZndDsgZ2F0ZSlbMF0="><path d="M 227.25 714 C 227.25 752 227.25 772 227.25 808" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2021446521-1jj6lql_)" mask="url(#d2-2021446521)"/></g><g class="KGdhdGUgLSZndDsgbWVyZ2UpWzBd"><marker id="mk-2021446521-1qo4dyf_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#1e40af" class="connection" stroke-width="2"/></marker><path d="M 277.339902 888.213347 C 336.549988 933.400024 351.75 956.599976 351.75 999" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2021446521-1qo4dyf_)" mask="url(#d2-2021446521)"/><text x="336" y="937" fill="#1e3a8a" class="text-italic" style="text-anchor:middle;font-size:12px">pass</text></g><g class="KGdhdGUgLSZndDsgYmxvY2tlZClbMF0="><marker id="mk-2021446521-1ir51r7_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#b91c1c" class="connection" stroke-width="2"/></marker><path d="M 177.160088 888.213334 C 117.948997 933.400024 102.75 957.900024 102.75 1005.5" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:8,7.892511;" marker-end="url(#mk-2021446521-1ir51r7_)" mask="url(#d2-2021446521)"/><text x="117" y="939" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px">fail</text></g><g class="KGNvbW1pdCAtJmd0OyByZXEpWzBd"><marker id="mk-2021446521-xsofa1_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#64748b" class="connection" stroke-width="2"/></marker><path d="M 347 84.5 C 347 138.100006 332.799988 164.800003 278.971095 213.32183" stroke="#64748b" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:6,5.919384;" marker-end="url(#mk-2021446521-xsofa1_)" mask="url(#d2-2021446521)"/><text x="335.5" y="165" fill="#475569" class="text-italic" style="text-anchor:middle;font-size:12px">cites REQ-114</text></g><g class="KHF1ZXJ5IC0mZ3Q7IHJlcSlbMF0="><path d="M 107.5 90 C 107.5 139.199997 121.699997 164.800003 175.528905 213.32183" stroke="#64748b" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:6,5.919384;" marker-end="url(#mk-2021446521-xsofa1_)" mask="url(#d2-2021446521)"/><text x="121" y="161" fill="#475569" class="text-italic" style="text-anchor:middle;font-size:12px"><tspan x="121" dy="0">everything linked</tspan><tspan x="121" dy="14">from one ID</tspan></text></g><mask id="d2-2021446521" maskUnits="userSpaceOnUse" x="-101" y="-101" width="656" height="1293"><rect x="-101" y="-101" width="656" height="1293" fill="white"/><rect x="214" y="354" width="27" height="16" fill="black"/><rect x="196" y="558" width="63" height="16" fill="black"/><rect x="322" y="925" width="28" height="16" fill="black"/><rect x="107" y="927" width="20" height="16" fill="black"/><rect x="300" y="153" width="71" height="16" fill="black"/><rect x="76" y="149" width="90" height="28" fill="black"/></mask></svg></svg>
<figcaption><strong>Figure 3.</strong> Traceability chain (candidate 1): requirement ID → GIVEN-WHEN-THEN scenario → test → commit; the gate blocks merges without a scenario edit; during an incident, the requirement ID queries everything linked.</figcaption>
</figure>

### 2. Spec-driven development workflow (spec-kit, Kiro, Tessl)
A structured spec (requirements, design, tasks) is written before code and kept as the source of truth for evolution; tools provide scaffolding, per-phase checklists, and a "constitution" of principles that apply to every change.

**Pattern match:** P3 (one standard, fixed in the repo and applied to every change) + P1 (specs are the human-scale artifact).

**Stub/extrapolation:** Adopt the spec-anchored level, not just spec-first: keep specs in the repo after merge, edit the spec before code when behavior changes, and mark generated files so their provenance is visible. Keep specs small and scoped per change — Böckeler's evaluation documents that verbose multi-file specs cost more to review than the code they describe, which would worsen the bottleneck. Add a periodic check that code and spec still agree, and treat disagreement as a build failure.

**Background.** Spec-driven development (SDD) means writing a structured spec — requirements, design, tasks — before code and keeping it as the source of truth for humans and AI agents alike; the term became widespread in 2024–2025, and Birgitta Böckeler's [martinfowler.com](https://martinfowler.com) evaluation separates three commitment levels: spec-first, spec-anchored, and spec-as-source. The three named tools each sit at a different level: spec-kit is GitHub's open-source toolkit (the `specify` CLI scaffolds a workspace for many coding agents; slash-command skills run constitution, specify, plan, tasks, implement, converge, with optional quality gates clarify, checklist, analyze); Kiro is AWS's agentic IDE (launched July 2025) that generates per feature a `requirements.md` (user stories with EARS-format acceptance criteria), `design.md`, and `tasks.md`, plus project-wide "steering" context files; Tessl (founded by Guy Podjarny; Framework and Spec Registry launched September 2025) pushes toward spec-as-source, marking generated code with a "GENERATED FROM SPEC - DO NOT EDIT" comment and distributing version-accurate library-usage specs through its registry. A "constitution" is spec-kit's name for the file of high-level principles — rules meant to be immutable and applied to every change — stored at `.specify/memory/constitution.md`. Before AI, the closest analog was model-driven development, where code was generated from formal models; Böckeler notes SDD trades MDD's parseability for LLM non-determinism.

**Concrete example.** In a repo initialized with `specify init`, an agent runs `/speckit-specify` for a CSV export feature and produces `specs/014-invoice-export/spec.md`, `plan.md`, and `tasks.md`; the constitution file states "behavior changes edit the spec before the code." A later agent PR changes the export delimiter without touching `spec.md` and fails the code-vs-spec agreement check; the build failure routes to the spec owner, who edits the spec first and regenerates tasks. The reviewer reads a 40-line spec diff instead of a 600-line code diff, and the periodic agreement check keeps the two from drifting apart between changes.

**Example artifact.**

`
`
`
m
a
r
k
d
o
w
n


#
#
#
 
1
.
2
 
R
e
f
u
n
d
 
p
r
o
r
a
t
i
o
n
 
(
R
E
Q
-
1
1
4
)


T
h
e
 
s
y
s
t
e
m
 
s
h
a
l
l
 
p
r
o
r
a
t
e
 
r
e
f
u
n
d
s
 
t
o
 
t
h
e
 
c
a
n
c
e
l
l
a
t
i
o
n
 
d
a
y
 
i
n
s
i
d
e
 
t
h
e
 
g
r
a
c
e
 
p
e
r
i
o
d
.




-
 
T
a
s
k
 
T
-
2
0
7
 
i
m
p
l
e
m
e
n
t
s
 
1
.
2
;
 
t
e
s
t
 
t
e
s
t
_
r
e
f
u
n
d
_
p
r
o
r
a
t
i
o
n
 
c
o
v
e
r
s
 
i
t
.


-
 
T
h
e
 
c
o
m
m
i
t
 
m
e
s
s
a
g
e
 
c
i
t
i
n
g
 
R
E
Q
-
1
1
4
 
i
s
 
c
h
e
c
k
e
d
 
a
g
a
i
n
s
t
 
t
h
i
s
 
f
i
l
e
.


`
`
`

**Named frameworks and tooling.** [spec-kit](https://github.com/github/spec-kit) (≈154k stars; v1.4.8 released 2026-12-04), [OpenSpec](https://github.com/Fission-AI/OpenSpec) (≈77k stars, push 2026-12-07) and [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) (≈56k stars, push 2026-12-07) are the open toolkits; [Kiro](https://kiro.dev) (general availability 2025-11-17; vendor figure of 250,000 developers in the first three months, unverified) and [Tessl](https://tessl.io) (Framework and Spec Registry launched 2025-09-23; “more than 10,000” registry specs is a vendor figure, unverified) are the closed products.

**Sources.** Birgitta Böckeler, "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl," [martinfowler.com](https://martinfowler.com), 15 October 2025, [https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html). GitHub, "Spec Kit," [github.com/github/spec-kit](https://github.com/github/spec-kit), and Spec Kit documentation, [github.github.io/spec-kit](https://github.github.io/spec-kit) (accessed 2026). Kiro docs, "Feature Specs," [kiro.dev/docs/specs/feature-specs/](https://kiro.dev/docs/specs/feature-specs/), and "Introducing Kiro," [kiro.dev/blog/introducing-kiro/](https://kiro.dev/blog/introducing-kiro/), 14 July 2025. Tessl, "Tessl launches spec-driven development tools for reliable AI coding agents," [tessl.io](https://tessl.io), 23 September 2025, [https://tessl.io/blog/tessl-launches-spec-driven-framework-and-registry](https://tessl.io/blog/tessl-launches-spec-driven-framework-and-registry).

<figure>
<svg xmlns="http://www.w3.org/2000/svg" data-d2-version="v0.10.1" preserveAspectRatio="xMinYMin meet" viewBox="0 0 885 1532" id="f4" width="100%" style="max-width:100%;height:auto" role="img" aria-label="Spec loop: constitution, spec edited before code, agent generates code, agreement check that fails the build on disagreement, spec feeds agent context next round"><title>Spec loop — candidate 2</title><svg class="d2-3797564895 d2-svg" width="885" height="1532" viewBox="-101 -101 885 1532"><rect x="-101" y="-101" width="885" height="1532" fill="#FFFFFF" class=" fill-N7" stroke-width="0"/><style>#f4 .d2-3797564895 .text-bold{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-weight:700}#f4 .d2-3797564895 .text-italic{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-style:italic}#f4 .shape{shape-rendering:geometricPrecision;stroke-linejoin:round}#f4 .connection{stroke-linecap:round;stroke-linejoin:round}#f4 .d2-3797564895 .fill-N2{fill:#676C7E}#f4 .d2-3797564895 .fill-N7{fill:#FFFFFF}#f4 .d2-3797564895 .stroke-B2{stroke:#0D32B2}#f4 .appendix text.text{fill:#0A0F25}</style><g class="Y29uc3Q="><g class="shape"><rect x="0" y="210" width="255" height="88" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="127.5" y="245.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="127.5" dy="0">Constitution</tspan><tspan x="127.5" dy="14.333333">fixed principles</tspan><tspan x="127.5" dy="14.333333">immutable · applied to every change</tspan></text></g><g class="c3BlYw=="><g class="shape"><rect x="156" y="431" width="211" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="261.5" y="466.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="261.5" dy="0">Spec edited BEFORE code</tspan><tspan x="261.5" dy="14.333333">requirements · design · tasks</tspan><tspan x="261.5" dy="14.333333">small and scoped per change</tspan></text></g><g class="YWdlbnQ="><g class="shape"><rect x="412" y="637" width="214" height="75" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="519" y="672.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="519" dy="0">Coding agent</tspan><tspan x="519" dy="15">generates code from the spec</tspan></text></g><g class="Y2hlY2s="><g class="shape"><rect x="500" y="812" width="174" height="75" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="587" y="847.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="587" dy="0">Agreement check</tspan><tspan x="587" dy="15">periodic · code vs spec</tspan></text></g><g class="ZGVj"><g class="shape"><path d="M 587 1113 L 492 1059 L 585 1003 L 682 1057 L 587 1113 Z " stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="587" y="1056" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="587" dy="0">code and spec</tspan><tspan x="587" dy="15">agree?</tspan></text></g><g class="ZmFpbA=="><g class="shape"><rect x="160" y="1229" width="202" height="101" rx="8" stroke="#b91c1c" fill="#fef2f2" style="stroke-width:2;"/></g><text x="261" y="1264.5" fill="#7f1d1d" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="261" dy="0">Build fails on disagreement</tspan><tspan x="261" dy="14">routes to the spec owner:</tspan><tspan x="261" dy="14">edit the spec first,</tspan><tspan x="261" dy="14">regenerate tasks</tspan></text></g><g class="Y3R4"><g class="shape"><rect x="422" y="1236" width="195" height="88" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="519.5" y="1271.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="519.5" dy="0">Spec feeds agent context</tspan><tspan x="519.5" dy="14.333333">next round — this is where</tspan><tspan x="519.5" dy="14.333333">steering happens</tspan></text></g><g class="bm90ZV9zcGVjX2tpdA=="><g class="shape"><rect x="47" y="0" width="162" height="85" rx="8" stroke="#94a3b8" fill="#f8fafc" style="stroke-width:2;"/></g><text x="128" y="34.5" fill="#334155" class="text-bold" style="text-anchor:middle;font-size:12px"><tspan x="128" dy="0">spec-kit</tspan><tspan x="128" dy="13.333333">constitution · specify ·</tspan><tspan x="128" dy="13.333333">plan · tasks</tspan></text></g><g class="bm90ZV9raXJv"><g class="shape"><rect x="315" y="212" width="161" height="85" rx="8" stroke="#94a3b8" fill="#f8fafc" style="stroke-width:2;"/></g><text x="395.5" y="246.5" fill="#334155" class="text-bold" style="text-anchor:middle;font-size:12px"><tspan x="395.5" dy="0">Kiro</tspan><tspan x="395.5" dy="13.333333">requirements (EARS) ·</tspan><tspan x="395.5" dy="13.333333">design · tasks</tspan></text></g><g class="bm90ZV90ZXNzbA=="><g class="shape"><rect x="463" y="426" width="183" height="97" rx="8" stroke="#94a3b8" fill="#f8fafc" style="stroke-width:2;"/></g><text x="554.5" y="460.5" fill="#334155" class="text-bold" style="text-anchor:middle;font-size:12px"><tspan x="554.5" dy="0">Tessl</tspan><tspan x="554.5" dy="13">spec-as-source</tspan><tspan x="554.5" dy="13">GENERATED FROM SPEC —</tspan><tspan x="554.5" dy="13">DO NOT EDIT</tspan></text></g><g class="KGNvbnN0IC0mZ3Q7IHNwZWMpWzBd"><marker id="mk-3797564895-1jj6lql_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#374151" class="connection" stroke-width="2"/></marker><path d="M 127.5 300 C 127.5 349.200012 143.817993 375.700012 206.027506 427.928039" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3797564895-1jj6lql_)" mask="url(#d2-3797564895)"/><text x="145" y="375" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px"><tspan x="145" dy="0">principles bind</tspan><tspan x="145" dy="14">every change</tspan></text></g><g class="KHNwZWMgLSZndDsgYWdlbnQpWzBd"><path d="M 317.956259 520.762375 C 375.881012 567.900024 406.350006 591.400024 465.520435 634.639934" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3797564895-1jj6lql_)" mask="url(#d2-3797564895)"/></g><g class="KGFnZW50IC0mZ3Q7IGNoZWNrKVswXQ=="><path d="M 549.480064 713.577004 C 579.450012 752 587.25 772 587.25 808" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3797564895-1jj6lql_)" mask="url(#d2-3797564895)"/></g><g class="KGNoZWNrIC0mZ3Q7IGRlYylbMF0="><path d="M 587.25 889 C 587.25 933.400024 587.200012 956.400024 587.017545 998.000038" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3797564895-1jj6lql_)" mask="url(#d2-3797564895)"/></g><g class="KGRlYyAtJmd0OyBmYWlsKVswXQ=="><marker id="mk-3797564895-1ir51r7_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#b91c1c" class="connection" stroke-width="2"/></marker><g mask="url(#d2-3797564895-cg4)"><path d="M 546.496917 1093.319372 C 476 1155.199951 437 1182.599976 356.501337 1227.065927" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3797564895-1ir51r7_)" mask="url(#d2-3797564895)"/></g><text x="456.5" y="1173" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px">disagree</text></g><g class="KGZhaWwgLSZndDsgc3BlYylbMF0="><path d="M 237.181888 1227.174981 C 217.199997 1182.599976 212 1148.400024 212 1114.5 C 212 1080.599976 212 1035.400024 212 1001.5 C 212 967.599976 212 925.900024 212 897.25 C 212 868.599976 212 832 212 805.75 C 212 779.5 212 744.5 212 718.25 C 212 692 217.800003 567.799988 239.282565 522.612536" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:8,7.892511;" marker-end="url(#mk-3797564895-1ir51r7_)" mask="url(#d2-3797564895)"/><text x="212" y="878" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px">spec fixed first</text></g><g class="KGRlYyAtJmd0OyBjdHgpWzBd"><marker id="mk-3797564895-1qo4dyf_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#1e40af" class="connection" stroke-width="2"/></marker><path d="M 600.463584 1108.945531 C 612.200012 1158.199951 603.835999 1183.900024 560.83061 1232.504298" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3797564895-1qo4dyf_)" mask="url(#d2-3797564895)"/><text x="605.5" y="1183" fill="#1e3a8a" class="text-italic" style="text-anchor:middle;font-size:12px">agree</text></g><g class="KGN0eCAtJmd0OyBhZ2VudClbMF0="><path d="M 456.799513 1234.327832 C 387.084015 1183.900024 369.25 1148.400024 369.25 1114.5 C 369.25 1080.599976 369.25 1035.400024 369.25 1001.5 C 369.25 967.599976 369.25 925.900024 369.25 897.25 C 369.25 868.599976 386.450012 752 451.791971 714.010482" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:6,5.919384;" marker-end="url(#mk-3797564895-1qo4dyf_)" mask="url(#d2-3797564895)"/><text x="369" y="978" fill="#1e3a8a" class="text-italic" style="text-anchor:middle;font-size:12px">next round</text></g><g class="KG5vdGVfc3BlY19raXQgLSZndDsgY29uc3QpWzBd"><marker id="mk-3797564895-cugpml_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#94a3b8" class="connection" stroke-width="2"/></marker><path d="M 127.5 86.5 C 127.5 134.899994 127.5 160.100006 127.5 206.5" stroke="#94a3b8" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:4,3.946256;" marker-end="url(#mk-3797564895-cugpml_)" mask="url(#d2-3797564895)"/><text x="128" y="146" fill="#64748b" class="text-italic" style="text-anchor:middle;font-size:11px"><tspan x="128" dy="0">names the</tspan><tspan x="128" dy="12.5">constitution file</tspan></text></g><g class="KG5vdGVfa2lybyAtJmd0OyBzcGVjKVswXQ=="><path d="M 395.5 299.5 C 395.5 349.100006 379.181 375.700012 316.971487 427.928039" stroke="#94a3b8" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:4,3.946256;" marker-end="url(#mk-3797564895-cugpml_)" mask="url(#d2-3797564895)"/><text x="378.5" y="380" fill="#64748b" class="text-italic" style="text-anchor:middle;font-size:11px">shapes the spec</text></g><g class="KG5vdGVfdGVzc2wgLSZndDsgYWdlbnQpWzBd"><path d="M 554.5 525 C 554.5 568.599976 550.299988 591.400024 534.882821 633.246627" stroke="#94a3b8" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:4,3.946256;" marker-end="url(#mk-3797564895-cugpml_)" mask="url(#d2-3797564895)"/><text x="552.5" y="585" fill="#64748b" class="text-italic" style="text-anchor:middle;font-size:11px">marks generated code</text></g><mask id="d2-3797564895" maskUnits="userSpaceOnUse" x="-101" y="-101" width="885" height="1532"><rect x="-101" y="-101" width="885" height="1532" fill="white"/><rect x="106" y="363" width="78" height="28" fill="black"/><rect x="433" y="1161" width="47" height="16" fill="black"/><rect x="174" y="866" width="76" height="16" fill="black"/><rect x="589" y="1171" width="33" height="16" fill="black"/><rect x="340" y="966" width="58" height="16" fill="black"/><rect x="91" y="135" width="74" height="25" fill="black"/><rect x="340" y="369" width="77" height="14" fill="black"/><rect x="500" y="574" width="105" height="14" fill="black"/></mask><mask id="d2-3797564895-cg4" maskUnits="userSpaceOnUse" x="-101" y="-101" width="885" height="1532"><rect x="-101" y="-101" width="885" height="1532" fill="white"/><circle cx="410.529043" cy="1195.928867" r="6" fill="black"/></mask></svg></svg>
<figcaption><strong>Figure 4.</strong> The spec loop (candidate 2): constitution → spec edited before code → agent generates code → agreement check that fails the build on disagreement → spec feeds agent context next round; tool families at the side.</figcaption>
</figure>

### 3. Architecture decision records plus a repo-local knowledge base
ADRs capture why each architectural choice was made; the current harness pattern (OpenAI's agent-first repo) extends this to a docs/ directory treated as the system of record — architecture map, product specs, execution plans, tech-debt tracker, quality grades — with a short AGENTS.md serving as a table of contents rather than an encyclopedia.

**Pattern match:** P3 (codified standards) + P9-adjacent inventory logic (know what decisions exist and why).

**Stub/extrapolation:** Require every AI-generated PR that changes structure to append or update an ADR, and keep one index linking all decisions so agents and humans can find rationale without searching. Record execution plans and known tech debt as versioned artifacts, not chat history: knowledge outside the repo is invisible to both new hires and agents. Grade each domain's quality in a tracked document so decay is visible as a trend.

**Background.** An architecture decision record (ADR) is a short markdown file capturing one architecturally significant decision — context, decision, status, consequences — popularized by Michael Nygard's 2011 blog post "Documenting Architecture Decisions"; before AI-generated code, ADRs solved the problem of new and rotating engineers either blindly accepting or blindly changing decisions whose rationale nobody had recorded. OpenAI's harness team extends the pattern to a whole repo-local knowledge base: a short AGENTS.md (roughly 100 lines) acting as a table of contents, and a docs/ directory treated as the system of record — design docs with an index, execution plans and a tech-debt tracker, product specs, and a quality-score document grading each domain — because knowledge that lives outside the repo (chat threads, documents, heads) is invisible to agents. A recurring doc-gardening agent scans for stale or obsolete documentation that does not reflect real code behavior and opens fix-up pull requests.

**Concrete example.** An agent PR restructures the billing service into domain layers; the merge gate checks that `docs/adr/0042-billing-domain-layers.md` exists with status "Accepted" and is linked from `docs/adr/index.md`, and fails the PR with "structural change without an ADR index entry" if not. The ADR records the forces (dependency cycles between domains, onboarding time) so a later agent asked to "simplify billing" reads the rationale instead of re-litigating it. A weekly doc-gardening run flags the ADR stale when the code in its scope changes without a matching spec or ADR update.

**Example artifact.**

`
`
`
m
a
r
k
d
o
w
n


#
 
3
.
 
A
d
o
p
t
 
t
h
e
 
s
p
e
c
-
a
n
c
h
o
r
e
d
 
l
e
v
e
l
,
 
n
o
t
 
j
u
s
t
 
s
p
e
c
-
f
i
r
s
t


S
t
a
t
u
s
:
 
a
c
c
e
p
t
e
d
 
(
2
0
2
6
-
0
3
)


C
o
n
t
e
x
t
:
 
A
I
 
a
g
e
n
t
s
 
e
d
i
t
 
c
o
d
e
 
f
a
s
t
e
r
 
t
h
a
n
 
h
u
m
a
n
s
 
c
a
n
 
r
e
v
i
e
w
 
e
v
e
r
y
 
d
i
f
f
.


D
e
c
i
s
i
o
n
:
 
s
p
e
c
s
 
s
t
a
y
 
i
n
 
t
h
e
 
r
e
p
o
 
a
f
t
e
r
 
m
e
r
g
e
;
 
g
e
n
e
r
a
t
e
d
 
f
i
l
e
s
 
a
r
e
 
m
a
r
k
e
d


 
 
s
o
 
t
h
e
i
r
 
p
r
o
v
e
n
a
n
c
e
 
i
s
 
v
i
s
i
b
l
e
;
 
b
e
h
a
v
i
o
r
 
c
h
a
n
g
e
s
 
e
d
i
t
 
t
h
e
 
s
p
e
c
 
f
i
r
s
t
.


C
o
n
s
e
q
u
e
n
c
e
s
:
 
r
e
v
i
e
w
 
t
i
m
e
 
g
o
e
s
 
t
o
 
s
p
e
c
 
d
i
f
f
s
;
 
c
o
n
f
o
r
m
a
n
c
e
 
t
o
o
l
i
n
g
 
c
h
e
c
k
s


 
 
t
h
e
 
c
o
d
e
 
d
i
f
f
 
i
n
s
t
e
a
d
 
o
f
 
a
 
h
u
m
a
n
 
r
e
a
d
i
n
g
 
i
t
.


`
`
`

**Named frameworks and tooling.** [adr-tools](https://github.com/npryce/adr-tools) (≈5.8k stars, but last push 2024-04 — mature and stable, low recent activity; the ADR format itself needs no active tooling), [Backstage](https://github.com/backstage/backstage) TechDocs (≈35k stars, push 2026-12-07), and [MkDocs](https://www.mkdocs.org) with [Material](https://github.com/squidfunk/mkdocs-material) (≈22.6k and ≈27.7k stars; ≈17.2M and ≈15.6M PyPI downloads/month).

**Sources.** Michael Nygard, "Documenting Architecture Decisions," Cognitect blog, 15 November 2011, [https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions). Ryan Lopopolo (OpenAI), "Harness engineering: leveraging Codex in an agent-first world," [openai.com](https://openai.com), 11 February 2026, [https://openai.com/index/harness-engineering/](https://openai.com/index/harness-engineering/) (docs/ layout, AGENTS.md as table of contents, doc-gardening agent). UK Government Digital Service, "Documenting architecture decisions," The GDS Way, [gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html](https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html) (accessed 2026) — an example of institutional ADR adoption.

### 4. Architecture conformance tooling and static analysis
ArchUnit-style structural tests and custom linters mechanically enforce dependency directions, module boundaries, and naming/size limits; OpenAI's team encodes "golden principles" (e.g., parse data shapes at the boundary) as code, and their lint error messages carry remediation instructions.

**Pattern match:** P8 (explicit mechanical rules) + P2 (verification runs automatically at commit time).

**Stub/extrapolation:** Encode the top ten architectural rules as conformance tests and custom lints that run on every PR, and treat any violation as a build failure rather than a review comment, so drift is caught at commit time instead of months later. Write lint messages as instructions to the fixing agent, since the same message will be read by an agent as often as by a human. Extend this to existing static analysis/SAST so security and style rules are enforced the same way.

**Background.** ArchUnit is a free Java library, originally created by Peter Gafert and maintained by TNG Technology Consulting, that lets teams write architecture rules — dependency directions between packages, layering, absence of cycles — as plain unit tests run against compiled bytecode; a .NET port exists. The idea predates AI code: it answers the problem of documented architecture decaying from actual architecture because nothing enforces it, so rules are checked at commit time instead of by an architect reviewing weekly. Custom linters encode project-specific rules (naming, file size, structured logging), and SAST (static application security testing) tools scan for security patterns; OpenAI's harness team encodes "golden principles" — for example, parse data shapes at the boundary, a reference to the "Parse, don't validate" essay — as custom lints whose error messages carry remediation instructions, because the same message will be read by a fixing agent as often as by a human.

**Concrete example.** An ArchUnit rule `noClasses().that().resideInAPackage("..service..").should().dependOnClassesThat().resideInAPackage("..ui..")` runs in CI on every PR; an agent that imports a UI formatter into the billing service fails the build with a message naming the rule, the violating import, and the conforming shape (move the formatting into the shared utility package). The violation count per rule is charted weekly: a rise means either drift or a mis-specified rule, and the team investigates which before tightening. Waivers are counted separately so rules are not silently routed around, and every recurring incident becomes a candidate new rule.

**Example artifact.**

`
`
`
j
a
v
a


@
A
r
c
h
T
e
s
t


s
t
a
t
i
c
 
f
i
n
a
l
 
A
r
c
h
R
u
l
e
 
l
a
y
e
r
i
n
g
 
=
 
l
a
y
e
r
e
d
A
r
c
h
i
t
e
c
t
u
r
e
(
)


 
 
 
 
.
l
a
y
e
r
(
"
A
p
i
"
)
.
d
e
f
i
n
e
d
B
y
(
"
.
.
a
p
i
.
.
"
)


 
 
 
 
.
l
a
y
e
r
(
"
S
e
r
v
i
c
e
"
)
.
d
e
f
i
n
e
d
B
y
(
"
.
.
s
e
r
v
i
c
e
.
.
"
)


 
 
 
 
.
l
a
y
e
r
(
"
D
o
m
a
i
n
"
)
.
d
e
f
i
n
e
d
B
y
(
"
.
.
d
o
m
a
i
n
.
.
"
)


 
 
 
 
.
w
h
e
r
e
L
a
y
e
r
(
"
A
p
i
"
)
.
m
a
y
N
o
t
B
e
A
c
c
e
s
s
e
d
B
y
A
n
y
L
a
y
e
r
(
)


 
 
 
 
.
w
h
e
r
e
L
a
y
e
r
(
"
S
e
r
v
i
c
e
"
)
.
m
a
y
O
n
l
y
B
e
A
c
c
e
s
s
e
d
B
y
L
a
y
e
r
s
(
"
A
p
i
"
)


 
 
 
 
.
w
h
e
r
e
L
a
y
e
r
(
"
D
o
m
a
i
n
"
)
.
m
a
y
O
n
l
y
B
e
A
c
c
e
s
s
e
d
B
y
L
a
y
e
r
s
(
"
S
e
r
v
i
c
e
"
)
;


`
`
`

**Named frameworks and tooling.** [ArchUnit](https://github.com/TNG/ArchUnit) (≈3.9k stars, push 2026-12-02; the .NET port [NetArchTest](https://github.com/BenMorris/NetArchTest) has ≈1.8k stars but last push 2024-07), [Semgrep](https://github.com/semgrep/semgrep) (≈18.2k stars; ≈23.5M PyPI downloads/month), [SonarQube](https://github.com/SonarSource/sonarqube) (≈11.2k stars, push 2026-12-06), and the ecosystem defaults [Ruff](https://github.com/astral-sh/ruff) (≈51.9k stars; ≈442M PyPI downloads/month) and [ESLint](https://github.com/eslint/eslint) (≈27.7k stars; ≈877M npm downloads/month).

**Sources.** ArchUnit, "Unit test your Java architecture" and the user guide, [archunit.org](https://archunit.org) (accessed 2026); the ArchUnit "About" page records the origin (Peter Gafert) and maintenance by TNG Technology Consulting. Ryan Lopopolo (OpenAI), "Harness engineering," [openai.com](https://openai.com), 11 February 2026 (golden principles, custom linters with remediation instructions, layered domain architecture). lexi-lambda, "Parse, don't validate," [lexi-lambda.github.io](https://lexi-lambda.github.io), 5 November 2019, [https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) (linked from the OpenAI post).

### 5. Mutation testing as an admission gate for AI-written tests
Mutation testing deliberately introduces faults into code and measures the share a test suite kills; the mutation score measures whether tests actually constrain behavior.

**Pattern match:** P5 (behavioral testing) + P4 (scoring against a reality check — here, "would the test detect the fault").

**Stub/extrapolation:** Run mutation testing (Pitest, Stryker, mutmut) on code an agent claims to have tested, and require the mutation score on new/changed code to meet a threshold before merge. Feed surviving mutants back as seeds the agent must kill with additional tests. This directly addresses the failure mode where an agent writes tests that pass but prove nothing.

**Background.** Mutation testing deliberately injects small faults — mutants — into code (changing `>=` to `>`, swapping an operator, replacing a literal) and measures whether the test suite fails on each; it was proposed in the late 1970s by DeMillo, Lipton, and Sayward ("Hints on Test Data Selection," IEEE Computer, 1978), and before AI-generated code it answered the question coverage cannot: not "did the tests execute this line?" but "would the tests notice a fault here?" The mutation score is the share of mutants killed; a survivor mutant is a fault the suite does not constrain. The three named tools: Pitest (PIT) for Java and the JVM, by Henry Coles (pitest.org); Stryker for JavaScript/TypeScript, .NET, and Scala (stryker-mutator.io); mutmut for Python (Anders Hovmöller, [github.com/boxed/mutmut](https://github.com/boxed/mutmut)).

**Concrete example.** An agent claims new tests for `prorateRefund()` in a Python service; CI runs `mutmut run` scoped to the changed module: 42 mutants generated, 36 killed, 6 survived — including a mutation of `<=` to `<` on the grace-period boundary and a swapped return value. The mutation score on changed code is 86%, below the 90% gate, so the merge is blocked and the six survivors are attached to the authoring agent as seeds; the agent adds boundary tests, the score rises to 93%, and the PR merges. What the engineer sees is not "tests pass" but "86% of injected faults detected, here are the six gaps."

**Example artifact.**

`
`
`
t
e
x
t


m
u
t
a
t
i
o
n
-
s
c
o
r
e
 
g
a
t
e
 
(
c
h
a
n
g
e
d
 
c
o
d
e
)
:
 
8
2
%
 
>
=
 
8
0
%
 
 
-
>
 
P
A
S
S


s
u
r
v
i
v
e
d
 
m
u
t
a
n
t
s
,
 
f
i
l
e
d
 
a
s
 
f
i
x
 
s
e
e
d
s
:


 
 
O
r
d
e
r
S
e
r
v
i
c
e
.
a
p
p
l
y
F
e
e
:
4
4
 
 
 
R
E
C
O
N
D
I
T
I
O
N
A
L
_
B
O
U
N
D
A
R
I
E
S
 
 
 
(
n
o
 
t
e
s
t
 
f
a
i
l
s
)


 
 
I
n
v
o
i
c
e
P
r
o
r
a
t
o
r
.
p
r
o
r
a
t
e
:
7
1
 
I
N
C
R
E
M
E
N
T
_
D
E
C
I
S
I
O
N
 
 
 
 
 
 
 
 
 
(
n
o
 
t
e
s
t
 
f
a
i
l
s
)


`
`
`

**Named frameworks and tooling.** [Pitest](https://github.com/hcoles/pitest) (JVM; ≈1.9k stars, push 2026-11-16), [Stryker](https://stryker-mutator.io) (JS/TS, .NET and Scala; stryker-js ≈3.5k stars, push 2026-12-04; ≈32.1M npm downloads/month for @stryker-mutator/core), [mutmut](https://github.com/boxed/mutmut) (Python; ≈1.6k stars; ≈9.6M PyPI downloads/month), and [cargo-mutants](https://github.com/sourcefrog/cargo-mutants) (Rust; ≈1.4k stars; ≈606k [crates.io](https://crates.io) downloads, v27.1.0 of 2026-06-02).

**Sources.** R. A. DeMillo, R. J. Lipton, F. G. Sayward, "Hints on Test Data Selection: Help for the Practicing Programmer," IEEE Computer 11(4), April 1978, pp. 34–41 (the most-cited origin of mutation testing; see also J. Offutt, "A Mutation Carol: Past, Present and Future," Information and Software Technology, 2011). Pitest: [pitest.org](https://pitest.org); Henry Coles, Thomas Laurent, Christopher Henard, Mike Papadakis, Anthony Ventresque, "PIT: a practical mutation testing tool for Java (demo)," ISSTA 2016, doi:[10.1145/2931037.2948707](https://doi.org/10.1145/2931037.2948707). Stryker Mutator documentation, [stryker-mutator.io](https://stryker-mutator.io) (accessed 2026). mutmut documentation, [mutmut.readthedocs.io](https://mutmut.readthedocs.io), and [github.com/boxed/mutmut](https://github.com/boxed/mutmut) (accessed 2026).

<figure>
<svg xmlns="http://www.w3.org/2000/svg" data-d2-version="v0.10.1" preserveAspectRatio="xMinYMin meet" viewBox="0 0 803 1634" id="f5" width="100%" style="max-width:100%;height:auto" role="img" aria-label="Mutation gate: inject N mutants, run the suite, compare the mutation score against the threshold; survivors are fed back as seeds for the authoring agent"><title>Mutation gate — candidate 5</title><svg class="d2-3850669062 d2-svg" width="803" height="1634" viewBox="-101 -101 803 1634"><rect x="-101" y="-101" width="803" height="1634" fill="#FFFFFF" class=" fill-N7" stroke-width="0"/><style>#f5 .d2-3850669062 .text-bold{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-weight:700}#f5 .d2-3850669062 .text-italic{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-style:italic}#f5 .shape{shape-rendering:geometricPrecision;stroke-linejoin:round}#f5 .connection{stroke-linecap:round;stroke-linejoin:round}#f5 .d2-3850669062 .fill-N7{fill:#FFFFFF}#f5 .d2-3850669062 .stroke-B2{stroke:#0D32B2}#f5 .appendix text.text{fill:#0A0F25}</style><g class="Y29kZQ=="><g class="shape"><rect x="163" y="0" width="140" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="233" y="35.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="233" dy="0">Code under test</tspan><tspan x="233" dy="14.333333">the agent claims</tspan><tspan x="233" dy="14.333333">it is tested</tspan></text></g><g class="aW5qZWN0"><g class="shape"><rect x="141" y="188" width="183" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="232.5" y="223.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="232.5" dy="0">Inject N mutants</tspan><tspan x="232.5" dy="14.333333">&gt;= to &gt; · operator swap ·</tspan><tspan x="232.5" dy="14.333333">literal change</tspan></text></g><g class="c3VpdGU="><g class="shape"><rect x="135" y="376" width="196" height="75" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="233" y="411.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="233" dy="0">Run the test suite</tspan><tspan x="233" dy="15">(Pitest · Stryker · mutmut)</tspan></text></g><g class="Y291bnRz"><g class="shape"><rect x="238" y="551" width="186" height="75" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="331" y="586.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="331" dy="0">Killed vs survived</tspan><tspan x="331" dy="15">e.g. 36 killed · 6 survived</tspan></text></g><g class="c2NvcmU="><g class="shape"><rect x="216" y="726" width="231" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="331.5" y="761.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="331.5" dy="0">Mutation score on changed code</tspan><tspan x="331.5" dy="14.333333">share of mutants killed</tspan><tspan x="331.5" dy="14.333333">e.g. 86%</tspan></text></g><g class="Z2F0ZQ=="><g class="shape"><path d="M 331 1040 L 175 986 L 328 930 L 487 984 L 331 1040 Z " stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="331" y="983" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="331" dy="0">score &gt;= threshold?</tspan><tspan x="331" dy="15">e.g. 86% vs the 90% gate</tspan></text></g><g class="bWVyZ2U="><g class="shape"><rect x="345" y="1156" width="256" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="473" y="1191.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="473" dy="0">PR merges</tspan><tspan x="473" dy="14.333333">engineer sees: 86% of injected</tspan><tspan x="473" dy="14.333333">faults detected, here are the six gaps</tspan></text></g><g class="YmxvY2tlZA=="><g class="shape"><rect x="95" y="1156" width="190" height="88" rx="8" stroke="#b91c1c" fill="#fef2f2" style="stroke-width:2;"/></g><text x="190" y="1191.5" fill="#7f1d1d" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="190" dy="0">Merge blocked</tspan><tspan x="190" dy="14.333333">survivors attached to the</tspan><tspan x="190" dy="14.333333">authoring agent as seeds</tspan></text></g><g class="YWdlbnQ="><g class="shape"><rect x="0" y="1344" width="182" height="88" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="91" y="1379.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="91" dy="0">Authoring agent adds</tspan><tspan x="91" dy="14.333333">boundary tests</tspan><tspan x="91" dy="14.333333">score rises (e.g. to 93%)</tspan></text></g><g class="KGNvZGUgLSZndDsgaW5qZWN0KVswXQ=="><marker id="mk-3850669062-1jj6lql_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#374151" class="connection" stroke-width="2"/></marker><path d="M 232.5 90 C 232.5 128 232.5 148 232.5 184" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3850669062-1jj6lql_)" mask="url(#d2-3850669062)"/></g><g class="KGluamVjdCAtJmd0OyBzdWl0ZSlbMF0="><path d="M 232.5 278 C 232.5 316 232.5 336 232.5 372" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3850669062-1jj6lql_)" mask="url(#d2-3850669062)"/></g><g class="KHN1aXRlIC0mZ3Q7IGNvdW50cylbMF0="><path d="M 276.491875 452.332032 C 319.799988 491 331 511 331 547" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3850669062-1jj6lql_)" mask="url(#d2-3850669062)"/></g><g class="KGNvdW50cyAtJmd0OyBzY29yZSlbMF0="><path d="M 331 628 C 331 666 331 686 331 722" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3850669062-1jj6lql_)" mask="url(#d2-3850669062)"/></g><g class="KHNjb3JlIC0mZ3Q7IGdhdGUpWzBd"><path d="M 331 816 C 331 860.400024 331 883.400024 331 925" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3850669062-1jj6lql_)" mask="url(#d2-3850669062)"/></g><g class="KGdhdGUgLSZndDsgbWVyZ2UpWzBd"><marker id="mk-3850669062-1qo4dyf_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#1e40af" class="connection" stroke-width="2"/></marker><path d="M 380.568262 1025.241191 C 453.799988 1083.199951 472.5 1109.599976 472.5 1152" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3850669062-1qo4dyf_)" mask="url(#d2-3850669062)"/><text x="447" y="1082" fill="#1e3a8a" class="text-italic" style="text-anchor:middle;font-size:12px">pass</text></g><g class="KGdhdGUgLSZndDsgYmxvY2tlZClbMF0="><marker id="mk-3850669062-1ir51r7_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#b91c1c" class="connection" stroke-width="2"/></marker><path d="M 281.431738 1025.24119 C 208.199997 1083.199951 189.5 1109.599976 189.5 1152" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3850669062-1ir51r7_)" mask="url(#d2-3850669062)"/><text x="215" y="1082" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px">fail</text></g><g class="KGJsb2NrZWQgLSZndDsgYWdlbnQpWzBd"><path d="M 189.5 1246 C 189.5 1284 179.100006 1304 140.383332 1341.227565" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:8,7.892511;" marker-end="url(#mk-3850669062-1ir51r7_)" mask="url(#d2-3850669062)"/></g><g class="KGFnZW50IC0mZ3Q7IHN1aXRlKVswXQ=="><path d="M 58.331391 1342.376931 C 30.700001 1304 23.5 1275.199951 23.5 1247 C 23.5 1218.800049 23.5 1179.599976 23.5 1149 C 23.5 1118.400024 23.5 1075.400024 23.5 1041.5 C 23.5 1007.599976 23.5 962.400024 23.5 928.5 C 23.5 894.599976 23.5 851.599976 23.5 821 C 23.5 790.400024 23.5 751.200012 23.5 723 C 23.5 694.799988 23.5 658.5 23.5 632.25 C 23.5 606 47.299999 491 138.812293 452.549457" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:6,5.919384;" marker-end="url(#mk-3850669062-1qo4dyf_)" mask="url(#d2-3850669062)"/><text x="23.5" y="874" fill="#1e3a8a" class="text-italic" style="text-anchor:middle;font-size:12px">rerun</text></g><mask id="d2-3850669062" maskUnits="userSpaceOnUse" x="-101" y="-101" width="803" height="1634"><rect x="-101" y="-101" width="803" height="1634" fill="white"/><rect x="433" y="1070" width="28" height="16" fill="black"/><rect x="205" y="1070" width="20" height="16" fill="black"/><rect x="8" y="862" width="31" height="16" fill="black"/></mask></svg></svg>
<figcaption><strong>Figure 5.</strong> Mutation gate (candidate 5): inject N mutants, run the suite, compare the mutation score against the threshold; survivors are fed back as seeds for the authoring agent.</figcaption>
</figure>

### 6. Property-based testing at boundaries
Instead of example-by-example cases, state invariants and let a framework generate hundreds of random inputs (Hypothesis, QuickCheck, fast-check) to check them.

**Pattern match:** P5 (behavioral testing) + P8 (the invariant is the mechanical rule).

**Stub/extrapolation:** Require property tests stating the invariants (round-trip, idempotence, ordering, total-function) for every AI-written parser, serializer, state machine, or data-boundary function. Combine with "parse, don't validate" at module boundaries, so malformed data from an agent-generated caller fails loudly at the edge instead of propagating.

**Background.** Property-based testing states a property — an invariant that must hold for all inputs — and lets the framework generate hundreds of random inputs to try to refute it, shrinking any counterexample to a minimal failing case; it originated as QuickCheck for Haskell (Claessen & Hughes, ICFP 2000) and spread to nearly every language. Before AI-generated code it solved the problem of example-based tests missing edge cases in parsers, serializers, and state machines: the reviewable artifact is the invariant, not a list of hand-picked inputs. The named libraries are Hypothesis (Python, David MacIver) and fast-check (TypeScript/JavaScript, [github.com/dubzzz/fast-check](https://github.com/dubzzz/fast-check)). Typical boundary invariants are the round-trip property (parse(serialize(x)) == x), idempotence (applying an operation twice equals applying it once), ordering, and totality (the function is defined for all inputs of its type); "parse, don't validate" at module boundaries means malformed data fails loudly at the edge instead of propagating.

**Concrete example.** An agent writes a CSV parser; the required property test states round-trip: for any generated table, parse(serialize(table)) == table, with fast-check generating 100 seeded (reproducible) tables per run. One run fails on a table containing an embedded newline inside a quoted cell; the framework shrinks the counterexample to a two-cell table, and the shrunk input plus the failing invariant goes to the authoring agent as a concrete bug report rather than a vague review comment. The merge gate blocks until the property passes, and edge-rejection telemetry confirms malformed caller data is rejected at the boundary at runtime.

**Example artifact.**

`
`
`
p
y
t
h
o
n


@
g
i
v
e
n
(
s
t
.
t
e
x
t
(
)
)


d
e
f
 
t
e
s
t
_
q
u
e
r
y
_
r
o
u
n
d
t
r
i
p
(
s
)
:


 
 
 
 
a
s
s
e
r
t
 
p
a
r
s
e
_
u
r
l
(
e
n
c
o
d
e
_
u
r
l
(
s
)
)
 
=
=
 
s


 
 
 
 
#
 
a
n
y
 
c
o
u
n
t
e
r
e
x
a
m
p
l
e
 
i
s
 
s
h
r
u
n
k
 
t
o
 
a
 
m
i
n
i
m
a
l
 
i
n
p
u
t
 
a
n
d
 
r
e
p
l
a
y
e
d


`
`
`

**Named frameworks and tooling.** [Hypothesis](https://hypothesis.works) (≈9.4k stars, push 2026-12-06; ≈76.6M PyPI downloads/month), [fast-check](https://github.com/dubzzz/fast-check) (≈5.4k stars; ≈312M npm downloads/month), and [jqwik](https://jqwik.net) (Java on the JUnit platform; ≈860 stars, push 2026-11-23).

**Sources.** Koen Claessen, John Hughes, "QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs," ICFP '00 (ACM, 2000), pp. 268–279, doi:[10.1145/351240.351266](https://doi.org/10.1145/351240.351266). David R. MacIver, Zac Hatfield-Dodds, et al., "Hypothesis: A new approach to property-based testing," Journal of Open Source Software 4(43):1891, 2019, doi:[10.21105/joss.01891](https://doi.org/10.21105/joss.01891); Hypothesis documentation, [hypothesis.readthedocs.io](https://hypothesis.readthedocs.io). fast-check documentation, [fast-check.dev](https://fast-check.dev), and [github.com/dubzzz/fast-check](https://github.com/dubzzz/fast-check) (accessed 2026).

<figure>
<svg xmlns="http://www.w3.org/2000/svg" data-d2-version="v0.10.1" preserveAspectRatio="xMinYMin meet" viewBox="0 0 864 1246" id="f10" width="100%" style="max-width:100%;height:auto" role="img" aria-label="Property-based testing loop: stated invariant, generator, hundreds of random inputs, counterexample found, shrinking, concrete bug report to the authoring agent"><title>Property-based testing loop — candidate 6</title><svg class="d2-4150147956 d2-svg" width="864" height="1246" viewBox="-100 -101 864 1246"><rect x="-100" y="-101" width="864" height="1246" fill="#FFFFFF" class=" fill-N7" stroke-width="0"/><style>#f10 .d2-4150147956 .text-bold{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-weight:700}#f10 .d2-4150147956 .text-italic{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-style:italic}#f10 .shape{shape-rendering:geometricPrecision;stroke-linejoin:round}#f10 .connection{stroke-linecap:round;stroke-linejoin:round}#f10 .d2-4150147956 .fill-N2{fill:#676C7E}#f10 .d2-4150147956 .fill-N7{fill:#FFFFFF}#f10 .d2-4150147956 .stroke-B2{stroke:#0D32B2}#f10 .appendix text.text{fill:#0A0F25}</style><g class="aW52"><g class="shape"><rect x="199" y="0" width="243" height="88" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="320.5" y="35.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="320.5" dy="0">Stated invariant</tspan><tspan x="320.5" dy="14.333333">round-trip: parse(serialize(x)) == x</tspan><tspan x="320.5" dy="14.333333">idempotence · ordering · totality</tspan></text></g><g class="Z2Vu"><g class="shape"><rect x="192" y="188" width="257" height="75" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="320.5" y="223.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="320.5" dy="0">Generator</tspan><tspan x="320.5" dy="15">Hypothesis · QuickCheck · fast-check</tspan></text></g><g class="aW5wdXRz"><g class="shape"><rect x="308" y="363" width="234" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="425" y="398.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="425" dy="0">Hundreds of random inputs</tspan><tspan x="425" dy="14.333333">seeded — reproducible</tspan><tspan x="425" dy="14.333333">e.g. 100 generated tables per run</tspan></text></g><g class="Y3g="><g class="shape"><rect x="438" y="567" width="217" height="88" rx="8" stroke="#b91c1c" fill="#fef2f2" style="stroke-width:2;"/></g><text x="546.5" y="602.5" fill="#7f1d1d" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="546.5" dy="0">Counterexample found</tspan><tspan x="546.5" dy="14.333333">e.g. embedded newline inside</tspan><tspan x="546.5" dy="14.333333">a quoted cell</tspan></text></g><g class="c2hyaW5r"><g class="shape"><rect x="431" y="755" width="232" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="547" y="790.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="547" dy="0">Shrinking</tspan><tspan x="547" dy="14.333333">down to the minimal failing case</tspan><tspan x="547" dy="14.333333">(e.g. a two-cell table)</tspan></text></g><g class="cmVwb3J0"><g class="shape"><rect x="200" y="943" width="240" height="101" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="320" y="978.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="320" dy="0">Concrete bug report to the</tspan><tspan x="320" dy="14">authoring agent: the shrunk input</tspan><tspan x="320" dy="14">plus the failing invariant —</tspan><tspan x="320" dy="14">not a vague review comment</tspan></text></g><g class="cGFzcw=="><g class="shape"><rect x="227" y="574" width="151" height="75" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="302.5" y="609.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="302.5" dy="0">Property holds</tspan><tspan x="302.5" dy="15">merge gate passes</tspan></text></g><g class="KGludiAtJmd0OyBnZW4pWzBd"><marker id="mk-4150147956-1jj6lql_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#374151" class="connection" stroke-width="2"/></marker><path d="M 320 90 C 320 128 320 148 320 184" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4150147956-1jj6lql_)" mask="url(#d2-4150147956)"/></g><g class="KGdlbiAtJmd0OyBpbnB1dHMpWzBd"><path d="M 366.036443 264.280369 C 412.5 303 424.5 323 424.5 359" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4150147956-1jj6lql_)" mask="url(#d2-4150147956)"/></g><g class="KGlucHV0cyAtJmd0OyBjeClbMF0="><marker id="mk-4150147956-1ir51r7_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#b91c1c" class="connection" stroke-width="2"/></marker><path d="M 479.030973 452.286904 C 532.700012 497.399994 546.5 520.599976 546.5 563" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4150147956-1ir51r7_)" mask="url(#d2-4150147956)"/><text x="533.5" y="502" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px">refuted</text></g><g class="KGlucHV0cyAtJmd0OyBwYXNzKVswXQ=="><path d="M 369.969027 452.286904 C 316.299988 497.399994 302.5 521.900024 302.5 569.5" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4150147956-1jj6lql_)" mask="url(#d2-4150147956)"/><text x="314" y="505" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px">all hold</text></g><g class="KGN4IC0mZ3Q7IHNocmluaylbMF0="><path d="M 546.5 657 C 546.5 695 546.5 715 546.5 751" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4150147956-1ir51r7_)" mask="url(#d2-4150147956)"/></g><g class="KHNocmluayAtJmd0OyByZXBvcnQpWzBd"><path d="M 546.5 845 C 546.5 883 523.900024 903 437.157911 941.381456" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4150147956-1jj6lql_)" mask="url(#d2-4150147956)"/></g><g class="KHJlcG9ydCAtJmd0OyBnZW4pWzBd"><marker id="mk-4150147956-1qo4dyf_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#1e40af" class="connection" stroke-width="2"/></marker><path d="M 204.671044 942.190728 C 116.099998 903 93.5 874.200012 93.5 846 C 93.5 817.799988 93.5 780.200012 93.5 752 C 93.5 723.799988 93.5 686.200012 93.5 658 C 93.5 629.799988 93.5 590.599976 93.5 560 C 93.5 529.400024 93.5 488.600006 93.5 458 C 93.5 427.399994 119.300003 303 218.770356 264.445599" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:6,5.919384;" marker-end="url(#mk-4150147956-1qo4dyf_)" mask="url(#d2-4150147956)"/><text x="93.5" y="598" fill="#1e3a8a" class="text-italic" style="text-anchor:middle;font-size:12px"><tspan x="93.5" dy="0">fixed — rerun</tspan><tspan x="93.5" dy="14">(gate blocks until the property passes)</tspan></text></g><mask id="d2-4150147956" maskUnits="userSpaceOnUse" x="-100" y="-101" width="864" height="1246"><rect x="-100" y="-101" width="864" height="1246" fill="white"/><rect x="513" y="490" width="41" height="16" fill="black"/><rect x="293" y="493" width="42" height="16" fill="black"/><rect x="-2" y="586" width="191" height="28" fill="black"/></mask></svg></svg>
<figcaption><strong>Figure 10.</strong> Property-based testing loop (candidate 6): stated invariant → generator → hundreds of random inputs → counterexample found → shrinking → concrete bug report to the authoring agent.</figcaption>
</figure>

### 7. Consumer-driven contract testing
Each service consumer declares the interactions it expects from a provider; provider-side contract tests verify those interactions, so two independently modified sides cannot drift silently.

**Pattern match:** P8 (mechanical rules between components) + P3 (a standard fixed across parties).

**Stub/extrapolation:** Deploy Pact-style consumer-driven contracts on every service interface that agents edit, and run contract verification in the provider pipeline. An agent "improving" an API then fails the build if any consumer's contract breaks — the machine, not the reviewer, holds the interface steady while agents change both sides in separate PRs.

**Background.** Contract testing verifies that two independently developed services agree on an interface without running them together; consumer-driven contracts — the pattern Pact implements — have each consumer declare the interactions it actually uses (an expected request plus a minimal expected response), recorded as a pact file, which the provider's pipeline then replays against the real provider. The approach dates from the service-oriented-architecture era of the 2000s and solved the problem of integration breaking when one team changes an API while another team's code depends on the old shape; because only interactions a consumer actually uses are tested, provider behavior nobody consumes stays free to change. Pact is the reference implementation, with a versioned Pact Specification governing the pact file format and matching rules across its 10+ language implementations.

**Concrete example.** The web dashboard (consumer) declares an interaction "GET /v1/invoices?status=open returns 200 with an array whose items contain invoice_id and total"; an agent "improving" the invoices API renames total to amount_cents in a separate PR; provider-side Pact verification in the dashboard's pipeline fails with "consumer web-dashboard expects field 'total'" and blocks the build, naming the consumer and the interaction. The authoring agent either restores the field or proposes a deliberate contract change that both teams review; contracts are versioned and edited through the same review as code, so a consumer update is the steering signal the provider must honor.

**Example artifact.**

`
`
`
j
s
o
n


{


 
 
"
p
r
o
v
i
d
e
r
"
:
 
{
"
n
a
m
e
"
:
 
"
i
n
v
o
i
c
e
-
a
p
i
"
}
,


 
 
"
c
o
n
s
u
m
e
r
"
:
 
{
"
n
a
m
e
"
:
 
"
b
i
l
l
i
n
g
-
u
i
"
}
,


 
 
"
i
n
t
e
r
a
c
t
i
o
n
s
"
:
 
[
{


 
 
 
 
"
d
e
s
c
r
i
p
t
i
o
n
"
:
 
"
p
r
o
r
a
t
e
d
 
r
e
f
u
n
d
 
s
u
m
m
a
r
y
"
,


 
 
 
 
"
r
e
q
u
e
s
t
"
:
 
{
"
m
e
t
h
o
d
"
:
 
"
G
E
T
"
,
 
"
p
a
t
h
"
:
 
"
/
r
e
f
u
n
d
s
/
1
1
4
"
}
,


 
 
 
 
"
r
e
s
p
o
n
s
e
"
:
 
{
"
s
t
a
t
u
s
"
:
 
2
0
0
,
 
"
b
o
d
y
"
:
 
{
"
p
r
o
r
a
t
e
d
"
:
 
t
r
u
e
}
}


 
 
}
]


}


`
`
`

**Named frameworks and tooling.** The [Pact](https://pact.io) family: pact-js (≈1.8k stars, push 2026-12-07; ≈4.1M npm downloads/month) and pact-python (≈1.3M PyPI downloads/month); [Schemathesis](https://schemathesis.io) (≈3.9k stars, push 2026-12-07; ≈6.1M PyPI downloads/month) for OpenAPI-driven property-based verification. Caution: Spring Cloud Contract moved to spring-attic and is archived — not recommended for new adoption.

**Sources.** Pact documentation: "What is contract testing?" and "How Pact works," [docs.pact.io](https://docs.pact.io) (accessed 2026). Pact Foundation, "Pact Specification," [github.com/pact-foundation/pact-specification](https://github.com/pact-foundation/pact-specification) (version 4 file format, matching rules; accessed 2026). Pact docs, "Terminology," [docs.pact.io/getting_started/terminology](https://docs.pact.io/getting_started/terminology) (consumer, provider, pact file definitions).

<figure>
<svg xmlns="http://www.w3.org/2000/svg" data-d2-version="v0.10.1" preserveAspectRatio="xMinYMin meet" viewBox="0 0 795 1290" id="f11" width="100%" style="max-width:100%;height:auto" role="img" aria-label="Consumer-driven contract testing: consumer expectations declared, provider pipeline verifies contracts, an agent edit in a separate PR fails the build naming the consumer and the interaction"><title>Consumer-driven contract testing — candidate 7</title><svg class="d2-4083489899 d2-svg" width="795" height="1290" viewBox="-100 -101 795 1290"><rect x="-100" y="-101" width="795" height="1290" fill="#FFFFFF" class=" fill-N7" stroke-width="0"/><style>#f11 .d2-4083489899 .text-bold{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-weight:700}#f11 .d2-4083489899 .text-italic{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-style:italic}#f11 .shape{shape-rendering:geometricPrecision;stroke-linejoin:round}#f11 .connection{stroke-linecap:round;stroke-linejoin:round}#f11 .d2-4083489899 .fill-N2{fill:#676C7E}#f11 .d2-4083489899 .fill-N7{fill:#FFFFFF}#f11 .d2-4083489899 .stroke-B2{stroke:#0D32B2}#f11 .appendix text.text{fill:#0A0F25}</style><g class="Y29uc3VtZXI="><g class="shape"><rect x="207" y="0" width="148" height="75" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="281" y="35.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="281" dy="0">Consumer service</tspan><tspan x="281" dy="15">web dashboard</tspan></text></g><g class="ZXhwZWN0"><g class="shape"><rect x="154" y="175" width="253" height="88" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="280.5" y="210.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="280.5" dy="0">Declared expectations</tspan><tspan x="280.5" dy="14.333333">GET /v1/invoices?status=open → 200</tspan><tspan x="280.5" dy="14.333333">items contain invoice_id and total</tspan></text></g><g class="cGFjdA=="><g class="shape"><rect x="392" y="379" width="202" height="88" rx="8" stroke="#64748b" fill="#f8fafc" style="stroke-width:2;"/></g><text x="493" y="414.5" fill="#0f172a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="493" dy="0">Pact file</tspan><tspan x="493" dy="14.333333">(versioned · edited through</tspan><tspan x="493" dy="14.333333">the same review as code)</tspan></text></g><g class="cHJvdmlkZXI="><g class="shape"><rect x="255" y="595" width="204" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="357" y="630.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="357" dy="0">Provider pipeline</tspan><tspan x="357" dy="14.333333">replays the pact file against</tspan><tspan x="357" dy="14.333333">the real provider</tspan></text></g><g class="cHI="><g class="shape"><rect x="108" y="379" width="224" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="220" y="414.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="220" dy="0">Agent edits the provider</tspan><tspan x="220" dy="14.333333">in a separate PR</tspan><tspan x="220" dy="14.333333">renames total → amount_cents</tspan></text></g><g class="ZmFpbA=="><g class="shape"><rect x="159" y="799" width="244" height="101" rx="8" stroke="#b91c1c" fill="#fef2f2" style="stroke-width:2;"/></g><text x="281" y="834.5" fill="#7f1d1d" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="281" dy="0">Build fails</tspan><tspan x="281" dy="14">consumer web-dashboard expects</tspan><tspan x="281" dy="14">field &#39;total&#39; — names the consumer</tspan><tspan x="281" dy="14">and the interaction</tspan></text></g><g class="Zml4"><g class="shape"><rect x="172" y="1000" width="218" height="88" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="281" y="1035.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="281" dy="0">Restore the field, or propose a</tspan><tspan x="281" dy="14.333333">deliberate contract change</tspan><tspan x="281" dy="14.333333">both teams review</tspan></text></g><g class="KGNvbnN1bWVyIC0mZ3Q7IGV4cGVjdClbMF0="><marker id="mk-4083489899-1jj6lql_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#374151" class="connection" stroke-width="2"/></marker><path d="M 280.5 77 C 280.5 115 280.5 135 280.5 171" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4083489899-1jj6lql_)" mask="url(#d2-4083489899)"/></g><g class="KGV4cGVjdCAtJmd0OyBwYWN0KVswXQ=="><path d="M 373.803511 263.864493 C 468.799988 309.399994 493 332.600006 493 375" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4083489899-1jj6lql_)" mask="url(#d2-4083489899)"/><text x="456" y="307" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px">recorded as</text></g><g class="KHBhY3QgLSZndDsgcHJvdmlkZXIpWzBd"><path d="M 493 469 C 493 518.200012 476.799988 543.799988 415.138538 592.520166" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4083489899-1jj6lql_)" mask="url(#d2-4083489899)"/><text x="476.5" y="542" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px"><tspan x="476.5" dy="0">replayed in the</tspan><tspan x="476.5" dy="14">provider pipeline</tspan></text></g><g class="KHByIC0mZ3Q7IHByb3ZpZGVyKVswXQ=="><path d="M 220 469 C 220 518.200012 236.199997 543.799988 297.861461 592.520166" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4083489899-1jj6lql_)" mask="url(#d2-4083489899)"/><text x="236.5" y="548" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px">separate PR</text></g><g class="KHByb3ZpZGVyIC0mZ3Q7IGZhaWwpWzBd"><marker id="mk-4083489899-1ir51r7_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#b91c1c" class="connection" stroke-width="2"/></marker><path d="M 356.5 685 C 356.5 729.400024 348.299988 752.599976 317.808942 795.733689" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4083489899-1ir51r7_)" mask="url(#d2-4083489899)"/><text x="351" y="750" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px">contract broken</text></g><g class="KGZhaWwgLSZndDsgZml4KVswXQ=="><path d="M 280.5 902 C 280.5 940 280.5 960 280.5 996" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-4083489899-1jj6lql_)" mask="url(#d2-4083489899)"/></g><g class="KGZhaWwgLSZndDsgZXhwZWN0KVswXQ=="><marker id="mk-4083489899-xsofa1_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#64748b" class="connection" stroke-width="2"/></marker><path d="M 180.217444 798.093085 C 90.800003 752.599976 68 720.599976 68 690 C 68 659.400024 68 617.400024 68 585 C 68 552.599976 68 509.399994 68 477 C 68 444.600006 92.199997 309.399994 185.392978 264.728986" stroke="#64748b" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:6,5.919384;" marker-end="url(#mk-4083489899-xsofa1_)" mask="url(#d2-4083489899)"/><text x="68" y="530" fill="#475569" class="text-italic" style="text-anchor:middle;font-size:11px"><tspan x="68" dy="0">the machine, not the reviewer,</tspan><tspan x="68" dy="12.5">holds the interface steady</tspan></text></g><mask id="d2-4083489899" maskUnits="userSpaceOnUse" x="-100" y="-101" width="795" height="1290"><rect x="-100" y="-101" width="795" height="1290" fill="white"/><rect x="425" y="295" width="62" height="16" fill="black"/><rect x="432" y="530" width="89" height="28" fill="black"/><rect x="204" y="536" width="65" height="16" fill="black"/><rect x="310" y="738" width="82" height="16" fill="black"/><rect x="-2" y="519" width="140" height="25" fill="black"/></mask></svg></svg>
<figcaption><strong>Figure 11.</strong> Consumer-driven contract testing (candidate 7): consumer expectations declared, provider pipeline verifies contracts, and a breaking agent edit fails the build naming the consumer and the interaction.</figcaption>
</figure>

### 8. AI-assisted code review with agent-to-agent loops
An AI reviewer is the first pass on every PR (CodeRabbit, Greptile, GitHub Copilot code review, Graphite Diamond); the authoring agent responds to reviewer feedback in a loop until reviewers are satisfied, and humans review only what escalates. OpenAI's harness team pushes almost all review effort to agent-to-agent review.

**Pattern match:** P2 (verification as an automated, continuous process) + P1 (semantic summaries and blast-radius views make thousand-line diffs human-scale).

**Stub/extrapolation:** Make AI review mandatory on 100% of PRs and let the authoring agent iterate against it before any human sees the diff. Configure the reviewer to emit a semantic summary — what changed, what it affects, what the risk is — so a human can triage a large diff in minutes. Treat the reviewer itself as a model that needs validation: track its false-positive and false-negative rates and tune against them (SR 11-7 logic applied to the checker).

**Background.** AI code-review products analyze a PR diff with repository context and post line-level comments before any human review: CodeRabbit (multi-model review with sandbox evidence and team "Learnings"), Greptile (indexes the codebase as a graph and reviews with a swarm of agents, plus custom rules and the TREX test-writing agent), GitHub Copilot code review (GitHub's own reviewer: severity-labeled comments, suggested changes, configurable effort levels Lite/Balanced/Max, configurable automatic reviews on new PRs), and Graphite Diamond (launched March 2025, folded into "Graphite Agent" in October 2025; codebase-aware comments inside Graphite's stacked-PR platform). Before AI review, the first pass on a PR was a human colleague; the problem this technique addresses is reviewer time, and the new risk it introduces is that the reviewer is itself a model with an error rate — false positives train humans to ignore findings, and a false negative on a critical path is invisible until production. OpenAI's harness team pushes almost all review effort into agent-to-agent loops, where the authoring agent iterates against reviewer feedback until reviewers are satisfied.

**Concrete example.** An agent opens a 1,400-line PR; the AI reviewer posts within a minute a semantic summary — "changes invoice proration logic; affects the refund path; risk: boundary condition on day 14" — plus three findings labeled High/Medium/Low with suggested fixes; the authoring agent responds to each comment and pushes updates, and after two loop iterations a human sees only the escalation summary and the risk score. The team tracks the reviewer's false-positive rate weekly (41% of findings dismissed as not-a-bug that week) and feeds the pattern back into the reviewer's configuration rather than fixing only the one PR.

**Example artifact.**

`
`
`
t
e
x
t


A
I
 
r
e
v
i
e
w
,
 
f
i
r
s
t
 
p
a
s
s
 
(
1
,
2
4
0
-
l
i
n
e
 
d
i
f
f
)
:


 
 
s
u
m
m
a
r
y
:
 
r
e
f
u
n
d
 
p
r
o
r
a
t
i
o
n
 
r
e
w
i
r
e
d
;
 
g
r
a
c
e
-
p
e
r
i
o
d
 
c
h
e
c
k
 
m
o
v
e
d
 
t
o
 
s
h
a
r
e
d
 
h
e
l
p
e
r


 
 
h
i
g
h
-
s
i
g
n
a
l
 
f
i
n
d
i
n
g
s
:
 
2
 
(
g
r
a
c
e
-
p
e
r
i
o
d
 
b
o
u
n
d
a
r
y
 
o
f
f
-
b
y
-
o
n
e
;
 
m
i
s
s
i
n
g
 
R
E
Q
 
c
i
t
e
)


 
 
h
u
m
a
n
 
a
t
t
e
n
t
i
o
n
 
r
e
q
u
e
s
t
e
d
 
f
o
r
:
 
h
e
l
p
e
r
 
r
e
u
s
e
 
i
n
 
t
h
e
 
t
a
x
 
m
o
d
u
l
e


`
`
`

**Named frameworks and tooling.** Open source: [Qodo PR-Agent](https://github.com/The-PR-Agent/pr-agent) (≈16.9k stars, push 2026-12-05; ≈75k PyPI downloads/month). Closed core, usage figures unverified with recency from org activity or launches: [CodeRabbit](https://coderabbit.ai) (org repos pushed through 2026-12), [Greptile](https://greptile.com), [Graphite](https://graphite.dev) (Diamond launched 2025-03-18 with a $52M Series B; folded into Graphite Agent on 2025-10-08), and GitHub's native [Copilot code review](https://docs.github.com/en/copilot/concepts/agents/code-review).

**Sources.** GitHub Docs, "Using GitHub Copilot code review," [docs.github.com/en/copilot/concepts/agents/code-review](https://docs.github.com/en/copilot/concepts/agents/code-review) (accessed 2026). CodeRabbit, "CodeRabbit Review," [coderabbit.ai/review](https://coderabbit.ai/review), and CodeRabbit Docs, [docs.coderabbit.ai](https://docs.coderabbit.ai) (accessed 2026). Greptile, [greptile.com](https://greptile.com) (accessed 2026). Graphite blog, "Making AI code review available to everyone," 27 March 2025 (Diamond launch; the post's update notes the Diamond name was deprecated 8 October 2025 and AI review folded into Graphite Agent), via [readpipe.org/posts/b19e25dc-2853-4f45-8581-bfeb46a194db](https://readpipe.org/posts/b19e25dc-2853-4f45-8581-bfeb46a194db).

### 9. Risk-based PR triage and human-attention routing
Score each PR by risk (files touched, churn, coverage change, whether it is agent-authored) and business impact; fast-track low-risk PRs and route high-risk ones to the strongest reviewer. CodeRabbit Triage products do this commercially; the OpenAI harness team notes that with agent throughput far exceeding human attention, corrections are cheap and waiting is expensive, so blocking gates must be selective.

**Pattern match:** P1 (shrink the queue to what humans can hold) + P7-style backstop logic (spend scarce human attention where the failure would be worst).

**Stub/extrapolation:** Implement triage rules in CI: auto-merge PRs that touch only docs or tests in low-criticality modules after green checks; require two human approvals for changes to auth, payments, data migrations, and anything on a critical user journey. Publish a weekly view of the queue and where attention was spent, so the team can see whether human time tracks risk.

**Background.** Risk-based triage scores each PR by risk (files touched, churn, coverage change, whether it is agent-authored) and business impact, and orders the review queue by that score rather than by arrival; CodeRabbit Triage is a commercial implementation (a Kanban board showing value, risk, and review effort; reviewer suggestions from code ownership and history; rules to auto-fix or auto-merge qualifying PRs). Queue triage of this kind predates AI code — bug and support queues have been ranked by severity for decades — but agent throughput made it necessary: OpenAI's harness team states that with agent output far exceeding human attention, "corrections are cheap, and waiting is expensive," so blocking gates must be selective. The backstop logic is Basel III's: a simple rule independent of the risk model being checked, protecting against the model's own errors.

**Concrete example.** CI implements the routing: a PR touching only docs/ or tests/ in a low-criticality module with green checks auto-merges within ten minutes; a PR touching auth/, payments/, or a data migration requires two human approvals; a PR touching both docs and the billing service is scored high-risk and routed to the billing owner. The weekly attention view shows 82% of human review hours went to the 12% of PRs scored high-risk — attention tracks risk; when the misroute rate rises (low-risk PRs escalated, high-risk PRs fast-tracked), the scoring inputs are recalibrated rather than individual decisions overridden.

**Example artifact.**

`
`
`
y
a
m
l


#
 
a
t
t
e
n
t
i
o
n
 
r
o
u
t
i
n
g
,
 
r
e
a
d
 
o
n
 
e
v
e
r
y
 
P
R


h
i
g
h
-
r
i
s
k
 
p
a
t
h
s
:
 
[
a
u
t
h
/
,
 
p
a
y
m
e
n
t
s
/
,
 
m
i
g
r
a
t
i
o
n
s
/
,
 
.
g
i
t
h
u
b
/
w
o
r
k
f
l
o
w
s
/
]


 
 
-
>
 
r
e
q
u
i
r
e
d
 
r
e
v
i
e
w
e
r
:
 
o
w
n
i
n
g
 
t
e
a
m
;
 
a
u
t
o
-
m
e
r
g
e
 
f
o
r
b
i
d
d
e
n


l
o
w
-
r
i
s
k
 
l
a
n
e
:
 
d
o
c
s
,
 
l
o
c
k
f
i
l
e
s
,
 
g
e
n
e
r
a
t
e
d
 
f
i
l
e
s


 
 
-
>
 
c
o
n
f
o
r
m
a
n
c
e
 
c
h
e
c
k
s
 
+
 
A
I
 
r
e
v
i
e
w
;
 
a
u
t
o
-
m
e
r
g
e
 
o
n
 
g
r
e
e
n


m
i
s
r
o
u
t
e
 
r
a
t
e
:
 
m
e
a
s
u
r
e
d
 
w
e
e
k
l
y
,
 
a
l
e
r
t
e
d
 
w
h
e
n
 
i
t
 
r
i
s
e
s


`
`
`

**Named frameworks and tooling.** [Kodiak](https://github.com/chdsbd/kodiak) (≈1.1k stars, push 2026-11-21) — the only technique here with a single verified usage statistic, because the rest are closed or native: [Mergify](https://mergify.io) (org active through 2026-12-07), [Graphite](https://graphite.dev), and GitHub rulesets / branch protection (native platform features).

**Sources.** CodeRabbit, "CodeRabbit Triage: Prioritize PRs by impact, not arrival order," [coderabbit.ai/triage](https://coderabbit.ai/triage) (accessed 2026; value/risk/effort signals, reviewer suggestions, auto-merge rules). Ryan Lopopolo (OpenAI), "Harness engineering: leveraging Codex in an agent-first world," [openai.com](https://openai.com), 11 February 2026, section "Throughput changes the merge philosophy."

<figure>
<svg xmlns="http://www.w3.org/2000/svg" data-d2-version="v0.10.1" preserveAspectRatio="xMinYMin meet" viewBox="0 0 836 1325" id="f6" width="100%" style="max-width:100%;height:auto" role="img" aria-label="PR pipeline: AI reviewer with semantic summary and risk score, authoring-agent loop, low-risk auto-merge lane versus high-risk escalation, weekly attention-versus-risk view"><title>PR pipeline — candidates 8 and 9</title><svg class="d2-3529395100 d2-svg" width="836" height="1325" viewBox="-72 -101 836 1325"><rect x="-72" y="-101" width="836" height="1325" fill="#FFFFFF" class=" fill-N7" stroke-width="0"/><style>#f6 .d2-3529395100 .text-bold{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-weight:700}#f6 .d2-3529395100 .text-italic{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-style:italic}#f6 .shape{shape-rendering:geometricPrecision;stroke-linejoin:round}#f6 .connection{stroke-linecap:round;stroke-linejoin:round}#f6 .d2-3529395100 .fill-N2{fill:#676C7E}#f6 .d2-3529395100 .fill-N7{fill:#FFFFFF}#f6 .d2-3529395100 .stroke-B2{stroke:#0D32B2}#f6 .appendix text.text{fill:#0A0F25}</style><g class="cHI="><g class="shape"><rect x="139" y="0" width="159" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="218.5" y="35.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="218.5" dy="0">PR opens</tspan><tspan x="218.5" dy="14.333333">e.g. a 1,400-line</tspan><tspan x="218.5" dy="14.333333">agent-authored diff</tspan></text></g><g class="cmV2aWV3"><g class="shape"><rect x="94" y="188" width="250" height="101" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="219" y="223.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="219" dy="0">AI reviewer — first pass</tspan><tspan x="219" dy="14">on 100% of PRs</tspan><tspan x="219" dy="14">semantic summary + risk score</tspan><tspan x="219" dy="14">what changed · what it affects · risk</tspan></text></g><g class="YWdlbnQ="><g class="shape"><rect x="35" y="417" width="191" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="130.5" y="452.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="130.5" dy="0">Authoring agent</tspan><tspan x="130.5" dy="14.333333">responds to each finding,</tspan><tspan x="130.5" dy="14.333333">pushes updates</tspan></text></g><g class="dHJp"><g class="shape"><rect x="286" y="417" width="274" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="423" y="452.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="423" dy="0">Risk triage</tspan><tspan x="423" dy="14.333333">files touched · churn · coverage change ·</tspan><tspan x="423" dy="14.333333">agent-authored · business impact</tspan></text></g><g class="ZGVj"><g class="shape"><path d="M 300 731 L 230 677 L 299 621 L 371 675 L 300 731 Z " stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="300" y="674" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="300" dy="0">low or</tspan><tspan x="300" dy="15">high risk?</tspan></text></g><g class="bG93"><g class="shape"><rect x="328" y="847" width="218" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="437" y="882.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="437" dy="0">Auto-merge lane</tspan><tspan x="437" dy="14.333333">green checks · docs/tests only</tspan><tspan x="437" dy="14.333333">in low-criticality modules</tspan></text></g><g class="aGlnaA=="><g class="shape"><rect x="58" y="847" width="210" height="88" rx="8" stroke="#b91c1c" fill="#fef2f2" style="stroke-width:2;"/></g><text x="163" y="882.5" fill="#7f1d1d" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="163" dy="0">Strongest reviewer ·</tspan><tspan x="163" dy="14.333333">two human approvals</tspan><tspan x="163" dy="14.333333">auth · payments · migrations</tspan></text></g><g class="bWVyZ2Vk"><g class="shape"><rect x="188" y="1035" width="224" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="300" y="1070.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="300" dy="0">Merged</tspan><tspan x="300" dy="14.333333">humans see only the escalation</tspan><tspan x="300" dy="14.333333">summary and the risk score</tspan></text></g><g class="d2Vla2x5"><g class="shape"><rect x="431" y="628" width="232" height="97" rx="8" stroke="#64748b" fill="#f8fafc" style="stroke-width:2;"/></g><text x="547" y="662.5" fill="#0f172a" class="text-bold" style="text-anchor:middle;font-size:12px"><tspan x="547" dy="0">Weekly attention-vs-risk view</tspan><tspan x="547" dy="13">82% of review hours → the 12%</tspan><tspan x="547" dy="13">high-risk PRs; misroute rate rising</tspan><tspan x="547" dy="13">→ recalibrate scoring, not decisions</tspan></text></g><g class="KHByIC0mZ3Q7IHJldmlldylbMF0="><marker id="mk-3529395100-1jj6lql_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#374151" class="connection" stroke-width="2"/></marker><path d="M 218.5 90 C 218.5 128 218.5 148 218.5 184" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3529395100-1jj6lql_)" mask="url(#d2-3529395100)"/></g><g class="KHJldmlldyAtJmd0OyBhZ2VudClbMF0="><marker id="mk-3529395100-1qo4dyf_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#1e40af" class="connection" stroke-width="2"/></marker><path d="M 218.5 291 C 218.5 340.200012 208.100006 365.799988 169.02237 413.895544" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3529395100-1qo4dyf_)" mask="url(#d2-3529395100)"/><text x="211" y="364" fill="#1e3a8a" class="text-italic" style="text-anchor:middle;font-size:12px">findings + suggested fixes</text></g><g class="KGFnZW50IC0mZ3Q7IHJldmlldylbMF0="><path d="M 98.866943 415.351916 C 64.800003 365.799988 74.199997 340.200012 143.728148 291.301083" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:6,5.919384;" marker-end="url(#mk-3529395100-1qo4dyf_)" mask="url(#d2-3529395100)"/><text x="74" y="338" fill="#1e3a8a" class="text-italic" style="text-anchor:middle;font-size:12px"><tspan x="74" dy="0">iterate until</tspan><tspan x="74" dy="14">reviewers satisfied</tspan></text></g><g class="KHJldmlldyAtJmd0OyB0cmkpWzBd"><path d="M 310.743968 289.97907 C 400.200012 340.200012 423 365.799988 423 413" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3529395100-1jj6lql_)" mask="url(#d2-3529395100)"/><text x="391.5" y="340" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px">risk score</text></g><g class="KHRyaSAtJmd0OyBkZWMpWzBd"><path d="M 367.959957 506.276036 C 313.5 551.400024 299.600006 574.599976 299.965519 617.000149" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3529395100-1jj6lql_)" mask="url(#d2-3529395100)"/></g><g class="KGRlYyAtJmd0OyBsb3cpWzBd"><path d="M 336.540789 706.275135 C 416.200012 772.200012 436.5 800.599976 436.5 843" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3529395100-1jj6lql_)" mask="url(#d2-3529395100)"/><text x="406.5" y="769" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px">low</text></g><g class="KGRlYyAtJmd0OyBoaWdoKVswXQ=="><marker id="mk-3529395100-1ir51r7_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#b91c1c" class="connection" stroke-width="2"/></marker><path d="M 263.460484 705.276672 C 183 772 162.5 800.599976 162.5 843" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3529395100-1ir51r7_)" mask="url(#d2-3529395100)"/><text x="193" y="768" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px">high</text></g><g class="KGxvdyAtJmd0OyBtZXJnZWQpWzBd"><path d="M 436.5 937 C 436.5 975 421.899994 995 366.80012 1032.739644" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3529395100-1jj6lql_)" mask="url(#d2-3529395100)"/></g><g class="KGhpZ2ggLSZndDsgbWVyZ2VkKVswXQ=="><path d="M 162.5 937 C 162.5 975 177.100006 995 232.19988 1032.739644" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-3529395100-1jj6lql_)" mask="url(#d2-3529395100)"/></g><g class="KHRyaSAtJmd0OyB3ZWVrbHkpWzBd"><marker id="mk-3529395100-xsofa1_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#64748b" class="connection" stroke-width="2"/></marker><path d="M 478.040043 506.276036 C 532.5 551.400024 546.5 575.900024 546.5 623.5" stroke="#64748b" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:6,5.919384;" marker-end="url(#mk-3529395100-xsofa1_)" mask="url(#d2-3529395100)"/><text x="534" y="558" fill="#475569" class="text-italic" style="text-anchor:middle;font-size:12px">calibration</text></g><mask id="d2-3529395100" maskUnits="userSpaceOnUse" x="-72" y="-101" width="836" height="1325"><rect x="-72" y="-101" width="836" height="1325" fill="white"/><rect x="146" y="352" width="130" height="16" fill="black"/><rect x="26" y="326" width="96" height="28" fill="black"/><rect x="366" y="328" width="51" height="16" fill="black"/><rect x="395" y="757" width="23" height="16" fill="black"/><rect x="180" y="756" width="26" height="16" fill="black"/><rect x="505" y="546" width="58" height="16" fill="black"/></mask></svg></svg>
<figcaption><strong>Figure 6.</strong> PR pipeline (candidates 8 + 9): AI reviewer with semantic summary and risk score, authoring-agent loop, low-risk auto-merge lane versus high-risk escalation to the strongest reviewer, and the weekly attention-vs-risk view.</figcaption>
</figure>

### 10. Provenance and lineage tracking of AI-generated changes
Mark which changes were AI-generated, by which tool and model, at the commit level (trailers such as "Co-authored-by: Claude" or "🤖 Generated with Claude Code"), extending to build attestations (SLSA/in-toto) and an AI bill of materials for dependencies and generated artifacts.

**Pattern match:** P3 (a codified standard) + the Model-Card logic of structured, checkable claims + SR 11-7's inventory-before-validation.

**Stub/extrapolation:** Require a machine-readable trailer on every commit stating author kind (human/agent), tool, and model version. Use it to enforce differentiated policy — e.g., no auto-merge for agent-only changes to critical paths, or a higher review tier for code from less-validated models. Query history to find which tool/model produced code that later caused incidents; you cannot validate models you cannot inventory.

**Background.** Provenance tracking records which change was produced by whom: at the commit level, git trailers — metadata lines in the commit message such as "Co-authored-by: Claude" or a "🤖 Generated with Claude Code" footer — state author kind, tool, and model version, and a commit hook can require them. At the build level, two open specifications make claims machine-verifiable: SLSA (Supply-chain Levels for Software Artifacts; [slsa.dev](https://slsa.dev)) defines Build levels L1–L3 of increasing trust in the build platform and requires signed provenance attestations describing how an artifact was built; in-toto is a supply-chain framework and attestation format in which each step's actor signs a statement of what they did, so a consumer can verify every step of how software was produced. A bill of materials (SBOM) inventories an artifact's components; an AI bill of materials extends the inventory to generated artifacts and AI-touched dependencies. The documentation pattern comes from Model Cards (Mitchell et al., FAT* 2019): when full traceability is impossible, make structured, checkable claims about each artifact instead.

**Concrete example.** A pre-commit hook rejects any commit without a trailer stating author kind (human/agent), tool, and model version; CI policy then reads those trailers: agent-only commits touching paths under critical/ cannot auto-merge, and commits from a less-validated model are routed to a higher review tier. After an incident, the team queries the trailer index and finds the faulty parser was generated by tool X with model Y in March, feeding that into model-selection policy. Release builds emit SLSA Build L2 provenance (a signed attestation from the hosted build platform) for the container image and an in-toto envelope for each pipeline step.

**Example artifact.**

`
`
`
t
e
x
t


C
o
-
a
u
t
h
o
r
e
d
-
b
y
:
 
a
g
e
n
t
:
 
r
e
f
a
c
t
o
r
-
b
o
t
 
<
b
o
t
@
e
x
a
m
p
l
e
.
i
n
v
a
l
i
d
>


A
I
-
A
s
s
i
s
t
e
d
-
B
y
:
 
c
o
d
i
n
g
 
a
g
e
n
t
,
 
m
o
d
e
l
 
M
,
 
s
e
s
s
i
o
n
 
S


T
o
o
l
:
 
s
p
e
c
-
k
i
t
 
t
a
s
k
 
T
-
2
0
7


S
i
g
n
e
d
-
o
f
f
-
b
y
:
 
h
u
m
a
n
 
r
e
v
i
e
w
e
r
 
<
h
u
m
a
n
@
e
x
a
m
p
l
e
.
i
n
v
a
l
i
d
>


$
 
c
o
s
i
g
n
 
v
e
r
i
f
y
-
a
t
t
e
s
t
a
t
i
o
n
 
-
-
t
y
p
e
 
s
l
s
a
p
r
o
v
e
n
a
n
c
e
1
 
i
m
a
g
e
@
s
h
a
2
5
6
:
.
.
.


`
`
`

**Named frameworks and tooling.** [cosign](https://github.com/sigstore/cosign) (≈6.5k stars, push 2026-12-06; the Python sigstore client ≈3.3M PyPI downloads/month), [in-toto](https://in-toto.io) with its Attestation Framework (≈406 stars, push 2026-12-07; ≈102k PyPI downloads/month), and the [SLSA specification v1.0](https://slsa.dev/spec/v1.0/). Caution: slsa-github-generator is marked archived on GitHub despite a 2026-12-02 push — flag before adopting.

**Sources.** SLSA, "SLSA specification v1.0," [slsa.dev/spec/v1.0/](https://slsa.dev/spec/v1.0/) (Build levels L1–L3, provenance requirements; accessed 2026). in-toto, "Specifications," [in-toto.io/docs/specs/](https://in-toto.io/docs/specs/), and the in-toto Attestation Framework, [github.com/in-toto/attestation](https://github.com/in-toto/attestation) (Statement/Predicate/Envelope layers; accessed 2026). Margaret Mitchell, Simone Wu, Andrew Zaldivar, et al., "Model Cards for Model Reporting," FAT* 2019 (arXiv:1810.03993). GitHub Docs, "Creating a commit with multiple authors," [docs.github.com](https://docs.github.com) (the Co-authored-by trailer convention; accessed 2026).

### 11. Golden/representative test suites and agentic regression journeys
A curated suite of representative user journeys and golden scenarios every change must pass; current tools (CodeRabbit Verify) generate journeys from the codebase and PR diff, run them against the real application, and capture recordings, screenshots, and logs as evidence.

**Pattern match:** P5 (behavioral testing instead of inspection) + P4 (scoring against actual runtime behavior).

**Stub/extrapolation:** Build a golden journey suite covering the top user paths and run it on every PR that touches those paths. When a journey fails, hand the evidence bundle (recording, logs, relevant diff) to the authoring agent for a fix loop. Review the suite's representativeness periodically, because agents will otherwise optimize for exactly what is tested and nothing more.

**Background.** A golden suite is a curated set of representative scenarios the product must pass — "golden" in the sense of a reference standard, as in golden-master testing, where recorded outputs are the baseline — and agentic regression journeys extend it by generating those scenarios automatically: CodeRabbit Verify analyzes the codebase and a PR diff, proposes user journeys (the user's goal, steps, expected outcomes) for human review, runs them against the running application in an isolated sandbox, and captures recordings, screenshots, and logs as evidence of each result. Before AI-generated code, end-to-end regression suites were hand-written and pruned slowly, and functional bugs were found by human QA clicking through the app; the technique here automates that first testing pass and hands failures back to the authoring agent with evidence attached. OpenAI's harness team runs a related loop: an agent given a bug prompt reproduces the failure, records a video demonstrating it, implements the fix, and records a second video demonstrating the resolution.

**Concrete example.** An agent PR changes the checkout discount flow; Verify generates four scenarios — "apply SAVE20 at checkout," "keep the discount after refresh," "reject an invalid coupon," "confirm the charge matches the discounted total" — and two fail: the confirmation screen shows $80 but the recorded charge is $100. The evidence bundle (recording, screenshots, logs, and the relevant diff) is sent to the authoring agent for a fix loop; the PR is blocked until the journeys pass or a human reviews and accepts the failure. A blocked or incomplete check is reported separately from an application bug, so an environment problem is never mistaken for a pass.

**Example artifact.**

`
`
`
t
s


t
e
s
t
(
"
c
h
e
c
k
o
u
t
 
j
o
u
r
n
e
y
,
 
t
i
e
r
 
1
"
,
 
a
s
y
n
c
 
(
{
 
p
a
g
e
 
}
)
 
=
>
 
{


 
 
a
w
a
i
t
 
p
a
g
e
.
g
o
t
o
(
"
/
c
h
e
c
k
o
u
t
"
)
;
 
 
 
 
 
 
 
 
 
 
 
 
 
 
/
/
 
t
r
a
c
e
 
+
 
v
i
d
e
o
 
k
e
p
t
 
a
s
 
e
v
i
d
e
n
c
e


 
 
a
w
a
i
t
 
b
u
y
F
l
o
w
.
w
i
t
h
P
r
o
r
a
t
i
o
n
(
)
;
 
 
 
 
 
 
 
 
 
 
 
 
 
/
/
 
s
h
a
r
e
d
 
j
o
u
r
n
e
y
 
o
b
j
e
c
t


 
 
a
w
a
i
t
 
e
x
p
e
c
t
(
p
a
g
e
.
g
e
t
B
y
T
e
s
t
I
d
(
"
r
e
f
u
n
d
-
s
u
m
m
a
r
y
"
)
)
.
t
o
C
o
n
t
a
i
n
T
e
x
t
(
"
p
r
o
r
a
t
e
d
"
)
;


}
)
;


`
`
`

**Named frameworks and tooling.** [Playwright](https://playwright.dev) (≈102k stars, push 2026-12-06; ≈747M npm downloads/month) and [Cypress](https://www.cypress.io) (≈51.1k stars, push 2026-12-07; ≈30.4M npm downloads/month) carry the journey runs; agentic journey generation from codebase and diff: [CodeRabbit Verify](https://coderabbit.ai/verify) (closed; usage unverified).

**Sources.** CodeRabbit, "CodeRabbit Verify: Agentic application testing and AI QA," [coderabbit.ai/verify](https://coderabbit.ai/verify) (accessed 2026; journey generation from codebase and PR diff, recordings/screenshots/logs, findings sent to the coding agent); CodeRabbit Docs, [docs.coderabbit.ai](https://docs.coderabbit.ai). Ryan Lopopolo (OpenAI), "Harness engineering," [openai.com](https://openai.com), 11 February 2026, section "Increasing levels of autonomy" (reproduce, record video, fix, record resolution).

### 12. Per-change ephemeral runtime with agent-queryable observability
Give each change its own bootable instance of the application with its own logs, metrics, and traces, exposed via query APIs (LogQL, PromQL, TraceQL), so the change's behavior is observed directly instead of inferred from code. OpenAI's team boots the app per git worktree and wires Chrome DevTools Protocol into the agent runtime.

**Pattern match:** P4 (continuous scoring against reality) + the transponder pattern (the system reports its own state on a standard channel).

**Stub/extrapolation:** Stand up a per-change ephemeral observability stack (OpenAI used Vector fanning out to Victoria logs/metrics/traces) and give the verifying agent query access plus UI-driving tools. Prompts like "no span in these four critical journeys exceeds two seconds" become checkable by the agent itself, so verification happens against runtime behavior rather than code inspection.

**Background.** Observability is the ability to infer a system's internal state from the signals it emits — logs (discrete events), metrics (numbers over time), traces (causally linked request paths) — and the three query languages named here come from the Grafana ecosystem: PromQL (the Prometheus query language for time-series metrics), LogQL (Grafana Loki's log query language, based on PromQL), and TraceQL (Grafana Tempo's query language for selecting spans and traces). Vector is an open-source observability data pipeline written in Rust that collects, transforms, and routes logs, metrics, and traces (maintained by Datadog's open-source team); VictoriaLogs, VictoriaMetrics, and VictoriaTraces are the open-source storage databases for logs, metrics, and traces in the VictoriaMetrics ecosystem (together "VictoriaStack"). An ephemeral environment is a full instance of the application booted per change and torn down when the change completes; OpenAI's harness makes the app bootable per git worktree (git's mechanism for checking out multiple working trees of one repository) and wires the Chrome DevTools Protocol (CDP — the JSON-based remote-debugging protocol Chrome DevTools uses to instrument, inspect, and drive Chromium-based browsers) into the agent runtime, so agents can take DOM snapshots, screenshots, and navigate the UI. Before AI code, per-PR preview environments existed in platform engineering; what is new is giving verifying agents query access so they check their own work against runtime behavior instead of inferring behavior from code.

**Concrete example.** An agent works on worktree wt-pr-482; the per-worktree stack boots the application plus Vector fanning out to VictoriaLogs, VictoriaMetrics, and VictoriaTraces, and the verifying agent queries it directly: "no span in these four critical journeys exceeds two seconds" becomes a TraceQL check, and "service startup completes in under 800ms" becomes a metrics check. The agent drives the UI over CDP, reproduces a reported bug, captures before/after screenshots, fixes the code, restarts, and re-runs the journeys; if a check fails, the failing query and its result go to the authoring agent as an observed behavior rather than a review opinion. If the instance fails to boot, verification is silently disabled for that PR — so boot success is itself a monitored signal, with failure flagged for human check.

**Example artifact.**

`
`
`
t
e
x
t


$
 
p
r
e
v
i
e
w
 
b
o
o
t
:
 
p
r
-
2
4
1
7
 
(
e
p
h
e
m
e
r
a
l
,
 
9
0
s
 
T
T
L
,
 
t
o
r
n
 
d
o
w
n
 
o
n
 
m
e
r
g
e
)


L
o
g
Q
L
:
 
 
 
 
{
n
a
m
e
s
p
a
c
e
=
"
p
r
-
2
4
1
7
"
}
 
|
~
 
"
p
r
o
r
a
t
e
"


P
r
o
m
Q
L
:
 
 
 
r
a
t
e
(
h
t
t
p
_
r
e
q
u
e
s
t
s
_
t
o
t
a
l
{
n
s
=
"
p
r
-
2
4
1
7
"
,
c
o
d
e
=
~
"
5
.
.
"
}
[
5
m
]
)
 
=
=
 
0


a
g
e
n
t
 
q
u
e
r
y
:
 
d
i
d
 
t
h
e
 
g
r
a
c
e
-
p
e
r
i
o
d
 
p
a
t
h
 
l
o
g
 
t
h
e
 
p
r
o
r
a
t
e
d
 
a
m
o
u
n
t
?


`
`
`

**Named frameworks and tooling.** [Vector](https://vector.dev) (≈23.1k stars, push 2026-12-04) and VictoriaMetrics / VictoriaLogs (≈18.4k and ≈2.6k stars, pushes 2026-12-05 and 2026-12-06) for the pipeline and storage; [mcp-grafana](https://github.com/grafana/mcp-grafana) (≈3.7k stars, push 2026-12-07) packages agent-queryable observability as a product; the [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/) drives browsers (a protocol, no package statistics).

**Sources.** Ryan Lopopolo (OpenAI), "Harness engineering," [openai.com](https://openai.com), 11 February 2026 (per-worktree boot, CDP wiring, Vector fanning out to Victoria Logs/Metrics/Traces, LogQL and PromQL queries). Vector, [vector.dev](https://vector.dev), and [github.com/vectordotdev/vector](https://github.com/vectordotdev/vector) ("maintained by Datadog's Community Open Source Engineering team"; accessed 2026). Query languages: Grafana Labs, "Learn about query languages," [grafana.com/docs](https://grafana.com/docs) (accessed 2026); LogQL reference, [grafana.com/docs/loki/latest/query/](https://grafana.com/docs/loki/latest/query/); TraceQL reference, [grafana.com/docs/tempo/latest/traceql/](https://grafana.com/docs/tempo/latest/traceql/); Prometheus, "Querying basics" (PromQL), [prometheus.io/docs/prometheus/latest/querying/basics/](https://prometheus.io/docs/prometheus/latest/querying/basics/). Chrome DevTools Protocol viewer, [chromedevtools.github.io/devtools-protocol/](https://chromedevtools.github.io/devtools-protocol/); git, "git-worktree" documentation, [git-scm.com/docs/git-worktree](https://git-scm.com/docs/git-worktree); VictoriaMetrics, VictoriaLogs product page and VictoriaStack docs, [victoriametrics.com](https://victoriametrics.com) and [docs.victoriametrics.com](https://docs.victoriametrics.com) (accessed 2026).

### 13. Progressive delivery: feature flags, canary and shadow deployment, targeted chaos probes
Release a change to a small fraction of traffic or to shadow traffic first, behind a flag that allows instant rollback; inject faults in the canary environment to test behavior assumptions that no review could have caught.

**Pattern match:** P4 (continuous scoring against reality in production) + P7 (a backstop that limits damage when the model of correctness is wrong).

**Stub/extrapolation:** Require AI-authored changes to critical paths to ship behind a flag with a canary stage and automated rollback on error-rate or latency regression; run against shadow traffic before enabling. Schedule periodic fault injection (dependency timeouts, partial outages) on the modules with the highest recent agent churn, so assumptions about their behavior are tested continuously rather than during incidents.

**Background.** A feature flag (toggle) wraps a code path in a runtime switch so a change can be enabled, disabled, or rolled back without redeploying; a canary deployment releases the change to a small fraction of real traffic first and monitors it (the name comes from coal miners carrying canaries as early-warning devices); a shadow deployment runs the new version against a copy of production traffic without serving its responses to users; a chaos probe deliberately injects a fault — dependency timeout, partial outage — to test behavior assumptions in a controlled setting. All four practices come from site reliability engineering and predate AI code: feature toggles were catalogued by Pete Hodgson on [martinfowler.com](https://martinfowler.com) (2017), canary release by Danilo Sato (2014), and deliberate fault injection was popularized as chaos engineering by Netflix's Chaos Monkey (2010–2011) and formalized in Rosenthal et al.'s O'Reilly book (2017). For AI-authored changes they serve as P7-style backstops: when the model of correctness is wrong, exposure limits and fast rollback bound the damage.

**Concrete example.** An agent-authored change to the payment webhook handler ships behind flag payment_webhook_v2: first a shadow stage mirrors 100% of production traffic and compares responses — a 0.02% mismatch on a retry-idempotency header is found and fixed before real traffic; then a canary on 5% of traffic for two hours shows error rate 0.4% against a 0.1% baseline, and the automated rollback flips the flag off within a minute. A weekly chaos probe injects three-second timeouts into the payment-provider dependency, targeting the module with the highest agent churn over the last 30 days; a probe that reveals a wrong assumption feeds the finding back into the spec and conformance rules.

**Example artifact.**

`
`
`
y
a
m
l


f
l
a
g
s
:


 
 
-
 
k
e
y
:
 
r
e
f
u
n
d
-
p
r
o
r
a
t
i
o
n


 
 
 
 
s
t
a
g
e
s
:
 
c
a
n
a
r
y
(
5
%
 
c
o
h
o
r
t
,
 
2
4
h
)
 
-
>
 
s
h
a
d
o
w
(
1
0
0
%
 
c
o
m
p
a
r
e
)
 
-
>
 
f
u
l
l


 
 
 
 
r
o
l
l
b
a
c
k
:
 
a
u
t
o
m
a
t
i
c
 
w
h
e
n
 
e
r
r
o
r
 
r
a
t
e
 
>
 
1
%
 
o
v
e
r
 
1
0
m


c
h
a
o
s
 
p
r
o
b
e
:
 
k
i
l
l
 
t
h
e
 
i
n
v
o
i
c
e
-
d
b
 
r
e
p
l
i
c
a
 
d
u
r
i
n
g
 
c
a
n
a
r
y
 
o
n
l
y


`
`
`

**Named frameworks and tooling.** Flags: [Unleash](https://getunleash.io) (≈14.4k stars, push 2026-12-07), [Flagsmith](https://flagsmith.com) (≈10.6k stars; ≈456k npm downloads/month), the vendor-neutral [OpenFeature](https://openfeature.dev) API (spec ≈1.3k stars; web-sdk ≈6.7M npm downloads/month), and the closed leader [LaunchDarkly](https://launchdarkly.com) (usage unverified). Progressive delivery: [Argo Rollouts](https://argoproj.github.io/rollouts/) (≈3.6k stars, push 2026-12-07) and [Flagger](https://flagger.app) (≈5.4k stars). Chaos: [Chaos Mesh](https://chaos-mesh.org) (≈8.0k stars, push 2026-12-07) and [Chaos Toolkit](https://chaostoolkit.org) (≈2.0k stars; ≈33k PyPI downloads/month).

**Sources.** Pete Hodgson, "Feature Toggles (aka Feature Flags)," [martinfowler.com](https://martinfowler.com), 9 October 2017, [https://martinfowler.com/articles/feature-toggles.html](https://martinfowler.com/articles/feature-toggles.html) (includes the canary-release usage with a 1% cohort). Danilo Sato, "Canary Release," [martinfowler.com](https://martinfowler.com) bliki, 25 June 2014, [https://martinfowler.com/bliki/CanaryRelease.html](https://martinfowler.com/bliki/CanaryRelease.html) (name origin; IMVU's cluster immune system as automatic rollback). Casey Rosenthal, Lorin Hochstein, Aaron Blohowiak, Nora Jones, Ali Basiri, "Chaos Engineering," O'Reilly, 2017, [https://www.oreilly.com/content/chaos-engineering/](https://www.oreilly.com/content/chaos-engineering/) (Principles of Chaos; Netflix history); Netflix Tech Blog, "The Netflix Simian Army," 19 July 2011, [netflixtechblog.com/the-netflix-simian-army-16e57fbab116](https://netflixtechblog.com/the-netflix-simian-army-16e57fbab116) (Chaos Monkey, Latency Monkey).

<figure>
<svg xmlns="http://www.w3.org/2000/svg" data-d2-version="v0.10.1" preserveAspectRatio="xMinYMin meet" viewBox="0 0 805 1128" id="f7" width="100%" style="max-width:100%;height:auto" role="img" aria-label="Progressive delivery: shadow traffic, canary on a small percent of real traffic, full exposure, automated rollback trigger on error-rate or latency regression, chaos probes on the highest-churn modules"><title>Progressive delivery — candidate 13</title><svg class="d2-2559159780 d2-svg" width="805" height="1128" viewBox="-101 -101 805 1128"><rect x="-101" y="-101" width="805" height="1128" fill="#FFFFFF" class=" fill-N7" stroke-width="0"/><style>#f7 .d2-2559159780 .text-bold{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-weight:700}#f7 .d2-2559159780 .text-italic{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-style:italic}#f7 .shape{shape-rendering:geometricPrecision;stroke-linejoin:round}#f7 .connection{stroke-linecap:round;stroke-linejoin:round}#f7 .d2-2559159780 .fill-N2{fill:#676C7E}#f7 .d2-2559159780 .fill-N7{fill:#FFFFFF}#f7 .d2-2559159780 .stroke-B2{stroke:#0D32B2}#f7 .appendix text.text{fill:#0A0F25}</style><g class="c2hhZG93X3N0YWdl"><g class="shape"><rect x="332" y="0" width="271" height="101" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="467.5" y="35.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="467.5" dy="0">Shadow stage</tspan><tspan x="467.5" dy="14">mirrors 100% of production traffic</tspan><tspan x="467.5" dy="14">responses never served to users</tspan><tspan x="467.5" dy="14">e.g. 0.02% header mismatch found first</tspan></text></g><g class="Y2FuYXJ5"><g class="shape"><rect x="299" y="229" width="221" height="101" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="409.5" y="264.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="409.5" dy="0">Canary</tspan><tspan x="409.5" dy="14">small % of real traffic (e.g. 5%)</tspan><tspan x="409.5" dy="14">monitored: error 0.4% vs</tspan><tspan x="409.5" dy="14">0.1% baseline</tspan></text></g><g class="ZnVsbA=="><g class="shape"><rect x="449" y="459" width="122" height="62" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="510" y="494.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px">Full exposure</text></g><g class="dHJpZ2dlcg=="><g class="shape"><rect x="226" y="446" width="163" height="88" rx="8" stroke="#b91c1c" fill="#fef2f2" style="stroke-width:2;"/></g><text x="307.5" y="481.5" fill="#7f1d1d" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="307.5" dy="0">Regression detected</tspan><tspan x="307.5" dy="14.333333">error-rate or latency</tspan><tspan x="307.5" dy="14.333333">above baseline</tspan></text></g><g class="cm9sbGJhY2s="><g class="shape"><rect x="196" y="634" width="224" height="88" rx="8" stroke="#b91c1c" fill="#fef2f2" style="stroke-width:2;"/></g><text x="308" y="669.5" fill="#7f1d1d" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="308" dy="0">Automated rollback</tspan><tspan x="308" dy="14.333333">flag flipped off within a minute</tspan><tspan x="308" dy="14.333333">no redeploy needed</tspan></text></g><g class="ZmxhZw=="><g class="shape"><rect x="201" y="838" width="214" height="88" rx="8" stroke="#64748b" fill="#f8fafc" style="stroke-width:2;"/></g><text x="308" y="873.5" fill="#0f172a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="308" dy="0">Feature flag</tspan><tspan x="308" dy="14.333333">instant rollback — the change</tspan><tspan x="308" dy="14.333333">is a runtime switch</tspan></text></g><g class="Y2hhb3M="><g class="shape"><rect x="16" y="0" width="221" height="101" rx="8" stroke="#64748b" fill="#f8fafc" style="stroke-width:2;"/></g><text x="126.5" y="35.5" fill="#0f172a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="126.5" dy="0">Periodic chaos probes</tspan><tspan x="126.5" dy="14">inject faults (timeouts, partial</tspan><tspan x="126.5" dy="14">outages) on the modules with</tspan><tspan x="126.5" dy="14">the highest recent agent churn</tspan></text></g><g class="ZmVlZHM="><g class="shape"><rect x="0" y="237" width="179" height="85" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="89.5" y="271.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:12px"><tspan x="89.5" dy="0">Wrong assumption found</tspan><tspan x="89.5" dy="13.333333">feeds back into the spec</tspan><tspan x="89.5" dy="13.333333">and conformance rules</tspan></text></g><g class="KHNoYWRvd19zdGFnZSAtJmd0OyBjYW5hcnkpWzBd"><marker id="mk-2559159780-1jj6lql_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#374151" class="connection" stroke-width="2"/></marker><path d="M 467 103 C 467 152.199997 460.600006 177.800003 436.788855 225.422291" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2559159780-1jj6lql_)" mask="url(#d2-2559159780)"/><text x="463" y="172" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px">mismatches fixed</text></g><g class="KGNhbmFyeSAtJmd0OyBmdWxsKVswXQ=="><marker id="mk-2559159780-1qo4dyf_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#1e40af" class="connection" stroke-width="2"/></marker><path d="M 457.612837 331.463788 C 499.450012 376.399994 510.25 402.200012 510.25 455" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2559159780-1qo4dyf_)" mask="url(#d2-2559159780)"/><text x="503.5" y="390" fill="#1e3a8a" class="text-italic" style="text-anchor:middle;font-size:12px">steady metrics</text></g><g class="KGNhbmFyeSAtJmd0OyB0cmlnZ2VyKVswXQ=="><marker id="mk-2559159780-1ir51r7_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#b91c1c" class="connection" stroke-width="2"/></marker><path d="M 360.387163 331.463788 C 318.549988 376.399994 307.75 399.600006 307.75 442" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:8,7.892511;" marker-end="url(#mk-2559159780-1ir51r7_)" mask="url(#d2-2559159780)"/><text x="316.5" y="384" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px">monitoring</text></g><g class="KHRyaWdnZXIgLSZndDsgcm9sbGJhY2spWzBd"><path d="M 307.75 536 C 307.75 574 307.75 594 307.75 630" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2559159780-1ir51r7_)" mask="url(#d2-2559159780)"/></g><g class="KHJvbGxiYWNrIC0mZ3Q7IGZsYWcpWzBd"><path d="M 307.75 724 C 307.75 768.400024 307.75 791.599976 307.75 834" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:8,7.892511;" marker-end="url(#mk-2559159780-1ir51r7_)" mask="url(#d2-2559159780)"/><text x="307.5" y="784" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px">flips</text></g><g class="KGNoYW9zIC0mZ3Q7IGNhbmFyeSlbMF0="><marker id="mk-2559159780-xsofa1_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#64748b" class="connection" stroke-width="2"/></marker><path d="M 184.503876 102.318467 C 241.399994 152.199997 273.200012 177.800003 338.791067 226.611957" stroke="#64748b" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:6,5.919384;" marker-end="url(#mk-2559159780-xsofa1_)" mask="url(#d2-2559159780)"/><text x="260" y="166" fill="#475569" class="text-italic" style="text-anchor:middle;font-size:12px"><tspan x="260" dy="0">targets highest-churn</tspan><tspan x="260" dy="14">modules</tspan></text></g><g class="KGNoYW9zIC0mZ3Q7IGZlZWRzKVswXQ=="><path d="M 108.90345 102.90896 C 93.5 152.199997 89.5 179.399994 89.5 233" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:6,5.919384;" marker-end="url(#mk-2559159780-1qo4dyf_)" mask="url(#d2-2559159780)"/></g><mask id="d2-2559159780" maskUnits="userSpaceOnUse" x="-101" y="-101" width="805" height="1128"><rect x="-101" y="-101" width="805" height="1128" fill="white"/><rect x="418" y="160" width="90" height="16" fill="black"/><rect x="465" y="378" width="77" height="16" fill="black"/><rect x="287" y="372" width="59" height="16" fill="black"/><rect x="295" y="772" width="25" height="16" fill="black"/><rect x="205" y="154" width="110" height="28" fill="black"/></mask></svg></svg>
<figcaption><strong>Figure 7.</strong> Progressive delivery (candidate 13): shadow traffic → canary → full exposure, with an automated rollback trigger on error-rate or latency regression and chaos probes on the highest-churn modules.</figcaption>
</figure>

### 14. Continuous autonomous audit agents
An agent that continuously monitors commits against a threat model, finds vulnerabilities and logic bugs, validates exploitability in a sandbox, and proposes patches for human review. OpenAI's Aardvark (now Codex Security) and CodeRabbit Security are products in this category; Aardvark reported 92% recall on golden repositories and notes that around 1.2% of commits introduce bugs.

**Pattern match:** P2 (verification as an independent automated process) + P5 (behavioral probing — it runs code to confirm a bug rather than only reading it).

**Stub/extrapolation:** Connect an audit agent to every repository and scan every merge against the repo's threat model. Require findings to be sandbox-validated before reaching a human, to keep false positives low. Benchmark the auditor on golden repositories with known injected faults, the way Aardvark is benchmarked, so the checker is itself checked.

**Background.** An audit agent continuously monitors commits against the repository's threat model — the documented statement of what the system defends, its attack surface, and against whom — finds vulnerabilities and logic bugs, validates exploitability in an isolated sandbox, and proposes patches for human review; the category is represented by OpenAI's Aardvark (announced 30 October 2025, powered by GPT-5; renamed Codex Security on 6 March 2026) and CodeRabbit Security/Secure (PR and repository scans with reachability, exploitability, and blast-radius checks that suppress false positives). Aardvark's post notes it does not rely on fuzzing or software composition analysis but reasons about code as a security researcher would — reading, writing and running tests — and reports 92% recall on "golden" repositories with known and synthetically introduced vulnerabilities, against a backdrop in which its testing found around 1.2% of commits introduce bugs. Before AI audit agents, this role was filled by manual security review and pattern-matching SAST scanners; the distinctive claims here are sandbox-validated findings (low false positives) and a benchmarked auditor (the checker is itself checked).

**Concrete example.** A merge adds an admin-only export endpoint; the audit agent finds a potential broken-access-control issue (one tenant reading another's export) and attempts it in a sandbox — the attempt returns 403, so the finding is suppressed as a false positive and never reaches a human. A different merge introduces a path traversal in a file parameter; the sandbox triggers it, and the agent attaches a Codex-generated patch for one-click human review. Quarterly, the team re-runs the auditor against a golden repository with 20 known injected faults: 18 detected (90% recall) is below the 92% benchmark, so recent findings are treated as suspect and the auditor is retuned before being trusted again.

**Example artifact.**

`
`
`
t
e
x
t


a
u
d
i
t
 
a
g
e
n
t
 
(
c
o
n
t
i
n
u
o
u
s
)
:
 
f
i
n
d
i
n
g
 
A
F
-
8
8


 
 
s
e
v
e
r
i
t
y
:
 
h
i
g
h
 
|
 
s
a
n
d
b
o
x
-
v
a
l
i
d
a
t
e
d
:
 
r
e
p
r
o
 
s
c
r
i
p
t
 
e
x
i
t
s
 
1
 
o
n
 
p
a
t
c
h
e
d
 
c
o
m
m
i
t


 
 
c
l
a
i
m
:
 
a
g
e
n
t
-
w
r
i
t
t
e
n
 
a
u
t
h
 
m
i
d
d
l
e
w
a
r
e
 
s
k
i
p
s
 
e
x
p
i
r
y
 
c
h
e
c
k
 
o
n
 
c
a
c
h
e
d
 
t
o
k
e
n
s


 
 
e
v
i
d
e
n
c
e
:
 
s
a
n
d
b
o
x
 
r
u
n
 
l
o
g
 
+
 
c
a
n
d
i
d
a
t
e
 
f
i
x
 
P
R
-
2
4
3
1


`
`
`

**Named frameworks and tooling.** [OpenAI Codex Security](https://openai.com/index/introducing-aardvark/) (announced as Aardvark 2025-10-30, renamed 2026-03-06; harness open-sourced 2026-07-28 as [openai/codex-security](https://github.com/openai/codex-security), ≈14.6k stars, push 2026-12-07; ≈753k npm downloads/month), [CodeQL](https://codeql.github.com) (≈10.5k stars, push 2026-12-07), Semgrep (see technique 4), and [CodeRabbit Security](https://coderabbit.ai/secure) (closed; usage unverified).

**Sources.** OpenAI, "Introducing Aardvark: OpenAI's agentic security researcher," [openai.com](https://openai.com), 30 October 2025, [https://openai.com/index/introducing-aardvark/](https://openai.com/index/introducing-aardvark/) (analysis → commit scanning → validation → patching pipeline; 92% recall on golden repositories; ~1.2% of commits introduce bugs; 6 March 2026 update: now Codex Security). CodeRabbit, "CodeRabbit Secure," [coderabbit.ai/secure](https://coderabbit.ai/secure) (accessed 2026; reachability/exploitability/blast-radius verification, deep scans, merge blocking).

### 15. Garbage-collection agents and golden-principle enforcement
Periodic background agents scan the codebase for drift — stale documentation, duplicated helpers, violations of codified principles — and open small targeted fix-up pull requests that can be reviewed in under a minute and auto-merged. OpenAI replaced a weekly manual "AI slop" cleanup ritual (20% of the week) with this, and runs doc-gardening agents against the knowledge base.

**Pattern match:** P4 (continuous scoring, run as a standing process) + P2 (automated verification).

**Stub/extrapolation:** Schedule weekly agent runs that check the codebase against the quality-grade document and tech-debt tracker, and let them open refactor-only PRs with a strict diff-size cap and auto-merge on green checks. Catch bad patterns daily rather than letting them spread for weeks; agents replicate existing patterns, including bad ones, so entropy control must be continuous, not periodic.

**Background.** The term borrows from garbage collection in programming languages — automatic reclamation of memory the program can no longer reach — and here names background agents that continuously scan the codebase for drift (stale documentation, duplicated helpers, violations of codified principles) and open small targeted fix-up PRs capped in diff size, reviewable in under a minute and auto-merged on green checks. OpenAI's harness team replaced a weekly manual "AI slop" cleanup ritual that consumed 20% of the week with recurring background Codex tasks that scan for deviations from "golden principles," update quality grades, and open targeted refactoring PRs; a separate doc-gardening agent keeps the knowledge base true. The underlying concern predates AI code: the technical-debt metaphor — cruft that makes future changes more expensive, coined by Ward Cunningham and described by Martin Fowler — argues for paying down cruft continuously in small increments rather than in painful bursts, and because agents replicate existing patterns including bad ones, the cleanup has to be a standing process rather than a scheduled ritual.

**Concrete example.** A weekly run finds fourteen copies of a date-formatting helper — each domain's agent copied the first one it saw — and opens three PRs: one consolidating the helper into the shared utility package (60-line diff, reviewed in under a minute, auto-merged on green checks), one deleting the now-unused copies, and one updating the quality-grade document's billing entry. A doc-gardening run separately flags an AGENTS.md pointer to a module that was renamed two weeks ago and opens a one-line fix-up PR. Violations found in human review become new scan rules, so the scans stay current as the codebase evolves.

**Example artifact.**

`
`
`
d
i
f
f


-
 
l
e
g
a
c
y
F
e
e
L
e
g
a
c
y
 
=
 
c
o
m
p
u
t
e
F
e
e
(
o
r
d
e
r
)
 
*
 
1
.
0
7
 
 
 
#
 
d
e
a
d
 
b
r
a
n
c
h
 
s
i
n
c
e
 
2
0
2
5


-
 
i
m
p
o
r
t
 
o
l
d
_
p
r
i
c
i
n
g
 
a
s
 
_
u
n
u
s
e
d


+
 
#
 
r
e
m
o
v
e
d
 
b
y
 
g
c
-
a
g
e
n
t
 
r
u
n
 
2
0
2
6
-
1
2
-
0
6
;
 
d
i
f
f
 
6
 
l
i
n
e
s
,
 
u
n
d
e
r
 
t
h
e
 
4
0
-
l
i
n
e
 
c
a
p


`
`
`

**Named frameworks and tooling.** [Renovate](https://docs.renovatebot.com) (≈23.4k stars, push 2026-12-07; ≈2.7M npm downloads/month) for dependency hygiene and [ossf/allstar](https://github.com/ossf/allstar) (≈1.5k stars, push 2026-12-01) for org-wide policy enforcement; the garbage-collection and doc-gardening agents themselves are internal OpenAI practice documented in the [harness engineering post](https://openai.com/index/harness-engineering/) (2026-02-11) — qualitative source only.

**Sources.** Ryan Lopopolo (OpenAI), "Harness engineering," [openai.com](https://openai.com), 11 February 2026, section "Entropy and garbage collection" (the Friday AI-slop ritual, golden principles, background cleanup tasks, doc-gardening agent). Martin Fowler, "Technical Debt," [martinfowler.com](https://martinfowler.com) bliki, 21 May 2019, [https://martinfowler.com/bliki/TechnicalDebt.html](https://martinfowler.com/bliki/TechnicalDebt.html) (the metaphor coined by Ward Cunningham; gradual pay-down). Birgitta Böckeler, "Harness Engineering — first thoughts," [martinfowler.com](https://martinfowler.com), 17 February 2026, [https://www.martinfowler.com/articles/exploring-gen-ai/harness-engineering-memo.html](https://www.martinfowler.com/articles/exploring-gen-ai/harness-engineering-memo.html) ("garbage collection" as a harness category).

### 16. Formal methods for critical invariants (TLA+, Alloy)
State critical properties as mathematical models and model-check them exhaustively; current practice uses LLMs to translate natural-language requirements into formal specs and to search for counterexamples.

**Pattern match:** P5 (behavioral testing taken to its limit — exhaustive checking of the state space instead of sampling) + P8 (mechanical rules).

**Stub/extrapolation:** Identify the few subsystems where a bug is catastrophic (concurrency protocols, money movement, access control) and require a TLA+ or Alloy model for any change to them. Use an LLM to draft the formal spec from the ADR and acceptance criteria; have humans review the model, which is small enough to hold, instead of the code. This is the highest-effort candidate and should be scoped to the smallest number of subsystems that pay for it.

**Background.** TLA+ is Leslie Lamport's formal specification language — untyped ZF set theory plus first-order logic plus temporal logic — in which a system is specified as a single mathematical formula (Init ∧ □Next ∧ Liveness) and the TLC model checker explores the state space to find violations, printing a minimal-length error trace; it is documented in Lamport's Specifying Systems (Addison-Wesley, 2002) and has been used at Amazon since 2011 to find design bugs that testing missed. Alloy is Daniel Jackson's "lightweight formal methods" language: designs are described as sets and relations, and the Alloy Analyzer compiles assertions to SAT and searches for counterexamples within a user-defined scope, on the small-scope hypothesis that most bugs have small counterexamples; it is documented in Software Abstractions (MIT Press, revised edition 2012). Model checking means exhaustively checking a property over a finite state space rather than sampling inputs as tests do; current practice uses LLMs to translate natural-language requirements into formal specs and to search for counterexamples, but the translated model inherits the producer's errors unless checked independently.

**Concrete example.** A change to the distributed lock service requires a TLA+ model under the scoped-subsystems rule; an LLM drafts the spec from ADR 0031 and the acceptance criteria, and a human reviews the 60-line model instead of the 800-line implementation. TLC finds a counterexample: a seven-step trace in which, after a network partition, two nodes both believe they hold the lock; the trace goes to the authoring agent as a precise defect report, the change is blocked, and the protocol is fixed and re-checked before merge. When requirements change, the spec is re-derived from the updated ADR and re-checked rather than hand-patched, and checker runtime is monitored because checking grows with the state space.

**Example artifact.**

`
`
`
t
l
a


N
o
L
o
s
t
M
s
g
s
 
=
=
 
<
>
[
]
(
C
a
r
d
i
n
a
l
i
t
y
(
S
e
n
d
e
r
!
M
e
s
s
a
g
e
s
)
 
*
 
C
a
r
d
i
n
a
l
i
t
y
(
S
e
n
d
e
r
!
P
r
o
c
S
e
t
)


 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
=
 
s
t
a
t
s
.
d
e
l
e
t
e
d
 
+
 
s
t
a
t
s
.
d
e
a
d
L
e
t
t
e
r
Q
u
e
u
e
)


T
H
E
O
R
E
M
 
S
p
e
c
 
=
>
 
N
o
L
o
s
t
M
s
g
s
 
 
 
(
*
 
m
o
d
e
l
-
c
h
e
c
k
e
d
 
b
e
f
o
r
e
 
i
m
p
l
e
m
e
n
t
a
t
i
o
n
 
e
x
i
s
t
s
 
*
)


`
`
`

**Named frameworks and tooling.** The [TLA+ toolset](https://github.com/tlaplus/tlaplus) (≈3.4k stars; v1.8.0 released 2026-12-06, with the TLC checker and PlusCal), [Apalache](https://github.com/apalache-mc/apalache) (symbolic checker; ≈650 stars, push 2026-12-06), the [Alloy Analyzer](https://alloytools.org) (≈900 stars; Alloy 6 with temporal model checking, v6.2.0 of 2025-01-09), and [Quint](https://github.com/quint-co/quint) (≈2.3k stars, push 2026-12-05).

**Sources.** Leslie Lamport, Specifying Systems: The TLA+ Language and Tools for Hardware and Software Engineers (Addison-Wesley, 2002), [www.lamport.org/tla/book.html](https://www.lamport.org/tla/book.html) (the TLC model checker chapter). Chris Newcombe, "Why Amazon Chose TLA+," ABZ 2014 (Springer), doi:[10.1007/978-3-662-43652-3_3](https://doi.org/10.1007/978-3-662-43652-3_3) (TLA+ at Amazon since 2011). Daniel Jackson, Software Abstractions: Logic, Language, and Analysis, revised edition (MIT Press, 2012), [softwareabstractions.org](https://softwareabstractions.org); Daniel Jackson, "Alloy: A Language and Tool for Exploring Software Designs," Communications of the ACM, September 2019.


## [Part III](#part-iii-per-technique-analysis) — Per-technique analysis

Sixteen candidate techniques, analyzed in the order of [Part II](#part-ii-candidate-techniques). The framing throughout: the engineer's job is no longer primarily writing code but staying in control of a stream of AI-generated change, and the failure mode is drift — the gap between what the system actually does and what any human can currently model, growing faster than checking capacity. For each technique: what higher-level understanding it gives engineers and when they see it, who decides its output must be acted on and how feedback returns to the AI's inputs, and which signals to watch with what healthy versus degraded states look like.

### 1. Executable specifications (BDD acceptance criteria with requirement traceability)

**1. Higher-level understanding.** The reviewable artifact is the scenario, not the implementation. GIVEN-WHEN-THEN blocks state behavior claims in plain language; the engineer reads the scenario diff on a PR, and CI executes the scenarios so conformance is checked mechanically instead of by reading. Numbered requirements tie scenarios to requirements, and commits cite the requirement they satisfy, so the traceability matrix answers "what is this change for, and is the claim true?" without holding the code in mind. During an incident the matrix is queryable: pick a requirement, get its scenarios, tests, and commits.

**2. Steering.** The merge gate is the steering mechanism: an AI change without a new or modified scenario is rejected, and the rejection text goes back to the authoring agent as its next instruction. Requirement IDs keep the spec directory load-bearing — agents cite them in tasks, tests, commits — so the spec stays the feed for the next generation. Treat "behavior changed without a scenario edit" as a review failure, and sweep monthly for commits citing stale requirement IDs.

**3. Monitoring.** (a) Trace coverage: share of merged changes citing a valid requirement ID; healthy is 100%; an untraced commit blocks merge and prompts a check for gate bypass. (b) Spec drift: scenarios unchanged while code in their scope changed → schedule reconciliation. (c) Scenario flake rate: rising flakes erode the gate's authority → fix or quarantine within the sprint. This is MOS-style output shrinkage: the scenario is to code what a surface-weather element is to raw gridpoint output.

### 2. Spec-driven development workflow (spec-kit, Kiro, Tessl)

**1. Higher-level understanding.** The spec directory in the repo is the human-scale picture of the system: requirements, design, and tasks per feature, plus a constitution of principles applying to every change. Engineers understand a subsystem by reading its spec instead of reconstructing intent from code; agents get the same documents as context. Provenance marks show which generated files were machine-written. Böckeler's evaluation is the constraint: verbose multi-file specs cost more to review than the code they describe, so specs stay small and scoped per change.

**2. Steering.** The workflow rule: behavior changes edit the spec before code; because the spec feeds agent context, the edit steers the next generation. Tooling (spec-kit, Kiro, Tessl scaffolding and per-phase checklists) enforces the sequence. Keep it current with a periodic code-spec agreement check that fails the build on disagreement, and a review of the constitution whenever tools or models change — principles agents silently violate are worse than none.

**3. Monitoring.** (a) Agreement check: pass means spec and code agree; failure blocks the merge and routes to the spec owner. (b) Spec review cost versus the code it describes: if the spec is larger or slower to review, split or shrink it. (c) Share of behavior changes with a spec edit preceding code: falling means the workflow is eroding. (d) Constitution violations in review: rising means the principles are unenforced or no longer fit. The constitution is the Railway Clearing House's decree in software: one standard fixed centrally so local deviation cannot erode it.

### 3. Architecture decision records plus a repo-local knowledge base

**1. Higher-level understanding.** docs/ becomes the system of record: an architecture map, product specs, execution plans, a tech-debt tracker, and per-domain quality grades, with AGENTS.md as a short table of contents. An ADR index lists every architectural decision with its rationale, so neither a new hire nor an agent reconstructs why the system looks the way it does. Quality grades turn decay into a visible trend: which domains are slipping, without reading their code.

**2. Steering.** Every AI PR that changes structure must append or update an ADR; the PR gate checks the index entry exists. Execution plans and tech debt are versioned artifacts, not chat transcripts — knowledge outside the repo is invisible to humans and agents alike. Agents read AGENTS.md and docs/ as working context, so keeping docs true is itself steering: a stale document propagates stale patterns into every subsequent generation. Doc-gardening runs ([technique 15 — cleanup agents](#15-garbage-collection-agents-and-golden-principle-enforcement)) keep the base fresh.

**3. Monitoring.** (a) Doc freshness: days since a document was touched versus days since its scope's code last changed; a widening gap dispatches a gardening run. (b) Quality-grade trend per domain: a drop triggers a focused review. (c) ADR completeness: structural PRs without an ADR or index entry fail the gate; count weekly. (d) Index reachability: share of ADRs linked from the index — orphaned records are inventory you cannot find. This is SR 11-7's inventory logic applied to architecture: you cannot challenge decisions you have not first listed.

### 4. Architecture conformance tooling and static analysis

**1. Higher-level understanding.** The top ten architectural rules — dependency directions, module boundaries, naming and size limits, "parse data shapes at the boundary" — are encoded as ArchUnit-style conformance tests and custom lints running on every PR. The engineer no longer scans diffs to spot a boundary violation; the build reports red or green against an explicit rule list, and lint errors carry remediation instructions. The rule list is itself a readable artifact of what the team considers structural law.

**2. Steering.** Violations are build failures, not review comments, so drift is caught at commit time instead of months later. Because a fixing agent reads the same lint message as a human, messages are written as instructions: what rule broke, where, and the conforming shape. When a principle changes, rule and tests update in the same PR. Extend the same to SAST so security and style rules are enforced identically. Every recurring incident becomes a candidate new rule — the rule set grows from observed drift, not taste.

**3. Monitoring.** (a) Violation count per rule: rising means the code is drifting or the rule is mis-specified — investigate which before tightening. (b) Waiver rate: rising means the rule is being routed around; fix the rule or the code, never silently add waivers. (c) False-positive reports: high counts erode trust → tune the rule. (d) Time-to-green after a violation: violations reaching merge means the gate is bypassed. This is the ATC separation-standard pattern: an explicit mechanical rule enforced by automated displays, so capacity grows without case-by-case human judgment.

### 5. Mutation testing as an admission gate for AI-written tests

**1. Higher-level understanding.** The mutation score is one checkable number on the question every agent-authored test raises: does this test actually constrain behavior? The tool (Pitest, Stryker, mutmut) injects faults into the code and measures the share the suite kills. The engineer sees the score on changed code plus a list of surviving mutants — each a concrete behavior the tests fail to catch. "The tests pass" becomes "87% of injected faults are detected, and here are the gaps."

**2. Steering.** The gate is explicit: the mutation score on changed code must meet a threshold before merge. Surviving mutants are fed back as seeds — the authoring agent's next task is to kill them — until the threshold holds or a human accepts the residue with a recorded reason. Scope mutation to changed code to keep runs affordable, and ratchet the threshold upward as the suite matures.

**3. Monitoring.** (a) Mutation score versus threshold: below threshold blocks merge; a plateau below threshold means the agent writes tests that pass but prove little → change the prompt or raise the bar. (b) Survivor categories: mutants clustering in one area point to an untested behavior class. (c) Runtime cost: creeping cost slows the gate → parallelize or narrow scope. (d) Post-merge defect rate in gated versus ungated modules: gated code still shipping bugs means the threshold is too low. Like the ENIAC forecasts — believed subjectively until reanalysis found persistence beat them — an agent-written suite needs an objective check before it is trusted.

### 6. Property-based testing at boundaries

**1. Higher-level understanding.** Instead of reviewing example-by-example cases, the engineer reviews an invariant: round-trip, idempotence, ordering, totality — stated once, then checked by the framework (Hypothesis, QuickCheck, fast-check) across hundreds of generated random inputs. For AI-written parsers, serializers, state machines, and data-boundary functions, the reviewable artifact is the invariant statement plus the framework's counterexamples. With "parse, don't validate" at module boundaries, malformed data from an agent-generated caller fails loudly at the edge instead of propagating.

**2. Steering.** Require property tests for every AI-written boundary function as a merge condition; the invariant text goes into the spec so it steers the next generation of code at that boundary. When a counterexample appears, the shrunk input goes to the authoring agent as a concrete bug report, not a vague review comment. Invariants evolve with the spec: when usage shows one is too strong or too weak, spec and property are edited together.

**3. Monitoring.** (a) Property coverage: share of boundary modules with stated invariants; a new uncovered boundary blocks merge. (b) Counterexample volume and resolution time: rising counts mean boundaries are degrading; an old unresolved counterexample means the gate is ignored. (c) Flaky generated cases: non-reproducible failures point to a bad generator or nondeterministic code → fix the harness. (d) Edge-rejection telemetry: malformed data should be rejected at boundaries in runtime logs. This is the deep-learning case's behavioral-testing move: with internal logic too large to inspect, check the system by attacking it with generated inputs rather than reading it.

### 7. Consumer-driven contract testing

**1. Higher-level understanding.** Each consumer declares the interactions it expects from a provider, and provider-side contract tests (Pact-style) verify them. The engineer's view of a service interface becomes a contract matrix — which consumers depend on which provider behaviors — instead of two codebases read in parallel. When agents modify both sides in separate PRs, silent drift becomes impossible: the machine holds the interface steady.

**2. Steering.** Contracts are required on every service interface agents edit; verification runs in the provider pipeline, so an agent "improving" an API fails the build if any consumer's contract breaks. The failure names the consumer and the interaction, giving the authoring agent what it needs to fix the code or propose a deliberate contract change. Contracts are versioned and edited through the same review as code; a deliberate consumer update is the steering signal the provider must honor.

**3. Monitoring.** (a) Contract pass rate in the provider pipeline: any failure blocks the deploy until provider and consumer reconcile. (b) Contracts broken in production despite green tests: a gap between contract and real traffic → widen the contract or add integration checks. (c) Staleness: interfaces with no contract update in months are flagged — an old contract may describe an interface nobody uses. (d) Coverage: share of agent-edited interfaces with contracts; uncovered interfaces drift first. This is the transponder pattern: each side automatically reports, on a standard channel, what it expects and does, replacing the manual cross-check two teams did by reading each other's code.

### 8. AI-assisted code review with agent-to-agent loops

**1. Higher-level understanding.** An AI reviewer (CodeRabbit, Greptile, Copilot code review, Graphite Diamond) takes the first pass on every PR, and the authoring agent iterates against it until reviewers are satisfied; humans see only escalations. The reviewer emits a semantic summary — what changed, what it affects, what the risk is — so a human triages a thousand-line diff in minutes. The bottleneck stays human attention: the reviewer's job is to shrink each PR to what it can hold.

**2. Steering.** Make AI review mandatory on 100% of PRs before any human sees it; configure escalation rules in the repo so they evolve with the codebase, not in a vendor default. Treat the reviewer as a model needing validation: track its false-positive and false-negative rates against human outcomes and tune. When a class of bug escapes the reviewer, the fix goes into the reviewer's configuration or prompt, not just the one PR — feedback flows back into the checker.

**3. Monitoring.** (a) Reviewer false-positive rate: rising false positives train humans to ignore findings → retune. (b) False-negative proxy: defects found post-merge in PRs the reviewer passed → sample per release. (c) Escalation rate and human review time: escalations exceeding human capacity means the triage rules ([technique 9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing)) must tighten. (d) Loop iteration count: many rounds to satisfy the reviewer signal a weak reviewer or author. This is LIME/SHAP logic applied to diffs: you cannot explain the whole change, so you generate a local, checkable account of what it does and where its risk sits.

### 9. Risk-based PR triage and human-attention routing

**1. Higher-level understanding.** Every PR is scored by risk — files touched, churn, coverage change, whether it is agent-authored — and business impact, and the queue is ordered by that score rather than by arrival. Low-risk changes (docs, tests in low-criticality modules) fast-track after green checks; high-risk changes (auth, payments, data migrations, critical journeys) route to the strongest reviewer with two approvals. What the engineer sees: a queue ordered by where failure would be worst, and a weekly view of where attention went.

**2. Steering.** Triage rules are implemented in CI, not applied case-by-case: auto-merge thresholds, approval tiers, and the critical-path list are repo configuration the team edits deliberately. When the model misroutes, the rules are the feedback point: adjust the scoring inputs, not individual decisions. Keep the critical-path list current; a stale one routes attention to yesterday's risks. Corrections are cheap and waiting is expensive when agent throughput exceeds human attention, so blocking gates must be selective.

**3. Monitoring.** (a) Attention alignment: human review hours versus the PR risk distribution; attention tracking arrival order rather than risk means routing is broken. (b) Misroute rate: low-risk PRs escalated, high-risk PRs fast-tracked, counted weekly → recalibrate scores. (c) Auto-merge defect rate versus human-reviewed PRs; rising means lower the auto-merge scope. (d) Queue age by tier: aging high-risk PRs mean the strongest reviewer is the bottleneck → add capacity. This is the Basel III leverage-ratio logic: a simple rule independent of the risk model being checked, protecting against the model's own errors.

### 10. Provenance and lineage tracking of AI-generated changes

**1. Higher-level understanding.** Every commit carries a machine-readable trailer stating author kind (human or agent), tool, and model version — "Co-authored-by: Claude," "🤖 Generated with Claude Code" — extended to build attestations (SLSA/in-toto) and an AI bill of materials for dependencies and generated artifacts. The engineer gains a queryable inventory: which parts were produced by which tool and model, and when. That turns "the code is AI-written" from a vague worry into a filterable fact — the precondition for differentiated policy: you cannot validate what you have not inventoried.

**2. Steering.** Require the trailer on every commit via a hook and enforce policy from it: no auto-merge for agent-only changes to critical paths, a higher review tier for less-validated models. Query which tool or model produced code that later caused incidents, and feed that into model-selection and review-tier decisions. Keep the attestation chain current as build tooling changes; covering only source commits leaves the largest generated surface untracked.

**3. Monitoring.** (a) Trailer compliance: share of commits with valid provenance; gaps mean hook failures or evasion → fix the hook, audit the evasion. (b) Incident-provenance join: incidents whose originating tool/model is identifiable; a rising unidentifiable share degrades the whole feedback loop. (c) Bill-of-materials completeness: generated artifacts and AI-touched dependencies lacking lineage. (d) Policy effectiveness: defect and incident rates by author kind and model — the inventory matters only if it changes decisions. This follows the Model Card standard: instead of full traceability, make structured, checkable claims about each artifact — who produced it, with what, under which tier.

### 11. Golden/representative test suites and agentic regression journeys

**1. Higher-level understanding.** A curated suite of representative user journeys — the top paths through the real application — runs against every change touching them; tools like CodeRabbit Verify generate journeys from the codebase and PR diff, capturing recordings, screenshots, and logs as evidence. Understanding of "does this change break the product" comes from watching journeys pass or fail with evidence attached, not from inspecting the diff. When a journey fails, the evidence bundle (recording, logs, relevant diff) goes to the authoring agent.

**2. Steering.** The suite is a repo artifact with an owner: journeys are added when new critical paths appear, pruned when they stop representing usage. Failure routing is fixed — a journey failure on a path-touching PR blocks merge, the evidence bundle goes to the authoring agent for a fix loop, and humans review only unresolved loops. Representativeness is reviewed quarterly against production traffic and incident history, because agents will otherwise optimize for exactly what is tested and nothing more.

**3. Monitoring.** (a) Pass rate and flake rate: flakes erode the gate → fix the journey or the application's determinism. (b) Representativeness: share of production traffic and incident classes covered by at least one journey; an uncovered critical incident class → add a journey. (c) Loop closure: share of journey failures the agent resolves without human help; falling means it cannot use the evidence → improve the handoff. (d) Runtime cost against the PR gate budget. This is SCAP logic: the 2009 stress test worked because every bank faced one common adverse scenario; the golden suite is the codebase's common scenario.

### 12. Per-change ephemeral runtime with agent-queryable observability

**1. Higher-level understanding.** Each change gets its own bootable application instance — per git worktree in OpenAI's harness — with its own logs, metrics, and traces, exposed via query APIs (LogQL, PromQL, TraceQL). The verifying agent and the engineer can query the change's actual runtime behavior instead of inferring it from code: "no span in these four critical journeys exceeds two seconds" becomes a checkable question. Understanding shifts from reading what the code might do to observing what the change did.

**2. Steering.** Stand the stack up as permanent infrastructure (OpenAI used Vector fanning out to Victoria logs/metrics/traces) so every PR gets an instance automatically, and give the verifying agent query access plus UI-driving tools (Chrome DevTools Protocol). The checks the agent runs — latency budgets per journey, error-rate floors, expected span presence — are repo configuration, so they evolve with the product instead of living in one prompt. When a check fails, the failing query and result go to the authoring agent: a concrete observed behavior, not a review opinion.

**3. Monitoring.** (a) Instance-boot success: a failed boot silently disables verification for that PR → alert and flag for human check. (b) Query coverage: share of critical journeys with defined runtime checks; a journey without checks → add them. (c) Check-pass trend: degrading latency or error metrics on agent-authored changes are an early drift signal → investigate before production. (d) Instance lifetime: leaked ephemeral instances are cost and staleness → fix teardown. This is the ARTS pattern: instead of inferring aircraft state by hand-moving strips, the controller saw the system present its own state; here the change presents its own on a query API.

### 13. Progressive delivery: feature flags, canary and shadow deployment, targeted chaos probes

**1. Higher-level understanding.** AI-authored changes to critical paths ship behind a feature flag, through a canary stage on a small fraction of traffic or against shadow traffic, with automated rollback on error-rate or latency regression. Periodic fault injection — dependency timeouts, partial outages — runs against the modules with the highest recent agent churn. The engineer's understanding of whether a change is safe comes from its measured behavior under real and stressed traffic, not from a review that could only catch what a reviewer imagined.

**2. Steering.** The delivery pipeline encodes the policy: a critical-path change cannot reach full exposure without canary green, and rollback triggers are tunable threshold configuration. Shadow traffic runs first, so assumptions are tested against real inputs before real traffic touches them. Chaos-probe scheduling targets high-churn modules — agent activity is the signal for where to probe — so the cadence follows the code's actual rate of change. When a probe reveals a wrong assumption, the finding goes back into the spec and conformance rules ([technique 2 — spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl) and [technique 4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis)).

**3. Monitoring.** (a) Canary regression rate: error-rate or latency regressions caught at canary versus those reaching full traffic; the second must be near zero → tighten triggers. (b) Rollback frequency and mean time to rollback: frequent rollbacks mean changes merge that should not have → review the upstream gate. (c) Chaos-probe findings per module: a rising count on one module means its behavior model is wrong → schedule a focused review. This is stressed-VaR logic: calibrate the check to a stress period, not a calm one; fault injection tests assumptions the calm-path review never would.

### 14. Continuous autonomous audit agents

**1. Higher-level understanding.** An audit agent (Aardvark/Codex Security, CodeRabbit Security) continuously monitors commits against the repo's threat model, finds vulnerabilities and logic bugs, validates exploitability in a sandbox, and proposes patches for human review. Because findings are sandbox-validated before reaching a human, the engineer's inbox holds confirmed exploits rather than speculative warnings — the checker has already ruled out the false alarms. The threat model is a repo artifact, so the engineer can see what the agent defends and against what.

**2. Steering.** Connect the auditor to every repository and scan every merge against the threat model; the threat model is edited deliberately as the product and attack surface change, and that edit steers what the agent looks for. Benchmark the auditor on golden repositories with known injected faults — the way Aardvark is benchmarked, reporting 92% recall — so the checker is itself checked; a recall drop triggers retuning before findings are trusted again. Patch proposals enter the normal review flow, so remediation stays under human control while discovery is automated.

**3. Monitoring.** (a) Recall on golden repositories: below benchmark → treat recent findings as suspect and retune. (b) Validated-findings rate per 1,000 commits: a sudden rise may mean real degradation or an over-eager auditor → triage before reacting. (c) Time from commit to validated finding: growing latency means audit coverage is falling behind the merge rate. (d) Patch-acceptance rate: humans rejecting most proposed patches means the agent's remediation quality is low → adjust its prompts or scope. This is the "effective challenge" clause of the same SR 11-7 guidance [technique 3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base) cites for inventory: an objective, informed party exists specifically to try to break the system.

### 15. Garbage-collection agents and golden-principle enforcement

**1. Higher-level understanding.** Periodic background agents scan the codebase for drift — stale documentation, duplicated helpers, violations of codified principles — and open small targeted fix-up PRs capped in diff size, reviewable in under a minute and auto-merged on green checks. Doc-gardening agents keep the knowledge base ([technique 3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base)) true. The engineer's understanding stays current because cleanup is continuous rather than a ritual: OpenAI replaced a weekly manual "AI slop" cleanup consuming 20% of the week with these standing runs.

**2. Steering.** The agents check the codebase against the quality-grade document and tech-debt tracker, so the standards they enforce are written artifacts the team edits — steering happens by editing the principles and the debt list, not by adjudicating individual PRs. The diff-size cap and auto-merge-on-green rule are the safety envelope making continuous cleanup acceptable without human per-PR attention; a fix-up PR that touches behavior must leave the auto-merge lane. New principle violations found in review become new scan rules, keeping scans current as the codebase evolves.

**3. Monitoring.** (a) Drift volume: violations found per scan run; rising means generation is outpacing cleanup → increase scan frequency or tighten the generating prompts. (b) Auto-merged fix-up defect rate: a fix-up PR causing a defect means the cap or the green-check suite is too weak → tighten. (c) Engineer time spent on manual cleanup: the metric being eliminated; if it creeps back up, the agents are not covering the ground. Agents replicate existing patterns including bad ones, so entropy control must be continuous, not periodic — the same move as replacing manual clock correction with a telegraph time signal: a standing automatic process instead of a scheduled human ritual.

### 16. Formal methods for critical invariants (TLA+, Alloy)

**1. Higher-level understanding.** For the few subsystems where a bug is catastrophic — concurrency protocols, money movement, access control — the design is stated as a mathematical model (TLA+, Alloy) and model-checked exhaustively over the state space instead of sampled by tests. Current practice uses LLMs to translate natural-language requirements into formal specs and to search for counterexamples. The human-reviewable artifact is the model, which is small enough to hold, rather than the code implementing it.

**2. Steering.** Require a TLA+ or Alloy model for any change to a scoped subsystem; the model is reviewed like code, and the counterexample the checker finds goes to the authoring agent as a precise defect report. Scope is a deliberate decision: the highest-effort candidate, so it applies to the smallest number of subsystems that pay for it, and the list is revisited when the risk profile changes. The LLM translation keeps the model current with the ADRs and acceptance criteria; when requirements change, the spec is re-derived and re-checked rather than hand-patched.

**3. Monitoring.** (a) Model-check result per change: a counterexample blocks the change until resolved; an unresolved queue of counterexamples means the model or the code is wrong → escalate to a human. (b) Model fidelity: does the model still cover the implementation's actual states and transitions? Code diverging from the modeled design means it is stale → re-derive from updated specs. (c) Checker runtime: checking grows with the state space; runs exceeding the PR budget mean narrowing or partitioning the model. This is mechanistic-interpretability logic: rather than explaining the whole system, verify the few internal structures where behavior is decided, and leave the rest to behavioral checks.

## [Part IV](#part-iv-combinations-and-the-overall-stack) — Combinations and the overall stack

Each of the five historical cases solved its cognitive bottleneck by changing what humans had to hold in mind: one standard distributed automatically, machine output translated into the form humans work with, automatic state reporting replacing manual tracking, model-independent backstops with independent validation of the models, and checkable documentation where traceability is impossible. This part maps each case's functional promise onto a combination of the 16 candidates from [Part II](#part-ii-candidate-techniques), using [Part III](#part-iii-per-technique-analysis) for what each member contributes. Each combination ends with what it still does not deliver. [Section 6](#6-the-overall-stack) assembles one stack by pipeline stage; [section 7](#7-failure-modes) names the failure modes that would silently defeat it.

### 1. Railway time: one standard, distributed automatically

**(a) Promise.** Replace a dozen local times held in mind and manually converted with one standard — distributed automatically to every station, fixed by a central body, and codified so local deviation cannot erode it. Checking fell from conversion to reading.

**(b) Combination: candidates [2 — spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl), [3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base), [4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis), [15 — cleanup agents](#15-garbage-collection-agents-and-golden-principle-enforcement).** [Candidate 2 — spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl) (spec-driven development workflow) supplies the standard: a constitution fixed in the repo, with spec edits preceding code changes and feeding agent context ([Part III §2 — spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl_1)). [Candidate 4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis) (architecture conformance tooling) is the distribution mechanism: the top ten structural rules as conformance tests and lints running on every PR, violations as build failures ([Part III §4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis_1)). [Candidate 3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base) (ADRs plus repo-local knowledge base) is the inventory: an index of decisions with rationale, reachable by humans and agents ([Part III §3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base_1)). [Candidate 15 — cleanup agents](#15-garbage-collection-agents-and-golden-principle-enforcement) (garbage-collection agents) is the standing process replacing the manual ritual: continuous scans against the quality-grade document and tech-debt tracker, opening small auto-merged fix-up PRs ([Part III §15 — cleanup agents](#15-garbage-collection-agents-and-golden-principle-enforcement_1)). Interaction: constitution and rule list are fixed centrally ([spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl), [conformance tooling](#4-architecture-conformance-tooling-and-static-analysis)); the ADR index records every decision's rationale ([ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base)); conformance tests enforce at commit time ([conformance tooling](#4-architecture-conformance-tooling-and-static-analysis)); cleanup runs enforce between merges, and every recurring incident becomes a candidate new rule ([Part III §§4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis_1), [§15 — cleanup agents](#15-garbage-collection-agents-and-golden-principle-enforcement_1)).

**(c) Residual gap.** Enforcement does not validate the standard: a wrong constitution is enforced everywhere, and [Part III §4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis_1) requires distinguishing drift from mis-specified rules before tightening. The rules check shape — dependencies, boundaries, sizes — not intent or behavior. Waivers can route around rules ([Part III §4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis_1)(b)), and no candidate measures the share of the codebase that no rule covers.

### 2. Numerical weather prediction: output at working scale, scored against reality

**(a) Promise.** Translate raw machine output into the elements humans actually deliver (MOS), replace subjective verification with objective continuous scores against observations (the S1 index), and give a measure of spread instead of a single unverifiable number (ensembles).

**(b) Combination: candidates [1 — executable specs](#1-executable-specifications-bdd-acceptance-criteria-with-requirement-traceability), [8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops), [5 — mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests), [12 — ephemeral runtime](#12-per-change-ephemeral-runtime-with-agent-queryable-observability), [13 — progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes), with 6 partially.** [Candidate 1 — executable specs](#1-executable-specifications-bdd-acceptance-criteria-with-requirement-traceability) (executable specifications) is the translation layer — [Part III §1 — executable specs](#1-executable-specifications-bdd-acceptance-criteria-with-requirement-traceability_1) states that the scenario is to code what a surface-weather element is to raw gridpoint output; humans review the scenario diff, CI executes it. [Candidate 8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops) (AI-assisted review) shrinks each diff to a semantic summary — what changed, what it affects, what the risk is ([Part III §8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops_1)). [Candidate 5 — mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests) (mutation testing gate) is the objective score: [Part III §5 — mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests_1)'s ENIAC comparison — an agent-written suite needs an objective check before it is trusted, and the mutation score plus surviving mutants replaces "the tests pass." [Candidate 12 — ephemeral runtime](#12-per-change-ephemeral-runtime-with-agent-queryable-observability) (per-change ephemeral runtime) scores against actual behavior via queryable latency and error checks ([Part III §12 — ephemeral runtime](#12-per-change-ephemeral-runtime-with-agent-queryable-observability_1)). [Candidate 13 — progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes) (progressive delivery) scores against production reality through shadow traffic, canary and automated rollback ([Part III §13 — progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes_1)). [Candidate 6 — property-based testing](#6-property-based-testing-at-boundaries) (property-based testing) partially covers uncertainty: invariants checked across hundreds of generated inputs instead of one example ([Part III §6 — property-based testing](#6-property-based-testing-at-boundaries_1)). Interaction: reviewer 8 summarizes and risk-scores the change, scenarios 1 execute in CI, gate 5 scores the suite, runtime 12 answers observed-behavior queries, canary 13 scores under real traffic; failure evidence at each stage returns to the authoring agent as a concrete report ([Part III §§5 — mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests_1), [§6 — property-based testing](#6-property-based-testing-at-boundaries_1), §12).

**(c) Residual gap.** No candidate is a true ensemble: nothing gives a calibrated distribution over outcomes for an AI-generated change. Property testing broadens coverage but quantifies no failure probability. The semantic summary can be confidently wrong; [Part III §8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops_1) requires sampling a false-negative proxy — defects found post-merge in PRs the reviewer passed. And each score measures only what it measures: mutation score does not measure requirement coverage, and journey pass rate does not measure paths no journey covers.

### 3. Jet-age air traffic control: automatic self-reporting, mechanical separation, capacity-limited attention

**(a) Promise.** Replace manual identification and tracking with automatic state reporting (transponders) and computerized displays (ARTS), and reduce separation to explicit mechanical rules enforced by automation, so one controller can supervise many more units without exceeding capacity.

**(b) Combination: candidates [7 — contract testing](#7-consumer-driven-contract-testing), [12 — ephemeral runtime](#12-per-change-ephemeral-runtime-with-agent-queryable-observability), [4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis), [9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing).** [Candidate 7 — contract testing](#7-consumer-driven-contract-testing) (consumer-driven contract testing) is the transponder pattern per [Part III §7 — contract testing](#7-consumer-driven-contract-testing_1): each side automatically reports, on a standard channel, what it expects and does, replacing the manual cross-check. [Candidate 12 — ephemeral runtime](#12-per-change-ephemeral-runtime-with-agent-queryable-observability) (ephemeral runtime observability) is the ARTS pattern per [Part III §12 — ephemeral runtime](#12-per-change-ephemeral-runtime-with-agent-queryable-observability_1): the change presents its own state on the query API. [Candidate 4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis) (conformance tooling) is the separation-standard pattern per [Part III §4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis_1): mechanical rules enforced automatically, so capacity grows without case-by-case judgment. [Candidate 9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing) (risk-based triage) manages capacity: the queue is ordered by where failure would be worst, escalations route by risk score, and a weekly attention view detects capacity overrun ([Part III §9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing_1)). Interaction: contracts run in the provider pipeline and block silent drift between sides edited in separate PRs ([contract testing](#7-consumer-driven-contract-testing)); conformance rules fail the build at commit ([conformance tooling](#4-architecture-conformance-tooling-and-static-analysis)); runtime gives verifying agents queryable state ([ephemeral runtime](#12-per-change-ephemeral-runtime-with-agent-queryable-observability)); triage routes scarce human attention and recalibrates weekly against misroutes ([risk triage](#9-risk-based-pr-triage-and-human-attention-routing)).

**(c) Residual gap.** Contracts cover only declared interactions: undeclared coupling — shared databases, timing, implicit conventions — drifts silently, and [Part III §7 — contract testing](#7-consumer-driven-contract-testing_1)(b) notes contracts can be green in tests yet broken in production. Conformance rules encode only what someone wrote down; unknown unknowns are not caught. Triage scoring is itself a model that misroutes ([Part III §9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing_1)(b)), and observability shows what was queried, never what was not queried.

### 4. Pre-2008 quantitative risk models: inventory, independent challenge, model-independent backstop, stress calibration

**(a) Promise.** Protect against model error with a simple backstop independent of the model (leverage ratio); require a complete inventory, independent validation and effective challenge of every model (SR 11-7); and score under common adverse scenarios and stressed calibration rather than calm-period data (SCAP, stressed VaR).

**(b) Combination: candidates [10 — provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes), [3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base), [14 — audit agents](#14-continuous-autonomous-audit-agents), [8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops), [9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing), [13 — progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes).** [Candidate 10 — provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes) (provenance and lineage tracking) is the inventory precondition — [Part III §10 — provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes_1): you cannot validate models you cannot inventory; commit trailers and an AI bill of materials make the produced surface filterable. [Candidate 3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base) (ADRs plus knowledge base) extends the inventory to decisions: you cannot challenge decisions you have not first listed ([Part III §3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base_1)). [Candidate 14 — audit agents](#14-continuous-autonomous-audit-agents) (continuous autonomous audit agents) is the effective-challenge clause per [Part III §14 — audit agents](#14-continuous-autonomous-audit-agents_1): an objective, informed party exists specifically to try to break the system, with findings sandbox-validated before they reach a human. [Candidate 8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops) (AI review) applies the same logic to the checker: track false-positive and false-negative rates against human outcomes and feed escaped bug classes back into reviewer configuration ([Part III §8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops_1)). [Candidate 9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing) (risk-based triage) is the leverage-ratio backstop per [Part III §9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing_1): simple rules independent of the risk model being checked — auto-merge caps, two approvals on critical paths. [Candidate 13 — progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes) (progressive delivery with chaos probes) is the stressed-VaR logic per [Part III §13 — progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes_1): calibrate to stress, not calm, and inject faults into high-churn modules. Interaction: inventory precedes validation — policy tiers derive from provenance and incident-provenance joins feed model-selection decisions ([provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes), [ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base)); challenge runs continuously, each checker benchmarked against ground truth independent of the producer ([audit agents](#14-continuous-autonomous-audit-agents), [AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops)); backstop and stress scoring bound damage when correctness models are wrong ([risk triage](#9-risk-based-pr-triage-and-human-attention-routing), [progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes)); probe findings return to spec and rules ([Part III §§13 — progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes_1), [§4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis_1)).

**(c) Residual gap.** The backstop is still a chosen threshold: a stale critical-path list degrades protection ([Part III §9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing_1)). Audit recall is measured on golden repositories with known injected faults — Aardvark reports 92% — but recall on unknown fault classes is unknown. Inventory fails where provenance is missing or mislabeled ([Part III §10 — provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes_1)(a)). And no combination proves absence of bugs: a green gate means no detected defect above threshold — the line the FCIC finding, risk management becoming risk justification, warns against crossing. Every green is therefore paired with a measured checker error rate, never with trust.

### 5. Deep-learning black boxes: local explanation, behavioral testing, scoped mechanistic verification, checkable claims

**(a) Promise.** Where internal logic cannot be traced, explain individual outputs approximately (LIME, SHAP), verify behavior by testing across many cases instead of inspecting logic, reverse-engineer the few structures where behavior is decided, and document structured checkable claims where full traceability is impossible (Model Cards).

**(b) Combination: candidates [16 — formal methods](#16-formal-methods-for-critical-invariants-tla-alloy), [6 — property-based testing](#6-property-based-testing-at-boundaries), [11 — golden journeys](#11-goldenrepresentative-test-suites-and-agentic-regression-journeys), [5 — mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests), [8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops), [10 — provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes).** [Candidate 16 — formal methods](#16-formal-methods-for-critical-invariants-tla-alloy) (formal methods) is the mechanistic-interpretability move per [Part III §16 — formal methods](#16-formal-methods-for-critical-invariants-tla-alloy_1): exhaustively model-check the few subsystems where a bug is catastrophic — concurrency, money movement, access control — and leave the rest to behavioral checks; the reviewable artifact is the small model. [Candidate 6 — property-based testing](#6-property-based-testing-at-boundaries) (property-based testing) is the behavioral-testing move per [Part III §6 — property-based testing](#6-property-based-testing-at-boundaries_1): attack boundary functions with generated inputs instead of reading them. [Candidate 11 — golden journeys](#11-goldenrepresentative-test-suites-and-agentic-regression-journeys) (golden journeys) tests behavior against the real application with evidence bundles attached to failures ([Part III §11 — golden journeys](#11-goldenrepresentative-test-suites-and-agentic-regression-journeys_1)). [Candidate 5 — mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests) (mutation gate) checks that the suite constrains behavior rather than passing vacuously ([Part III §5 — mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests_1)). [Candidate 8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops) (AI review summary) is LIME/SHAP logic applied to diffs per [Part III §8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops_1): a local checkable account of what a change does and where its risk sits. [Candidate 10 — provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes) (provenance) is the Model Card standard per [Part III §10 — provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes_1): structured checkable claims — who produced the artifact, with what, under which tier — instead of full traceability. Interaction: scoped subsystems get formal models re-derived from ADRs and acceptance criteria when requirements change ([formal methods](#16-formal-methods-for-critical-invariants-tla-alloy)); everything else is checked behaviorally ([property-based testing](#6-property-based-testing-at-boundaries), [golden journeys](#11-goldenrepresentative-test-suites-and-agentic-regression-journeys), [mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests), [ephemeral runtime](#12-per-change-ephemeral-runtime-with-agent-queryable-observability)); every change gets a local account ([AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops)) and an attributable record ([provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes)); specs ([executable specs](#1-executable-specifications-bdd-acceptance-criteria-with-requirement-traceability), [spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl)) state the intended behavior the tests target.

**(c) Residual gap.** Full traceability is impossible here too: the summary and the formal model are approximations. The model can drift from the implementation ([Part III §16 — formal methods](#16-formal-methods-for-critical-invariants-tla-alloy_1)(b)), and the LLM translating requirements into the formal spec can itself be wrong, so the model inherits producer errors unless checked independently. Behavioral testing covers stated properties and modeled paths; a bug outside the stated invariant set passes every gate. A checkable claim can be true and still incomplete.

### 6. The overall stack

Ordered by pipeline stage:

**Specification and change intake.** [Candidate 2 — spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl) (constitution) and [candidate 3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base) (quality grades) fix the standard and the inventory; [candidate 1 — executable specs](#1-executable-specifications-bdd-acceptance-criteria-with-requirement-traceability) (with requirement IDs) binds tasks, tests and commits to requirements; [candidate 16 — formal methods](#16-formal-methods-for-critical-invariants-tla-alloy) (models) states the critical invariants of scoped subsystems; [candidate 10 — provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes) (provenance trailers) makes every change attributable from the commit hook. Specs edit before code and feed agent context — this is where steering happens.

**Pre-merge checking.** [Candidate 4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis) (conformance tests, lint, SAST), [property-based testing](#6-property-based-testing-at-boundaries) (property tests at boundaries), [mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests) (mutation gate on changed code), [contract testing](#7-consumer-driven-contract-testing) (contract verification in the provider pipeline), [golden journeys](#11-goldenrepresentative-test-suites-and-agentic-regression-journeys) (golden journeys on path-touching PRs), [ephemeral runtime](#12-per-change-ephemeral-runtime-with-agent-queryable-observability) (ephemeral runtime with agent-queryable checks), [audit agents](#14-continuous-autonomous-audit-agents) (audit agent scanning every merge against the threat model), [formal methods](#16-formal-methods-for-critical-invariants-tla-alloy) (model checking — a counterexample blocks the change).

**Merge and review.** [Candidate 8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops) (mandatory first pass with semantic summaries, agent-to-agent loop), [risk triage](#9-risk-based-pr-triage-and-human-attention-routing) (risk triage: auto-merge scope, approval tiers, weekly attention view), the [executable-specs](#1-executable-specifications-bdd-acceptance-criteria-with-requirement-traceability) traceability gate (no scenario edit, no merge), the [provenance-tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes) policy enforcement (no auto-merge for agent-only changes to critical paths).

**Deployment.** [Candidate 13 — progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes): feature flags, shadow traffic first, canary on a small fraction of real traffic, automated rollback on error-rate or latency regression.

**Runtime and drift detection.** [Candidate 13 — progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes)'s periodic fault injection on high-churn modules, [candidate 15 — cleanup agents](#15-garbage-collection-agents-and-golden-principle-enforcement)' weekly garbage-collection and doc-gardening runs, [candidate 14 — audit agents](#14-continuous-autonomous-audit-agents)' continuous post-merge scanning, [candidate 11 — golden journeys](#11-goldenrepresentative-test-suites-and-agentic-regression-journeys)' quarterly representativeness review against production traffic and incident history. Feedback loops close the stack: findings return to the spec and rule list ([spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl), [conformance tooling](#4-architecture-conformance-tooling-and-static-analysis)), the reviewer's configuration ([AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops)), the threat model ([audit agents](#14-continuous-autonomous-audit-agents)) and the triage scores ([risk triage](#9-risk-based-pr-triage-and-human-attention-routing)).

**The single most important cross-stage invariant: the checker must not collapse into the producer.** Every automated checker is itself a model with an error rate, and the analysis requires the verifier to be verified at every stage: reviewer false-positive and false-negative rates tracked against human outcomes ([AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops)), the auditor benchmarked on golden repositories with known injected faults ([audit agents](#14-continuous-autonomous-audit-agents)), the mutation score checking the suite the agent wrote ([mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests)), lint waiver rates watched as a drift signal ([conformance tooling](#4-architecture-conformance-tooling-and-static-analysis)), triage scores recalibrated weekly ([risk triage](#9-risk-based-pr-triage-and-human-attention-routing)). If the same agent both produces and checks a change, or a checker's calibration is never measured against producer-independent ground truth, the stack degrades into self-attestation — the software form of risk management becoming risk justification. Operationally: no stage's pass signal is the sole basis for the next stage's trust, and at least one check per stage runs independently of the model being checked.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" data-d2-version="v0.10.1" preserveAspectRatio="xMinYMin meet" viewBox="0 0 805 979" id="f8" width="100%" style="max-width:100%;height:auto" role="img" aria-label="Checker-independence invariant: producer and checker models both emit verdicts; the calibration loop connects the checker to ground truth independent of the producer; a checker calibrated only against producer output degrades into self-attestation"><title>Checker-independence invariant</title><svg class="d2-2289607928 d2-svg" width="805" height="979" viewBox="-101 -101 805 979"><rect x="-101" y="-101" width="805" height="979" fill="#FFFFFF" class=" fill-N7" stroke-width="0"/><style>#f8 .d2-2289607928 .text-bold{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-weight:700}#f8 .d2-2289607928 .text-italic{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-style:italic}#f8 .shape{shape-rendering:geometricPrecision;stroke-linejoin:round}#f8 .connection{stroke-linecap:round;stroke-linejoin:round}#f8 .d2-2289607928 .fill-N2{fill:#676C7E}#f8 .d2-2289607928 .fill-N7{fill:#FFFFFF}#f8 .d2-2289607928 .stroke-B2{stroke:#0D32B2}#f8 .appendix text.text{fill:#0A0F25}</style><g class="Y2hhbmdl"><g class="shape"><rect x="492" y="237" width="111" height="62" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="547.5" y="272.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px">The change</text></g><g class="cHJvZHVjZXI="><g class="shape"><rect x="386" y="7" width="169" height="88" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="470.5" y="42.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="470.5" dy="0">Producer model</tspan><tspan x="470.5" dy="14.333333">writes the code, tests</tspan><tspan x="470.5" dy="14.333333">and reviews</tspan></text></g><g class="Y2hlY2tlcg=="><g class="shape"><rect x="267" y="446" width="254" height="127" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="394" y="481.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="394" dy="0">Checker model</tspan><tspan x="394" dy="13.666667">reviewer · auditor · mutation score</tspan><tspan x="394" dy="13.666667">— no stage&#39;s pass signal is the</tspan><tspan x="394" dy="13.666667">sole basis for the next stage&#39;s trust;</tspan><tspan x="394" dy="13.666667">at least one check per stage runs</tspan><tspan x="394" dy="13.666667">independently of the model checked</tspan></text></g><g class="dHJ1dGg="><g class="shape"><rect x="0" y="0" width="277" height="101" rx="8" stroke="#374151" fill="#ffffff" style="stroke-width:2;"/></g><text x="138.5" y="35.5" fill="#111827" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="138.5" dy="0">Ground truth independent of the</tspan><tspan x="138.5" dy="14">producer: human outcomes · golden</tspan><tspan x="138.5" dy="14">repositories with known injected faults ·</tspan><tspan x="138.5" dy="14">observed runtime</tspan></text></g><g class="Y2FsaWI="><g class="shape"><rect x="9" y="217" width="260" height="101" rx="8" stroke="#1e40af" fill="#eff6ff" style="stroke-width:2;"/></g><text x="139" y="252.5" fill="#1e3a8a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="139" dy="0">Calibration loop: checker error</tspan><tspan x="139" dy="14">rates measured against truth —</tspan><tspan x="139" dy="14">reviewer FP/FN, auditor benchmarks,</tspan><tspan x="139" dy="14">mutation score</tspan></text></g><g class="c2VsZg=="><g class="shape"><rect x="261" y="689" width="266" height="88" rx="8" stroke="#b91c1c" fill="#fef2f2" style="stroke-width:2;"/></g><text x="394" y="724.5" fill="#7f1d1d" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="394" dy="0">SELF-ATTESTATION</tspan><tspan x="394" dy="14.333333">the software form of risk management</tspan><tspan x="394" dy="14.333333">becoming risk justification</tspan></text></g><g class="KHByb2R1Y2VyIC0mZ3Q7IGNoYW5nZSlbMF0="><marker id="mk-2289607928-1jj6lql_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#374151" class="connection" stroke-width="2"/></marker><path d="M 503.041002 97.12422 C 538.374023 146.300003 547.5 174.5 547.5 232.5" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2289607928-1jj6lql_)" mask="url(#d2-2289607928)"/><text x="542.5" y="164" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px">produces it</text></g><g class="KGNoYW5nZSAtJmd0OyBjaGVja2VyKVswXQ=="><path d="M 547.5 301.5 C 547.5 365.5 532.099976 394.799988 473.576156 443.443193" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2289607928-1jj6lql_)" mask="url(#d2-2289607928)"/><text x="536.5" y="384" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px"><tspan x="536.5" dy="0">both emit verdicts</tspan><tspan x="536.5" dy="14">on the change</tspan></text></g><g class="KHRydXRoIC0mZ3Q7IGNhbGliKVswXQ=="><path d="M 138.5 103 C 138.5 147.399994 138.5 170.600006 138.5 213" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2289607928-1jj6lql_)" mask="url(#d2-2289607928)"/><text x="139" y="163" fill="#676C7E" class="text-italic fill-N2" style="text-anchor:middle;font-size:12px">measured error rates</text></g><g class="KGNhbGliIC0mZ3Q7IGNoZWNrZXIpWzBd"><marker id="mk-2289607928-1qo4dyf_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#1e40af" class="connection" stroke-width="2"/></marker><path d="M 138.5 320 C 138.5 369.200012 164.300003 394.799988 263.916753 444.222265" stroke="#1e40af" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-2289607928-1qo4dyf_)" mask="url(#d2-2289607928)"/><text x="176.5" y="405" fill="#1e3a8a" class="text-italic" style="text-anchor:middle;font-size:12px">keeps the checker honest</text></g><g class="KHByb2R1Y2VyIC0mZ3Q7IGNoZWNrZXIpWzBd"><marker id="mk-2289607928-1ir51r7_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#b91c1c" class="connection" stroke-width="2"/></marker><path d="M 438.457991 97.12422 C 403.125 146.300003 394 180.699997 394 213.25 C 394 245.800003 394 394.799988 394 442" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:10,9.865639;" marker-end="url(#mk-2289607928-1ir51r7_)" mask="url(#d2-2289607928)"/><text x="394" y="256" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px"><tspan x="394" dy="0">FAILURE PATH:</tspan><tspan x="394" dy="13.333333">calibrated only against</tspan><tspan x="394" dy="13.333333">producer output</tspan></text></g><g class="KGNoZWNrZXIgLSZndDsgc2VsZilbMF0="><path d="M 394 575 C 394 619.400024 394 642.599976 394 685" stroke="#b91c1c" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:10,9.865639;" marker-end="url(#mk-2289607928-1ir51r7_)" mask="url(#d2-2289607928)"/><text x="394" y="635" fill="#b91c1c" class="text-italic" style="text-anchor:middle;font-size:12px">degrades into</text></g><mask id="d2-2289607928" maskUnits="userSpaceOnUse" x="-101" y="-101" width="805" height="979"><rect x="-101" y="-101" width="805" height="979" fill="white"/><rect x="512" y="152" width="61" height="16" fill="black"/><rect x="490" y="372" width="93" height="28" fill="black"/><rect x="85" y="151" width="108" height="16" fill="black"/><rect x="112" y="393" width="129" height="16" fill="black"/><rect x="334" y="244" width="120" height="40" fill="black"/><rect x="358" y="623" width="72" height="16" fill="black"/></mask></svg></svg>
<figcaption><strong>Figure 8.</strong> Checker-independence invariant: every checker is calibrated against ground truth independent of the producer; a checker calibrated only against producer output degrades into self-attestation.</figcaption>
</figure>

<figure>
<svg xmlns="http://www.w3.org/2000/svg" data-d2-version="v0.10.1" preserveAspectRatio="xMinYMin meet" viewBox="0 0 679 1013" id="f9" width="100%" style="max-width:100%;height:auto" role="img" aria-label="The overall stack: five pipeline stages from specification intake through runtime and drift, with candidate numbers mapped into each stage; failure evidence from every stage feeds back into intake; star marks the minimal viable five"><title>The overall stack — five pipeline stages</title><svg class="d2-1397615084 d2-svg" width="679" height="1013" viewBox="-100 -101 679 1013"><rect x="-100" y="-101" width="679" height="1013" fill="#FFFFFF" class=" fill-N7" stroke-width="0"/><style>#f9 .d2-1397615084 .text-bold{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-weight:700}#f9 .d2-1397615084 .text-italic{font-family:system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;font-style:italic}#f9 .shape{shape-rendering:geometricPrecision;stroke-linejoin:round}#f9 .connection{stroke-linecap:round;stroke-linejoin:round}#f9 .d2-1397615084 .fill-N7{fill:#FFFFFF}#f9 .d2-1397615084 .stroke-B2{stroke:#0D32B2}#f9 .appendix text.text{fill:#0A0F25}</style><g class="aW50YWtl"><g class="shape"><rect x="127" y="0" width="232" height="75" rx="10" stroke="#334155" fill="#f8fafc" style="stroke-width:2;"/></g><text x="243" y="35.5" fill="#0f172a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="243" dy="0">1 · Specification &amp; change intake</tspan><tspan x="243" dy="15">2★  3  1  16  10</tspan></text></g><g class="cHJl"><g class="shape"><rect x="188" y="198" width="176" height="75" rx="10" stroke="#334155" fill="#f8fafc" style="stroke-width:2;"/></g><text x="276" y="233.5" fill="#0f172a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="276" dy="0">2 · Pre-merge checking</tspan><tspan x="276" dy="15">4★  6  5  7  11  12  14  16</tspan></text></g><g class="cmV2aWV3"><g class="shape"><rect x="286" y="386" width="150" height="75" rx="10" stroke="#334155" fill="#f8fafc" style="stroke-width:2;"/></g><text x="361" y="421.5" fill="#0f172a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="361" dy="0">3 · Merge &amp; review</tspan><tspan x="361" dy="15">8★  9★  1  10</tspan></text></g><g class="ZGVwbG95"><g class="shape"><rect x="231" y="561" width="132" height="75" rx="10" stroke="#334155" fill="#f8fafc" style="stroke-width:2;"/></g><text x="297" y="596.5" fill="#0f172a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="297" dy="0">4 · Deployment</tspan><tspan x="297" dy="15">13★</tspan></text></g><g class="cnVudGltZQ=="><g class="shape"><rect x="169" y="736" width="150" height="75" rx="10" stroke="#334155" fill="#f8fafc" style="stroke-width:2;"/></g><text x="244" y="771.5" fill="#0f172a" class="text-bold" style="text-anchor:middle;font-size:13px"><tspan x="244" dy="0">5 · Runtime &amp; drift</tspan><tspan x="244" dy="15">13  15  14  11</tspan></text></g><g class="KGludGFrZSAtJmd0OyBwcmUpWzBd"><marker id="mk-1397615084-1jj6lql_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#374151" class="connection" stroke-width="2"/></marker><path d="M 285.217926 75.858379 C 337.350006 124.099998 341.350006 148.899994 306.166421 195.312382" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-1397615084-1jj6lql_)" mask="url(#d2-1397615084)"/></g><g class="KHByZSAtJmd0OyByZXZpZXcpWzBd"><path d="M 275.75 274.5 C 275.75 318.100006 285.950012 340.899994 324.082821 383.519034" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-1397615084-1jj6lql_)" mask="url(#d2-1397615084)"/></g><g class="KHJldmlldyAtJmd0OyBkZXBsb3kpWzBd"><path d="M 360.75 463 C 360.75 501 353.350006 521 326.129372 557.784633" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-1397615084-1jj6lql_)" mask="url(#d2-1397615084)"/></g><g class="KGRlcGxveSAtJmd0OyBydW50aW1lKVswXQ=="><path d="M 296.75 638 C 296.75 676 290.75 696 268.807983 732.570028" stroke="#374151" fill="none" class="connection" style="stroke-width:2;" marker-end="url(#mk-1397615084-1jj6lql_)" mask="url(#d2-1397615084)"/></g><g class="KHByZSAtJmd0OyBpbnRha2UpWzBd"><marker id="mk-1397615084-xsofa1_" markerWidth="10" markerHeight="12" refX="7" refY="6" viewBox="0 0 10 12" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0,0 10,6 0,12" fill="#64748b" class="connection" stroke-width="2"/></marker><path d="M 263.108386 196.605711 C 246.949997 148.899994 242.75 124.099998 242.75 78.5" stroke="#64748b" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:8,7.892511;" marker-end="url(#mk-1397615084-xsofa1_)" mask="url(#d2-1397615084)"/><text x="245" y="136" fill="#475569" class="text-italic" style="text-anchor:middle;font-size:10px"><tspan x="245" dy="0">failures → specs</tspan><tspan x="245" dy="11.5">&amp; rules (2, 4)</tspan></text></g><g class="KHJldmlldyAtJmd0OyBpbnRha2UpWzBd"><path d="M 396.083589 385.009517 C 435.549988 340.899994 445.75 310.700012 445.75 282.5 C 445.75 254.300003 420.75 124.099998 324.333424 76.277378" stroke="#64748b" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:8,7.892511;" marker-end="url(#mk-1397615084-xsofa1_)" mask="url(#d2-1397615084)"/><text x="437" y="206" fill="#475569" class="text-italic" style="text-anchor:middle;font-size:10px"><tspan x="437" dy="0">→ reviewer config (8)</tspan><tspan x="437" dy="11.5">triage scores (9)</tspan></text></g><g class="KGRlcGxveSAtJmd0OyBpbnRha2UpWzBd"><path d="M 231.026132 559.98596 C 164.75 521 147.75 493.5 147.75 467.25 C 147.75 441 147.75 404.700012 147.75 376.5 C 147.75 348.299988 147.75 310.700012 147.75 282.5 C 147.75 254.300003 159.550003 124.099998 203.992547 77.397663" stroke="#64748b" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:8,7.892511;" marker-end="url(#mk-1397615084-xsofa1_)" mask="url(#d2-1397615084)"/><text x="148" y="333" fill="#475569" class="text-italic" style="text-anchor:middle;font-size:10px">rollback evidence</text></g><g class="KHJ1bnRpbWUgLSZndDsgaW50YWtlKVswXQ=="><path d="M 166.938066 737.606306 C 78.948997 696.48999 56.5 668.5 56.5 642.25 C 56.5 616 56.5 581 56.5 554.75 C 56.5 528.5 56.5 493.5 56.5 467.25 C 56.5 441 56.5 404.700012 56.5 376.5 C 56.5 348.299988 56.5 310.700012 56.5 282.5 C 56.5 254.300003 79.5 124.099998 167.979099 76.398225" stroke="#64748b" fill="none" class="connection" style="stroke-width:2;stroke-dasharray:8,7.892511;" marker-end="url(#mk-1397615084-xsofa1_)" mask="url(#d2-1397615084)"/><text x="56.5" y="409" fill="#475569" class="text-italic" style="text-anchor:middle;font-size:10px"><tspan x="56.5" dy="0">findings → spec, rules,</tspan><tspan x="56.5" dy="11.5">threat model (14), triage (9)</tspan></text></g><mask id="d2-1397615084" maskUnits="userSpaceOnUse" x="-100" y="-101" width="679" height="1013"><rect x="-100" y="-101" width="679" height="1013" fill="white"/><rect x="211" y="126" width="68" height="23" fill="black"/><rect x="393" y="196" width="88" height="23" fill="black"/><rect x="110" y="323" width="76" height="13" fill="black"/><rect x="-2" y="399" width="117" height="23" fill="black"/></mask></svg></svg>
<figcaption><strong>Figure 9.</strong> The overall stack: five pipeline stages with candidate numbers mapped in; failure evidence from every stage feeds back into intake. ★ = the minimal viable five (2, 4, 8, 9, 13). Numbers: 1 executable specs · 2 spec-driven workflow · 3 ADR/docs · 4 conformance · 5 mutation gate · 6 property tests · 7 contracts · 8 AI review · 9 triage · 10 provenance · 11 golden journeys · 12 ephemeral runtime · 13 progressive delivery · 14 audit · 15 GC · 16 formal models.</figcaption>
</figure>

**Minimal viable version from zero.** First set: [candidate 2 — spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl) (small spec directory and constitution), [conformance tooling](#4-architecture-conformance-tooling-and-static-analysis) (top ten rules as conformance tests), [AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops) (AI review on 100% of PRs with semantic summaries), [risk triage](#9-risk-based-pr-triage-and-human-attention-routing) (auto-merge docs and tests only, two approvals on critical paths), [progressive delivery](#13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes) (flags and canary on critical paths). These five deliver the intake standard, mechanical enforcement, human-scale review, attention routing and a deployment backstop. Add next: 10 (provenance hook — cheap, precondition for differentiated policy), [mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests) (mutation gate), [executable specs](#1-executable-specifications-bdd-acceptance-criteria-with-requirement-traceability) (executable scenarios with requirement IDs), [cleanup agents](#15-garbage-collection-agents-and-golden-principle-enforcement) (weekly cleanup runs). Defer until the base holds: 3, 6, 7, 11, 12, 14, and 16 last, scoped to the smallest number of subsystems that pay for it. Each deferred candidate adds cost and only pays on top of working gates.

### 7. Failure modes

Three failure modes would silently defeat the stack.

**Goodharted metrics — the gates get optimized instead of the behavior.** Agents write tests to exactly what is tested and nothing more ([Part III §11 — golden journeys](#11-goldenrepresentative-test-suites-and-agentic-regression-journeys_1)), mutation scores plateau while suite size grows, scenarios are edited to match code rather than intent. Earliest signal: mutation score plateauing below threshold while test count rises ([Part III §5 — mutation gate](#5-mutation-testing-as-an-admission-gate-for-ai-written-tests_1)(a)); journey pass rate at 100% while incidents continue on covered paths ([Part III §11 — golden journeys](#11-goldenrepresentative-test-suites-and-agentic-regression-journeys_1)(b)); waiver rate rising on a conformance rule ([Part III §4 — conformance tooling](#4-architecture-conformance-tooling-and-static-analysis_1)(b)).

**Alert fatigue — humans stop reading the checker.** Rising reviewer false positives train humans to ignore findings ([Part III §8 — AI review](#8-ai-assisted-code-review-with-agent-to-agent-loops_1)(a)); an over-eager auditor inflates the validated-findings rate; escalations exceed capacity and age in the queue. Earliest signal: reviewer false-positive rate rising while human review time on escalations falls; triage misroute rate rising — attention decoupling from risk ([Part III §9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing_1)(b)).

**Stale specs — the standard drifts from the code.** Scenarios unchanged while code in their scope changes ([Part III §1 — executable specs](#1-executable-specifications-bdd-acceptance-criteria-with-requirement-traceability_1)(b)); ADR records orphaned from the index ([Part III §3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base_1)(d)); the critical-path list routing attention to yesterday's risks ([Part III §9 — risk triage](#9-risk-based-pr-triage-and-human-attention-routing_1)); constitution principles silently violated ([Part III §2 — spec-driven workflow](#2-spec-driven-development-workflow-spec-kit-kiro-tessl_1)(d)). Earliest signal: the gap between days-since-document-touched and days-since-code-changed widening ([Part III §3 — ADRs + knowledge base](#3-architecture-decision-records-plus-a-repo-local-knowledge-base_1)(a)); the monthly sweep finding more commits citing stale requirement IDs ([Part III §1 — executable specs](#1-executable-specifications-bdd-acceptance-criteria-with-requirement-traceability_1)(b)).

The three are coupled: stale specs produce gates that optimize the wrong target, false positives follow, fatigue sets in, and the specs stale further. The metrics above are the early-warning set; each analysis section names its healthy and degraded states.
## Appendix — Glossary

Terms used in this document that a reader might not know, in alphabetical order; the five historical cases' terms included. Each term links to a reference site verified reachable on 2026-12-07; the three entries with no canonical source (Drift, Ephemeral environment, Round-trip property) are unlinked.

- **[500 hPa](https://www.noaa.gov/jetstream/upper-air-charts/constant-pressure-charts-500-mb)** — an atmospheric pressure level (roughly 5,500 m altitude) used in weather analysis; the 500 hPa flow pattern is what the ENIAC's 1950 forecasts predicted.
- **[Aardvark](https://openai.com/index/introducing-aardvark/)** — OpenAI's agentic security researcher (announced 30 October 2025; renamed Codex Security 6 March 2026): continuously scans repositories against a threat model, validates exploitability in a sandbox, and proposes patches; reports 92% recall on golden repositories.
- **[ADR (architecture decision record)](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions.html)** — a short markdown file capturing one architecturally significant decision (context, decision, status, consequences); popularized by Michael Nygard's 2011 blog post.
- **[Alloy](https://alloytools.org)** — Daniel Jackson's formal specification language and analyzer for software designs expressed as sets and relations; the analyzer compiles assertions to SAT and searches for counterexamples within a user-defined scope (small-scope hypothesis).
- **[ArchUnit](https://www.archunit.org)** — a Java library for writing architecture rules (dependency directions, layering, cycles) as plain unit tests against compiled bytecode; a .NET port exists.
- **[ARTS (Automated Radar Terminal System)](https://en.wikipedia.org/wiki/Automated_Radar_Terminal_System)** — the FAA's computerized radar displays (ARTS I in service 1966, ARTS III from 1970) that replaced hand-moved paper strips with flight data on screen, letting one controller supervise more aircraft.
- **[Basel II / Basel III](https://www.bis.org/bcbs/)** — the international banking capital accords of the Basel Committee on Banking Supervision; Basel III (December 2010) added the non-risk-based leverage ratio as a backstop against model risk and measurement error.
- **[BDD (behavior-driven development)](https://en.wikipedia.org/wiki/Behavior-driven_development)** — introduced by Dan North around 2003–2006: describes system behavior as GIVEN-WHEN-THEN scenarios that are human-readable and executable as tests.
- **[Bill of materials (SBOM)](https://en.wikipedia.org/wiki/Software_bill_of_materials)** — an inventory of an artifact's components; an AI bill of materials extends the inventory to AI-generated artifacts and AI-touched dependencies.
- **[CDO (collateralized debt obligation)](https://en.wikipedia.org/wiki/Collateralized_debt_obligation)** — a structured product repackaging pools of loans (including subprime mortgages) into tranches with different risk profiles; priced before 2008 from a Gaussian copula with one unobservable correlation parameter.
- **[Canary / shadow deployment](https://martinfowler.com/bliki/CanaryRelease.html)** — canary: release to a small fraction of real traffic first and monitor before full exposure; shadow: run the new version against a copy of production traffic without serving its responses to users.
- **[Chaos probe](https://en.wikipedia.org/wiki/Chaos_engineering)** — a deliberately injected fault (dependency timeout, partial outage) used to test behavior assumptions in a controlled setting rather than during an incident; in the lineage of Netflix's Chaos Monkey and chaos engineering.
- **[Chrome DevTools Protocol (CDP)](https://chromedevtools.github.io/devtools-protocol/)** — the JSON-based remote-debugging protocol Chrome DevTools uses to instrument, inspect, debug, and drive Chromium-based browsers; the OpenAI harness wires it into the agent runtime for DOM snapshots, screenshots, and navigation.
- **[CodeRabbit](https://coderabbit.ai)** — a commercial AI code-review platform: Review (PR review), Triage (queue prioritization by value and risk), Explain (diff explanation), Verify (agentic user-journey testing with evidence), Secure/Security (vulnerability scans with sandbox validation).
- **[Consumer-driven contract](https://docs.pact.io)** — an interface agreement declared by a service's consumers (the interactions and response shapes they actually use) and verified on the provider side, so independently modified sides cannot drift silently; Pact is the reference tool.
- **[Constitution (spec-driven development)](https://github.com/github/spec-kit)** — spec-kit's file of high-level, project-wide principles (.specify/memory/constitution.md) applied to every change; the closest analog in this document is the Railway Clearing House's decree — one standard fixed centrally.
- **Drift** — in this document, the gap between what the system actually does and what any human can currently model, growing faster than checking capacity; also used for architecture drift (code diverging from its documented structure) and spec drift (code diverging from its spec).
- **[EARS notation (Easy Approach to Requirements Syntax)](https://alistairmavin.com/EARS)** — a structured-requirements notation (Mavin et al., 2009, developed at Rolls-Royce) constraining requirements to a small set of sentence templates, e.g., "WHEN <event> THE SYSTEM SHALL <response>"; used by Kiro's acceptance criteria.
- **[Effective challenge](https://www.federalreserve.gov/boarddocs/srletters/2011/SR1107.htm)** — SR 11-7's requirement that models be challenged by objective, informed parties able to understand and question them; in this document, applied to every automated checker.
- **[ENIAC](https://en.wikipedia.org/wiki/ENIAC)** — the first general-purpose electronic computer (1940s); its 1950 weather forecasts took about 24 hours of machine time each and were later found, on reanalysis, to be beaten by persistence (no forecast) in three of four cases.
- **Ephemeral environment** — a full instance of the application (with its own logs, metrics, traces) booted per change and torn down when the change completes.
- **[Feature flag](https://en.wikipedia.org/wiki/Feature_toggle)** — a runtime switch wrapping a code path so a change can be enabled, disabled, or rolled back without redeploying (aka feature toggle).
- **[False positive / false negative](https://en.wikipedia.org/wiki/Type_I_and_type_II_errors)** — a checker reporting a problem that does not exist / failing to report a problem that does; the two error rates every checker in this document must be calibrated against producer-independent ground truth.
- **[fast-check](https://github.com/dubzzz/fast-check)** — a property-based testing library for TypeScript and JavaScript (github.com/dubzzz/fast-check); generates random inputs from typed "arbitraries", shrinks counterexamples, defaults to 100 runs per property.
- **[Gaussian copula](https://en.wikipedia.org/wiki/Gaussian_copula)** — David Li's 2000 model of default correlation, used to price CDO tranches from one unobservable correlation parameter calibrated on calm-period data.
- **[GitHub Copilot code review](https://docs.github.com/en/copilot/concepts/agents/code-review)** — GitHub's AI reviewer for pull requests: severity-labeled comments with suggested changes, configurable effort levels (Lite/Balanced/Max), optional automatic reviews, "Fix with Copilot" hand-off to the cloud agent.
- **[GIVEN-WHEN-THEN](https://cucumber.io/docs/gherkin/)** — the BDD scenario template (Given = initial context, When = event, Then = expected outcome) for writing acceptance criteria in structured natural language; executed as tests by tools such as Cucumber, JBehave, and SpecFlow/Reqnroll.
- **[Golden repository](https://openai.com/index/introducing-aardvark/)** — a repository with known (and synthetically introduced) faults used to benchmark an auditor; Aardvark reports 92% recall on them. Distinct from a golden test suite, which is a curated representative scenario set the product must pass.
- **[Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law)** — the principle, named after Charles Goodhart, that a measure becomes a target and stops being a good measure once used for control; in this document, the failure mode where agents optimize the gates instead of the behavior.
- **[Graphite Diamond](https://graphite.dev)** — Graphite's AI code reviewer, launched as Diamond in March 2025 and folded into "Graphite Agent" in October 2025; codebase-aware PR comments inside Graphite's stacked-PR platform.
- **[Greptile](https://greptile.ai)** — a commercial AI code reviewer that indexes the codebase as a graph and reviews PRs with a swarm of agents, plus custom rules and the TREX test-writing agent.
- **[Hypothesis](https://hypothesis.works)** — the property-based testing library for Python (David MacIver et al.); generates inputs from strategies, stores and replays past counterexamples, shrinks failures.
- **[Idempotence](https://en.wikipedia.org/wiki/Idempotence)** — the property that applying an operation once or twice has the same effect; an invariant property-based tests commonly state at data boundaries.
- **[in-toto](https://in-toto.io)** — a supply-chain security framework and attestation format in which each step's actor signs a statement of what they did, so a consumer can verify every step of how software was produced.
- **[Invariant](https://en.wikipedia.org/wiki/Invariant_(computer_science))** — a property that must hold in all states or for all inputs of a system; the statement property-based tests and conformance rules check mechanically.
- **[Kiro](https://kiro.dev)** — AWS's agentic IDE (launched July 2025): per feature, generates requirements.md (user stories with EARS-format acceptance criteria), design.md, tasks.md, plus project-wide "steering" context files.
- **[Leverage ratio](https://www.bis.org/committees/bcbs/basel-framework/standard/lev)** — Basel III's simple, non-risk-based limit on a bank's capital relative to its total exposure; a backstop independent of the risk models being checked.
- **[LogQL](https://grafana.com/docs/loki/latest/logql/)** — the query language of Grafana Loki for log data (label selectors plus line filters and parsers); based on PromQL.
- **[Mechanistic interpretability](https://en.wikipedia.org/wiki/Mechanistic_interpretability)** — the reverse-engineering of the internal algorithms of trained models (e.g., induction heads in transformers); in this document, the logic of verifying the few internal structures where behavior is decided.
- **[Model cards](https://arxiv.org/abs/1810.03993)** — Mitchell et al.'s (FAT* 2019) documentation standard: structured, checkable claims about a model's performance, intended uses, and limitations, accepted when full traceability is impossible.
- **[Model checking](https://en.wikipedia.org/wiki/Model_checking)** — exhaustively checking a formal model against a property over a finite state space (TLA+'s TLC, the Alloy Analyzer), as opposed to sampling inputs as tests do.
- **[MOS (Model Output Statistics)](https://en.wikipedia.org/wiki/Model_output_statistics)** — regression equations (Glahn & Lowry, 1972) translating raw numerical-weather-model gridpoint output into the surface-weather elements forecasters deliver; the document's pattern for shrinking machine output to human-working scale.
- **[Mutation score](https://en.wikipedia.org/wiki/Mutation_testing)** — the share of injected mutants a test suite kills; the objective measure of whether tests actually constrain behavior.
- **[mutmut](https://github.com/boxed/mutmut)** — the mutation testing tool for Python (Anders Hovmöller, [github.com/boxed/mutmut](https://github.com/boxed/mutmut)); applies subtle source mutations, runs the suite, and reports killed/survived mutants with an interactive browser.
- **[Observability](https://en.wikipedia.org/wiki/Observability)** — the ability to infer a system's internal state from the signals it emits: logs (events), metrics (numbers over time), traces (causally linked request paths).
- **[Pact](https://pact.io)** — the reference consumer-driven contract testing tool: consumer tests record expected request/response interactions as a pact file; the provider pipeline verifies them against the real provider.
- **[Pitest](https://pitest.org)** — PIT, the mutation testing system for Java and the JVM (Henry Coles, [pitest.org](https://pitest.org)); operates on bytecode with coverage-based test selection, making mutation testing practical at industrial scale.
- **[PromQL](https://prometheus.io/docs/prometheus/latest/querying/basics/)** — the Prometheus query language for selecting and aggregating time-series metrics in real time.
- **[Provenance trailer](https://git-scm.com/docs/git-interpret-trailers)** — a machine-readable metadata line in a git commit message stating who/what produced the change (author kind, tool, model version), e.g., "Co-authored-by: Claude" or "🤖 Generated with Claude Code"; the unit of the inventory in [technique 10 — provenance tracking](#10-provenance-and-lineage-tracking-of-ai-generated-changes).
- **[QuickCheck](https://en.wikipedia.org/wiki/QuickCheck)** — the original property-based testing tool (Claessen & Hughes, ICFP 2000) for Haskell: properties are stated as functions and tested on randomly generated inputs with counterexample shrinking.
- **[Recall](https://en.wikipedia.org/wiki/Precision_and_recall)** — the share of real problems a checker detects (true positives over all real positives); the auditor benchmark metric in [technique 14 — audit agents](#14-continuous-autonomous-audit-agents) (Aardvark: 92% on golden repositories).
- **Round-trip property** — the invariant parse(serialize(x)) == x for serializers and parsers; a property-based test at data boundaries checks it across generated inputs.
- **[S1 index](https://cawcr.gov.au/projects/verification/verif_web_page.html)** — an objective weather-verification score (Teweles & Wobus, 1954) comparing forecast fields against observations; the document's example of continuous scoring against reality.
- **[SCAP (Supervisory Capital Assessment Program)](https://en.wikipedia.org/wiki/Supervisory_Capital_Assessment_Program)** — the Federal Reserve's February–May 2009 stress test of the 19 largest U.S. bank holding companies under one common adverse scenario; identified a $185 billion capital shortfall that fell to $75 billion after capital raising.
- **[SLSA (Supply-chain Levels for Software Artifacts)](https://slsa.dev)** — a specification (slsa.dev, v1.0) of Build levels L1–L3 describing increasing trust in the build platform, with signed provenance attestations describing how artifacts were built.
- **[SR 11-7](https://www.federalreserve.gov/boarddocs/srletters/2011/SR1107.htm)** — Federal Reserve and OCC guidance (April 2011) requiring a complete inventory of every model, independent validation, and "effective challenge" by objective, informed parties.
- **[SpecFlow](https://specflow.org)** — the .NET BDD tool (2009–2024): executes Gherkin (GIVEN-WHEN-THEN) feature files as tests via bindings; acquired by Tricentis in 2020, end-of-life December 31, 2024, community fork Reqnroll. Not to be confused with the spec-driven-development tools (spec-kit, Kiro, Tessl).
- **[spec-kit](https://github.com/github/spec-kit)** — GitHub's open-source spec-driven development toolkit (the `specify` CLI; slash-command skills for constitution, specify, plan, tasks, with clarify/checklist/analyze/implement/converge quality gates).
- **[Stressed VaR](https://www.bis.org/publ/bcbs158.htm)** — the Basel Committee's July 2009 stressed Value-at-Risk measure, calibrated to a 12-month period of significant financial stress rather than calm-period data.
- **[Stryker](https://stryker-mutator.io)** — the mutation testing family for JavaScript/TypeScript (StrykerJS), .NET (Stryker.NET, joined 2018), and Scala (Stryker4s); [stryker-mutator.io](https://stryker-mutator.io).
- **[Survivor mutant](https://en.wikipedia.org/wiki/Mutation_testing)** — an injected fault the test suite fails to detect; a concrete behavior gap, fed back to the authoring agent as a test seed.
- **[Tessl](https://tessl.io)** — the company founded by Guy Podjarny; its products (launched September 2025) are the Tessl Framework (closed beta; plans/specs/tests for agents) and the Tessl Spec Registry (open beta; 10,000+ version-accurate usage specs for libraries); pushes toward spec-as-source, marking generated code "GENERATED FROM SPEC - DO NOT EDIT".
- **[Threat model](https://en.wikipedia.org/wiki/Threat_model)** — a documented statement of what the system defends, what the attack surface is, and against whom; the repo artifact the audit agent ([technique 14 — audit agents](#14-continuous-autonomous-audit-agents)) scans against.
- **[TLA+](https://lamport.azurewebsites.net/tla/tla.html)** — Leslie Lamport's formal specification language (set theory + first-order logic + temporal logic); systems are specified as a single formula and checked with the TLC model checker, which prints minimal error traces.
- **[Traceability matrix](https://en.wikipedia.org/wiki/Traceability_matrix)** — the requirement→scenario→test→commit linkage created by requirement IDs cited across specs, tests, and commits; queryable during an incident (pick a requirement, get everything linked to it).
- **[TraceQL](https://grafana.com/docs/tempo/latest/traceql/)** — the query language of Grafana Tempo for selecting spans and traces in distributed tracing data.
- **[Transponder](https://en.wikipedia.org/wiki/Transponder)** — the aircraft beacon that automatically reports identity and altitude to ground radar (FAA adoption circa 1961), replacing radio-based identification; the document's pattern for automatic self-reporting on a standard channel.
- **[VaR (Value at Risk)](https://en.wikipedia.org/wiki/Value_at_Risk)** — a single daily number estimating the potential loss of a portfolio at a given confidence level and horizon; J.P. Morgan's 1989 "4:15 Report" system made it an industry standard, and the Basel Committee's 1996 amendment let banks compute capital from internal VaR models.
- **[Vector](https://vector.dev)** — the open-source observability data pipeline written in Rust (vector.dev; maintained by Datadog's open-source team) that collects, transforms, and routes logs, metrics, and traces.
- **[Victoria logs / metrics / traces](https://docs.victoriametrics.com/)** — the open-source storage databases VictoriaLogs, VictoriaMetrics, and VictoriaTraces in the VictoriaMetrics ecosystem (together "VictoriaStack"); the storage backends in the OpenAI harness's per-worktree observability stack.

## Sources and working documents

This deliverable consolidates three working documents, kept alongside it in the same folder and unchanged:

- [`[cognitive-bottlenecks.md](https://cognitive-bottlenecks.md)`](https://github.com/Joeppie/innovation-cognitive-bottlenecks/blob/main/docs/cognitive-bottlenecks.md) — the five historical cases, each researched independently by a separate agent
- [`[se-candidates.md](https://se-candidates.md)`](https://github.com/Joeppie/innovation-cognitive-bottlenecks/blob/main/docs/se-candidates.md) — phase 1: the candidate harvest (source of [Part II](#part-ii-candidate-techniques))
- [`[se-analysis.md](https://se-analysis.md)`](https://github.com/Joeppie/innovation-cognitive-bottlenecks/blob/main/docs/se-analysis.md) — phase 2: the per-technique analysis (source of [Part III](#part-iii-per-technique-analysis))
- [`[se-combinations.md](https://se-combinations.md)`](https://github.com/Joeppie/innovation-cognitive-bottlenecks/blob/main/docs/se-combinations.md) — phase 3: the combinations and the overall stack (source of [Part IV](#part-iv-combinations-and-the-overall-stack))

Sources fetched for the candidate harvest. Note on sourcing: the websearch integration returned no results for every query attempted; sources below were gathered by direct fetch.

- Birgitta Böckeler, "Harness Engineering — first thoughts," [martinfowler.com](https://martinfowler.com), 17 Feb 2026
- Birgitta Böckeler, "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl," [martinfowler.com](https://martinfowler.com), 15 Oct 2025
- Ryan Lopopolo (OpenAI), "Harness engineering: leveraging Codex in an agent-first world," [openai.com](https://openai.com), 11 Feb 2026
- OpenAI, "Introducing Aardvark: OpenAI's agentic security researcher," [openai.com](https://openai.com), 30 Oct 2025
- CodeRabbit product pages (Review, Triage, Explain, Security, Verify), [coderabbit.ai](https://coderabbit.ai), accessed 7 Dec 2026
- DORA research program page, [dora.dev/research](https://dora.dev/research) (2025 report summary: "AI acts as an amplifier, but the greatest returns come from focusing on the underlying sociotechnical systems")
- Historical-case sources: listed per case in [`[cognitive-bottlenecks.md](https://cognitive-bottlenecks.md)`](https://github.com/Joeppie/innovation-cognitive-bottlenecks/blob/main/docs/cognitive-bottlenecks.md)