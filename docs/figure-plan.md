# Figure plan — pass 1: where images belong in se-deliverable-enriched.md

Format rules for every figure (pass 2 must follow these):
- Inline SVG inside a `<figure>` block with `<figcaption>`; blank lines around the HTML block so markdown passes it through.
- ~720px wide viewBox, scales down on narrow screens; system fonts only; no external assets, scripts, or remote styles.
- Print-friendly: neutral background, dark strokes, one or two accent colors; must survive chromium print-to-pdf.
- Accessibility: `<title>` inside the SVG plus `role="img"` and `aria-label` on the `<svg>`.
- Validate well-formed XML after writing (xmllint).
- Labels use the document's own terms (candidate numbers/names), so figures cross-reference cleanly.

| ID | Placement | Priority | Content spec |
|----|-----------|----------|--------------|
| F1 | Part I, directly after the Problem statement paragraph | core | Production-vs-verification gap: two curves over time — AI output rate (steep rise) vs human checking capacity (flat); shaded gap labeled "drift: unreviewed changes, architecture drift, undiscovered bugs". |
| F2 | Part I, end of "The five cases in brief" | secondary | Timeline 1840s–2020s with five stops; each stop: case name, trigger event (Valley Falls 1853; ENIAC 1950; Staten Island 1960; 2006–09 crisis; ImageNet 2012), fix keyword (GMT 1847/1883; MOS 1972; transponders/ARTS; SCAP/SR 11-7; LIME/SHAP/model cards). |
| F3 | Part II, candidate 1 (Executable specifications) | core | Traceability chain: requirement ID → GIVEN-WHEN-THEN scenario → test → commit; gate box: "no scenario edit, no merge"; query path during incident (requirement → everything linked). |
| F4 | Part II, candidate 2 (Spec-driven workflow) | core | The spec loop: constitution (fixed principles) → spec edited BEFORE code → agent generates code → agreement check (fails build on disagreement) → spec feeds agent context next round. Small side-note boxes: spec-kit (constitution/specify/plan/tasks), Kiro (requirements EARS/design/tasks), Tessl (spec-as-source). |
| F5 | Part II, candidate 5 (Mutation testing gate) | core | Mutation gate flow: code under test → inject N mutants → run suite → killed vs survived counts → mutation score vs threshold → survivors fed back as seeds for the authoring agent. Threshold pass/fail decision box. |
| F6 | Part II, candidate 8+9 (AI review + risk triage) — one combined figure placed at candidate 9 | core | PR pipeline: PR → AI reviewer (semantic summary + risk score) → authoring-agent loop; branch: low-risk auto-merge lane vs high-risk → strongest reviewer / two approvals; side panel: weekly attention-vs-risk view. |
| F7 | Part II, candidate 13 (Progressive delivery) | core | Delivery flow: shadow traffic → canary (small % real traffic) → full exposure; rollback trigger line (error-rate / latency regression); chaos probes pointed at highest-churn modules; flags allow instant rollback. |
| F8 | Part IV §6, at the "checker must not collapse into the producer" paragraph | core | Checker-independence invariant: producer model and checker model both emit verdicts on a change; calibration loop connects checker to ground truth independent of the producer; dashed red failure path: checker calibrated only against producer output → "self-attestation" label. |
| F9 | Part IV §6, after the five stage paragraphs (before "Minimal viable version") | core (flagship) | The overall stack: five stage columns (intake → pre-merge → review → deploy → runtime/drift), candidate numbers mapped into each stage, feedback arrows from every stage's failure evidence back into intake (specs, rules, reviewer config, triage scores). Minimal-viable-five highlighted. |
| F10 | Part II, candidate 6 (Property-based testing) | optional | PBT loop: stated invariant → generator → hundreds of random inputs → counterexample found → shrinking → concrete bug report to authoring agent. |
| F11 | Part II, candidate 7 (Contract testing) | optional | Two services: consumer expectations declared → provider pipeline verifies contracts → agent edits provider in separate PR → build fails naming the consumer and interaction. |

Pass-2 instructions: read se-deliverable-enriched.md, insert figures at the placements above (locate the exact paragraph/heading named), draw each per spec, validate XML, touch nothing else. If an enriched-section anchor moved, place relative to the nearest stable heading and note the change in the reply.