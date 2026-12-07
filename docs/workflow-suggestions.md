# Suggestions for "Keeping software engineers in control of AI-generated change"

> Owner decision, 2026-12-07: this material goes INTO the document as a closing
> "What now?" section (between Part IV and the glossary), not as a standalone
> artifact and not as a new numbered candidate. The section leverages AI to do
> the standing-up rather than hiding from it. This report stays as the record of
> what was mined and what was dropped.

Source session: `ses_db05f75d5ffe7nrJ4RO6YzQNR9` ("AI-assisted code review"), read in full — 8 messages (3 owner, 5 assistant), 14,186 characters; message count and end-of-last-message verified against the session store.
Target document: `se-deliverable-enriched.md` in this folder (canonical source of the published page).
Date: 2026-12-07. Research and writing only — the document, the repo, and the published page were not touched.

Verification honesty note: I read the foreword, management summary, "How this document was made", Part I solution patterns (P1–P8), the Part II overview table and sections 1–4, 8–10, 13–16 in full, Part IV in full (§1–§7 including the checker-independence invariant and the minimal-five paragraph), the glossary, and the sources list. I did not read in full: the Part I case narratives (lines 104–246), the detail sections for candidates 5–7 and 11–12, and the Part III per-technique analyses. For those I used the overview-table rows and the Part IV cross-references. No suggestion below depends on the unread portions.

---

## 1. What the session contains

The session has three owner turns. The first ("how long would a human take to read the page, and what is the brief takeaway for a software engineer struggling with code reviews") produced a restatement of the document's own content — reading-time estimate plus a six-point summary that maps onto existing sections. It contains no new workflow ideas; the assistant's summary points are the document's minimal five plus the checker-independence invariant and the feedback loop.

The two turns that carry workflow speculation:

**Turn 2 — owner:** "Define a workflow that we could use today on any repo that implements the minimal five? What'd that look like?"
The assistant's elaboration (owner commissioned it; the shape is the assistant's) is a six-stage workflow:

1. **Standard** — a `constitution.md` of 5–10 immutable principles plus a `specs/` directory with a one-page template (requirements / design / tasks); plus a declared critical-path list (auth, payments, data migrations, public API contracts, infra) as a maintained artifact that routing keys off.
2. **Conformance gate** — the top ~10 rules as build-failing checks, not review comments; start with 5 and grow to 10. Named examples: ArchUnit / import-linter / dependency-cruiser (layering), gitleaks (secrets), semgrep (SAST), type-check, lint, "no new untested public function", spec-vs-code agreement.
3. **AI review** — an AI reviewer on 100% of PRs emitting a semantic summary plus risk flags and escalations; tools named: CodeRabbit, Copilot review, Graphite Diamond, Qodo, or a script against a local model; configure it to track its own false-positive rate.
4. **Risk triage** — three lanes: auto-merge (docs, comments, test-only, lint/config, dependency patches; CI green, no human), standard (1 approval + read the summary), critical (2 approvals + canary mandatory).
5. **Delivery backstop** — risky changes behind a feature flag, canary rollout, automated rollback; minimal version without flag infra: config/env flag and manual staged rollout.
6. **Feedback loop** — conformance violation → rule list; reviewer false positive → reviewer config; triage misroute → scores; canary rollback → spec and critical-path list.

Plus: a seven-step "PR walking through it" narrative, a stand-up order with rough effort estimates (30–45 min constitution; 1–2 h CI conformance; 30–60 min AI reviewer; 30–60 min CODEOWNERS/branch protection/auto-merge; ongoing flags), the checker-not-producer invariant restated, and an offer to specialize per language/deployment.

**Turn 3 — owner (the genuinely speculative one):** "So, theoretically. Could an AI-assisted tool and workflow exist to help set up the repository shape/ assisted by skills/templates/tools/submodules to greatly shape greenfield or brownfield development?"
The assistant's elaboration:

- A decomposition: **templates** carry the skeleton (constitution, specs layout, CI gate config, CODEOWNERS, flag/canary stub); **skills** carry the procedures (bootstrap-repo, audit-brownfield, wire-gates, set-triage), versioned and reviewable; **tools** carry the enforcement engines; **submodules / pinned packages** carry the distributed standard — one standard fixed centrally and pushed to every repo (the railway-GMT / FAA move), mechanism optional (submodule, pinned template repo, CLI, or Tessl-style spec registry).
- Greenfield is templating (low risk, done in an afternoon). Brownfield is a loop: **Discover** (read the repo, infer critical paths and architecture; output is a proposed shape, not a mutation) → **Propose** (target shape as a diff a human approves; nothing applied silently) → **Stage adoption** (incremental and reversible; gates start as warnings, become build-failing once tuned; auto-merge and canary come last) → **Feed back** (false positives, misroutes and rollbacks update the templates and rules, so the next repo starts smarter).
- The recursive catch: the shaping tool is itself a producer, so the checker-not-producer invariant applies one level up — it proposes, a human approves, never auto-reshape; its output is calibrated against ground truth (did the gates it proposed catch real problems; how often is its inferred critical-path list wrong); the skills and templates are versioned, reviewed artifacts that go stale too. It would induce the same three failure modes (Goodharted gates, alert fatigue, stale templates).
- Existing fragments named: spec-kit's `specify init` (greenfield templating half), OpenAI's harness pattern (AGENTS.md + docs/ as repo-shape-as-system-of-record), doc-gardening/cleanup agents (standing brownfield shaping agents), skill systems (the "skills" decomposition).
- An offer to sketch a bootstrap skill plus a pinned "standards" submodule layout, split greenfield-safe vs brownfield-discovery-first. The sketch was never made; the session ends here.

**Where the speculation is thin.** No named product or published reference for the repo-shaping tool as a whole — only adjacent fragments. No concrete calibration metric for the shaper. No ownership, versioning, or update model for a shared standards artifact, and no security discussion of distributing the standard itself. The effort numbers in turn 2 are unsourced. The owner contributed two prompts; nearly all elaboration is the assistant's.

---

## 2. Suggested additions

Status vocabulary: **already covered** (the session restates the document), **partially covered** (the substance exists, the packaging or a concrete detail is missing), **genuinely new** (no section carries it). Section ids are the document's anchors.

### S1 — An adoption runbook for the minimal five

- **Idea:** the six-stage workflow as a stand-up sequence on an existing repo, with a first-action per stage and a PR walkthrough.
- **Status:** partially covered. Part IV §6 ("The overall stack", `6-the-overall-stack`) has the pipeline-ordered stack, Figure 9 with the ★ minimal five, a feedback annotation, and the "Minimal viable version from zero" paragraph naming the five and the add/defer order. What it does not have: an adoption sequence, first actions, or what one PR looks like walking the stack. The words "runbook" and "walkthrough" appear nowhere in the document.
- **Where it fits:** Part IV §6, a new subsection right after the "Minimal viable version from zero" paragraph and before §7 failure modes.
- **Proposed content (draft, document voice):**

  > **Standing up the minimal five on an existing repo.** The five are adopted in pipeline order, each before the one that depends on it.
  > 1. Write `constitution.md` (5–10 principles that apply to every change) and a one-page spec template; declare the critical-path list as a versioned artifact (candidate 2, candidate 9).
  > 2. Encode the top five conformance rules as build-failing checks; grow to ten as the team tunes them (candidate 4).
  > 3. Turn on the AI reviewer on 100% of PRs with a semantic summary and escalation flags; configure false-positive tracking from day one (candidate 8).
  > 4. Route attention: CODEOWNERS and branch protection for the critical paths, one approval for the standard lane, auto-merge for the docs/tests lane on green checks (candidate 9).
  > 5. Put risky changes behind a flag with a canary stage and automated rollback on the critical paths (candidate 13).
  >
  > A PR then walks the stack: the author edits the spec before code; conformance failures stop the PR before any human looks; the AI reviewer posts the summary and the escalations; triage scores the PR and routes it; the human reads the summary, the escalations, and the spec diff — not the raw code; critical changes merge per lane and ship behind a flag; whatever failed feeds back into specs, rules, reviewer config, and triage scores.
  >
  > On a brownfield repo, gates ramp instead of landing all at once (see S4), and auto-merge and canary come last.

  (The session's minute-level effort estimates were deliberately left out — see D1.)
- **Sourcing:** none needed; it is a re-packing of sourced material. Keep the effort claims out or mark them explicitly illustrative.

### S2 — Repository-shaping agent (bootstrap and brownfield retrofit) as a new candidate

- **Idea:** a tool or agent that applies the whole stack's shape to a repo — templates for the skeleton, skills for the procedures, pinned standards artifacts for distribution — greenfield by templating, brownfield by a discover→propose→stage→feed-back loop.
- **Status:** genuinely new. Fragments exist and are sourced — `specify init` scaffolding (candidate 2, `2-spec-driven-development-workflow-spec-kit-kiro-tessl`), repo-shape-as-system-of-record (candidate 3, `3-architecture-decision-records-plus-a-repo-local-knowledge-base`), standing retrofit agents (candidate 15, `15-garbage-collection-agents-and-golden-principle-enforcement`), central standard (Part IV §1, `1-railway-time-one-standard-distributed-automatically`) — but no section describes applying the stack's shape to an existing repo, and the words "bootstrap" and "brownfield" appear nowhere in the document.
- **Where it fits:** a new Part II section (17) with a row in the overview table, a chip in Figure 9's intake stage, a mention in the §6 deferred tier, and a glossary entry. It is the natural home for S3, S4, S7's brownfield hook and S5.
- **Proposed content (draft skeleton in the document's candidate structure):**

  > ### 17. Repository-shaping agents (bootstrap and brownfield retrofit)
  > An agent or toolkit that lays the stack's shape onto a repository: templates carry the skeleton (constitution, spec layout, CI gate configuration, CODEOWNERS, flag stubs), skills carry the procedures (bootstrap, audit, wire gates, set triage), and pinned standards artifacts distribute the rules across repositories. Greenfield is templating; brownfield is a loop — discover the repo's structure and propose a critical-path list, propose the target shape as a diff, adopt in reversible stages, feed failures back into the templates.
  >
  > **Pattern match:** P3 (institutional standards, fixed centrally and codified) + P8 (explicit mechanical rules).
  >
  > **Stub/extrapolation:** extrapolation — no sourced product runs the whole loop. The fragments are real: spec-kit's `specify init` scaffolds a spec workspace; the harness pattern keeps repo shape as a system of record in AGENTS.md plus docs/; cleanup and doc-gardening agents are standing retrofit agents. The design constraints come from the stack's own invariant (see S3): the shaper proposes and a human approves — never auto-reshape; the shaper's output is calibrated against ground truth; the skills and templates are versioned, reviewed artifacts.
  >
  > **Concrete example.** A retrofit run on an existing service reads the repo, proposes a critical-path list (auth, payments, migrations) and ten candidate conformance rules as a diff. A human confirms the list, deletes two rules, and merges. Gates land as warnings for two weeks, then as build failures. The rule list and the inferred paths are stored in the pinned standards artifact, so the next repo starts from them minus this repo's false positives.
  >
  > **Named frameworks and tooling.** spec-kit (sourced, candidate 2), Tessl spec registry as a distribution mechanism (sourced, candidate 2), ossf/allstar for org-wide policy enforcement (sourced, candidate 15); git submodules or a pinned template repo need no citation.
  >
  > **Sources.** Needs a verified source for the category as a whole; as of 2026-12-07 none is cited. Mark the entry extrapolation per the document's own convention ("each entry marks what is sourced and what is extrapolation").
- **Sourcing:** the fragments are already sourced inside the document; the category claim must stay marked extrapolation (see D2). If a published reference for repo-bootstrap tooling is wanted, it needs a verified source — do not invent one.

### S3 — The shaper is itself a producer: the invariant one level up

- **Idea:** extend the checker-not-producer invariant to the tooling that installs the stack: propose/approve only, calibration against ground truth, versioned and reviewed skills/templates.
- **Status:** genuinely new as an extension. The invariant is stated strongly for every stage's checker (§6 invariant paragraph and Figure 8; management summary key findings; Part IV §4 residual gap), but nothing applies it to the meta-level tooling that lays down the stack.
- **Where it fits:** one sentence appended to the §6 invariant paragraph, and the stub of the new candidate 17 (S2).
- **Proposed content (draft):**

  > The same invariant applies one level up. The tool that lays down the stack — a bootstrap or retrofit agent — is itself a producer: it writes the constitution, the specs and the conformance rules. A shaper that silently reshapes repositories is exactly the unreviewed authority the stack exists to prevent. So the shaper proposes and a human approves — never auto-reshape; its output is calibrated against ground truth (did the gates it proposed catch real problems; how often is its inferred critical-path list wrong); and the skills and templates that shape repositories are versioned, reviewed artifacts that are staleness-checked like the specs they install, because they go stale too.

- **Sourcing:** none needed; it extends an existing sourced invariant.

### S4 — Staged gate adoption on brownfield repos (warnings first, then blocking)

- **Idea:** new conformance rules start as warnings and become build failures once the team has tuned them against real diffs; auto-merge lanes and canary requirements come last; nothing in the adoption path is irreversible.
- **Status:** genuinely new. Candidate 4 (`4-architecture-conformance-tooling-and-static-analysis`) assumes rules fail the build from adoption; the document never discusses a warn→block ramp. "Advisory" appears nowhere; the five "warn" hits are unrelated.
- **Where it fits:** one sentence in candidate 4's stub/extrapolation, and the brownfield note in the S1 runbook.
- **Proposed content (draft):**

  > On an existing repo, gates ramp rather than land at full strength: new conformance rules start as warnings and become build failures only after the team has tuned them against real diffs, so mis-specified rules are found before they block merges; auto-merge lanes and canary requirements come last, after the gates they depend on are stable. A rule can be demoted and a lane reopened; nothing in the adoption path is irreversible.
- **Sourcing:** the ramp is a practice recommendation, not a cited fact. If an industry example is wanted (CI tools with advisory vs blocking gates), it needs a verified source; otherwise present it as the document's recommendation without a citation.

### S5 — Distributing the standard itself: pinned artifacts, mechanism choice, ownership

- **Idea:** the constitution, rule list and CI gate configuration are artifacts that drift across repos unless versioned and pushed; name the mechanisms (pinned standards submodule, template repo, CLI, spec registry) and the ownership/update path; treat the standard as supply-chain surface.
- **Status:** partially covered. Part IV §1 (`1-railway-time-one-standard-distributed-automatically`) says the constitution and rule list are fixed centrally and names conformance tooling as the distribution mechanism; candidate 2 mentions the Tessl registry distributing versioned specs; candidate 15 cites ossf/allstar for org-wide policy. What is missing: the distribution of the standard's own artifacts as versioned, pinned, reviewed things, with a mechanism choice and an owner.
- **Where it fits:** Part IV §1(b) interaction text or its residual paragraph; optionally one sentence in candidate 2's "Named frameworks and tooling".
- **Proposed content (draft):**

  > "One standard, distributed automatically" also needs a distribution mechanism for the standard itself. The constitution, the rule list and the CI gate configuration drift apart across repositories unless they are versioned artifacts that are pushed to every repo: a pinned standards submodule or template repo, a CLI that lays down and updates the configuration, or a spec registry distributing versioned rules (candidate 2). Whichever mechanism is chosen, the artifact has an owner and an update path; org-wide policy enforcement tooling (ossf/allstar, candidate 15) is the existing analog. A distributed standard is also supply-chain surface: a stale or compromised standards artifact rewrites every repository's gates, so pinning, review, and provenance (candidate 10) apply to the standard itself.
- **Sourcing:** ossf/allstar, Tessl and spec-kit are already sourced in the document. The supply-chain-surface sentence is a risk statement; if a concrete incident is wanted as support, it needs a verified source — none is cited here.

### S6 — Conformance menu: secret scanning and per-ecosystem layering tools

- **Idea:** add secret scanning and non-JVM layering tools to candidate 4's menu, and the "no new untested public function" rule class.
- **Status:** partially covered. Candidate 4 names ArchUnit, Semgrep, SonarQube, Ruff and ESLint; "gitleaks", "secret", "import-linter" and "dependency-cruiser" appear nowhere in the document. The rule classes "no new untested public function" and "spec-vs-code agreement" are absent from candidate 4 (agreement is in candidate 2).
- **Where it fits:** candidate 4's "Named frameworks and tooling" and stub; candidate 9's example artifact lane list stays as it is (see T2/D6).
- **Proposed content (draft bullets):**

  > Rule classes beyond layering: secret scanning (gitleaks) as a build-failing check; "no new untested public function"; spec-vs-code agreement (candidate 2). Per-ecosystem layering tools alongside ArchUnit: import-linter (Python), dependency-cruiser (JavaScript/TypeScript).
- **Sourcing:** gitleaks, import-linter and dependency-cruiser are real open-source projects; per the document's own convention, collect stars/downloads and verify URLs on the day of addition before naming numbers. Do not import any figure from the session.

### S7 — The critical-path list as a named practice, with a brownfield inference hook

- **Idea:** promote the critical-path list from example artifact to named practice in candidate 9's stub text; for existing repos it starts as an inferred proposal that a human confirms before it routes anything.
- **Status:** already covered in substance — the list appears in candidate 9's example artifact (`9-risk-based-pr-triage-and-human-attention-routing`), §7's stale-specs failure mode, and §4's residual gap. The gap is small: candidate 9's stub prose never names it, and nothing says how an existing repo's list is produced.
- **Where it fits:** one sentence in candidate 9's stub; the inference hook cross-references S2.
- **Proposed content (draft):**

  > Maintain an explicit critical-path list (auth, payments, data migrations, public API contracts, infrastructure) as a versioned artifact: triage routing keys off it, and the list itself is reviewed whenever the stale-specs signal fires (section 7). On an existing repo the list starts as a proposal inferred from the codebase and confirmed by humans before it routes anything (candidate 17).
- **Sourcing:** none needed.

### S8 — Degraded backstop for repos without flag or traffic-staging infrastructure

- **Idea:** name the fallback when the canary stage cannot be stood up: config/env flag, manual staged rollout, rehearsed rollback — and record the weaker backstop rather than hiding it.
- **Status:** genuinely new. Candidate 13 (`13-progressive-delivery-feature-flags-canary-and-shadow-deployment-targeted-chaos-probes`) assumes traffic staging exists; the document never says what the minimal five degrade to without it, even though the session's "stand up today on any repo" claim runs straight into this.
- **Where it fits:** one sentence in candidate 13's stub, or a footnote in the S1 runbook.
- **Proposed content (draft):**

  > Repositories without flag or traffic-staging infrastructure have a degraded backstop: wrap the risky change in a config or environment flag, stage the rollout manually, and rehearse the rollback path before the change ships. The backstop is weaker — exposure is not measured and rollback is not automatic — and the weakness is recorded, not hidden.
- **Sourcing:** none needed; it is a design statement consistent with candidate 13's own P7 logic.

### S9 — Cross-repository feedback: failures update the shared standard

- **Idea:** repo-level failure evidence that generalizes (a rule that keeps misfiring, a reviewer pattern that keeps false-positiveing, a critical-path miss) propagates to the shared standards artifact, so the next repo starts from the correction; the update is itself a reviewed change to the standard.
- **Status:** genuinely new. The feedback loop in Figure 9 and §6 is per-repository (failures → specs, rules, reviewer config, triage scores). Nothing describes evidence leaving one repo and updating the standard others receive.
- **Where it fits:** the §6 feedback annotation or the S5 distribution paragraph; the brownfield loop's "Feed back" step in candidate 17.
- **Proposed content (draft):**

  > Feedback is per-repository today (Figure 9). Failure evidence that generalizes — a rule that keeps misfiring, a reviewer pattern that keeps false-positiveing, a critical-path miss — should propagate to the shared standards artifact so the next repository starts from the correction (section 5 above). The update is itself a reviewed change to the standard, never an automatic write.
- **Sourcing:** none needed; mark as extrapolation if it stands alone from S2/S5.

---

## 3. Tensions and gaps

**Tensions with the document or its thesis:**

1. **"Any repo, today" vs infrastructure assumptions.** The session's workflow claims to stand up on essentially any repo, but stages 4–5 assume CI, branch protection, deploy staging and traffic. The document is more careful: it rates ease per technique and marks several candidates low-ease. If the S1 runbook is added, it must keep that honesty — the degraded path (S8) is part of it.
2. **The session's auto-merge lane is broader than the document's, and conflicts with it.** The session puts "lint/config" and "dependency patches" in the auto-merge lane. Candidate 9's own example artifact lists `.github/workflows/` as high-risk with auto-merge forbidden, and requires two approvals on critical paths. Config changes can change the gates themselves, and dependency bumps change behavior. The session's lane would weaken the document's backstop logic; see D6.
3. **The shaper idea can cut against the thesis if packaged wrong.** "AI sets up your repository shape" contradicts the title's claim — engineers stay in control — unless it ships with propose/approve and calibration (S3). The owner's own framing ("theoretically… could exist") is speculative; the document's discipline is to mark such claims as extrapolation.

**Gaps the session raises that the document does not address at all:**

- **Brownfield inference.** How an existing repo's critical-path list and architecture are inferred is untouched; candidates 12 and 14 are adjacent but neither does it. Candidate 17's discover step is the only place it could live.
- **Ownership, versioning and update path of a shared standard.** Who owns the constitution others receive, how updates roll out, and what happens to repos that lag — no section addresses this (S5).
- **Supply-chain trust of the distributed standard.** A stale or compromised standards artifact rewrites every repo's gates; candidate 10 covers artifact provenance, not the standard's own distribution (S5).
- **Stack-level adoption cost.** The document rates ease per technique but never gives a stack-level adoption picture; the session offered rough times, which are unsourced (D1) — if anything is added, it should be ordering, not minutes.

---

## 4. Do-not-add list

- **D1 — The session's minute-level effort estimates** ("~30–45 min", "~1–2 h", "done in an afternoon"). Unsourced, stack-specific, and they date fast; the document's ease ratings are its honest instrument. Keep ordering, drop times.
- **D2 — Any claim that repo-shaping tools already exist as a category.** The session names only adjacent fragments (`specify init`, the harness pattern, cleanup agents). Presenting fragments as evidence the tool exists would overclaim; candidate 17 must carry the document's extrapolation marker.
- **D3 — The meta-reference to the assistant's own runtime** ("this very skill system is the skills decomposition"). It is an observation about the chat tooling, not a citable engineering practice, and it does not transfer to a reader's repo.
- **D4 — The session's tool-recency claims** (which reviewers "could be used today", Diamond/CodeRabbit status). The document already marks closed-core recency as unverified with collection dates; importing the session's looser claims would break that convention.
- **D5 — The reading-time/summary logistics** (24,000 words, 2–3 hours). Session logistics, not document content.
- **D6 — Widening the auto-merge lane to dependency patches or CI config.** It contradicts candidate 9's own high-risk list (`.github/workflows/`, auto-merge forbidden) and the two-approvals rule; dependency bumps and config edits change behavior and can change the gates themselves. If a dependency lane is ever added, it must be gated on behavior-change review plus canary, not on green checks alone.

---

*End of report. Nothing outside this file was modified.*