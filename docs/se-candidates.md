# Phase 1: candidate techniques for the AI-code cognitive bottleneck

**Problem statement.** AI systems now write and change code faster than human engineers can model, understand, or verify it. Engineers are reduced to checking: pull-request reviews happen, but between reviews changes accumulate, architecture drifts, and bugs stay undiscovered or ununderstood. The domain is combinatorial (any change can interact with any other), output rates are far higher than in the five historical cases, and system behavior is observable mainly through tests and telemetry rather than direct inspection. This is the same cognitive drift as railway time, numerical weather prediction, jet-age ATC, pre-2008 risk models, and deep-learning black boxes — probably worse.

Note on sourcing: the websearch integration returned no results for every query attempted; sources below were gathered by direct fetch (listed at the end).

## Solution patterns from the five cases

1. **Shrink output to human scale.** Convert raw machine output into the form a human actually works with, so checking does not require holding the raw form in mind. Cases: Model Output Statistics translating gridpoint data into surface-weather elements (weather), computerized flight-data displays replacing hand-moved strips (ATC), LIME/SHAP explaining one prediction locally (deep learning).
2. **Move verification into automated, independent processes.** Replace manual conversion and identification steps with automatic ones that run continuously and independently of the producer. Cases: telegraph time signals replacing manual clock conversion (railway), transponders auto-reporting aircraft identity/altitude (ATC), SR 11-7's required independent model validation and "effective challenge" (finance).
3. **Institutional standards, fixed centrally and codified.** A central body fixes one standard across independent parties and writes it into rules or law so local deviation cannot erode it. Cases: Railway Clearing House decreeing GMT and the 1880 Statutes (Definition of Time) Act (railway), the Federal Aviation Act creating the FAA and unifying airspace control (ATC), SR 11-7 requiring a complete inventory of every model (finance), Model Cards as a documentation standard (deep learning).
4. **Continuous scoring against reality.** Score machine output continuously against observed outcomes or adverse scenarios, not once at adoption. Cases: objective verification scores such as the S1 index checked against observations (weather), the 2009 SCAP common adverse scenario and stressed VaR (finance).
5. **Behavioral testing instead of inspection.** When internal logic cannot be traced by humans, verify outputs by testing behavior across many cases. Case: deep learning — with no way to inspect why an output occurred, checking shifted to behavioral testing (adversarial examples, eval suites).
6. **Represent uncertainty instead of a single unverifiable number.** Give a measure of spread so output can be checked against a distribution of futures rather than one future. Case: probabilistic ensembles from perturbed initial states (Epstein 1969, Leith 1974) and probability-of-precipitation guidance (weather).
7. **Simple backstops independent of the model being checked.** A hard limit that does not rely on the model at all, protecting against model error and measurement error. Case: Basel III's non-risk-based leverage ratio (finance).
8. **Explicit mechanical rules replacing case-by-case judgment.** Encode constraints as rules a machine can enforce, so compliance does not depend on a human judging each instance. Cases: separation standards reduced to 3–5 miles enforced by automated displays (ATC), legal codification of a single time (railway).

## Candidate techniques

### 1. Executable specifications (BDD acceptance criteria with requirement traceability)
Behavior is written as GIVEN-WHEN-THEN scenarios that are both human-readable and executed as tests; each scenario cites a requirement ID, so requirements, specs, tests, and commits form a traceability matrix.
- **Pattern match:** P1 (humans review the scenario, not the code) + P2 (CI executes the spec automatically on every change) + P8 (the spec is a mechanical rule the change must satisfy).
- **Stub/extrapolation:** Require every AI-generated change to add or modify acceptance scenarios in the repo's spec directory before its code is merged, and run those scenarios in CI on every PR. Human review time goes to the scenario diff; the code diff is checked by conformance tooling instead of by reading. Number requirements (Kiro-style 1.1, 1.2) and require tasks, tests, and commits to cite them, so any change can be traced to the requirement it claims to satisfy.

### 2. Spec-driven development workflow (spec-kit, Kiro, Tessl)
A structured spec (requirements, design, tasks) is written before code and kept as the source of truth for evolution; tools provide scaffolding, per-phase checklists, and a "constitution" of principles that apply to every change.
- **Pattern match:** P3 (one standard, fixed in the repo and applied to every change) + P1 (specs are the human-scale artifact).
- **Stub/extrapolation:** Adopt the spec-anchored level, not just spec-first: keep specs in the repo after merge, edit the spec before code when behavior changes, and mark generated files so their provenance is visible. Keep specs small and scoped per change — Böckeler's evaluation documents that verbose multi-file specs cost more to review than the code they describe, which would worsen the bottleneck. Add a periodic check that code and spec still agree, and treat disagreement as a build failure.

### 3. Architecture decision records plus a repo-local knowledge base
ADRs capture why each architectural choice was made; the current harness pattern (OpenAI's agent-first repo) extends this to a docs/ directory treated as the system of record — architecture map, product specs, execution plans, tech-debt tracker, quality grades — with a short AGENTS.md serving as a table of contents rather than an encyclopedia.
- **Pattern match:** P3 (codified standards) + P9-adjacent inventory logic (know what decisions exist and why).
- **Stub/extrapolation:** Require every AI-generated PR that changes structure to append or update an ADR, and keep one index linking all decisions so agents and humans can find rationale without searching. Record execution plans and known tech debt as versioned artifacts, not chat history: knowledge outside the repo is invisible to both new hires and agents. Grade each domain's quality in a tracked document so decay is visible as a trend.

### 4. Architecture conformance tooling and static analysis
ArchUnit-style structural tests and custom linters mechanically enforce dependency directions, module boundaries, and naming/size limits; OpenAI's team encodes "golden principles" (e.g., parse data shapes at the boundary) as code, and their lint error messages carry remediation instructions.
- **Pattern match:** P8 (explicit mechanical rules) + P2 (verification runs automatically at commit time).
- **Stub/extrapolation:** Encode the top ten architectural rules as conformance tests and custom lints that run on every PR, and treat any violation as a build failure rather than a review comment, so drift is caught at commit time instead of months later. Write lint messages as instructions to the fixing agent, since the same message will be read by an agent as often as by a human. Extend this to existing static analysis/SAST so security and style rules are enforced the same way.

### 5. Mutation testing as an admission gate for AI-written tests
Mutation testing deliberately introduces faults into code and measures the share a test suite kills; the mutation score measures whether tests actually constrain behavior.
- **Pattern match:** P5 (behavioral testing) + P4 (scoring against a reality check — here, "would the test detect the fault").
- **Stub/extrapolation:** Run mutation testing (Pitest, Stryker, mutmut) on code an agent claims to have tested, and require the mutation score on new/changed code to meet a threshold before merge. Feed surviving mutants back as seeds the agent must kill with additional tests. This directly addresses the failure mode where an agent writes tests that pass but prove nothing.

### 6. Property-based testing at boundaries
Instead of example-by-example cases, state invariants and let a framework generate hundreds of random inputs (Hypothesis, QuickCheck, fast-check) to check them.
- **Pattern match:** P5 (behavioral testing) + P8 (the invariant is the mechanical rule).
- **Stub/extrapolation:** Require property tests stating the invariants (round-trip, idempotence, ordering, total-function) for every AI-written parser, serializer, state machine, or data-boundary function. Combine with "parse, don't validate" at module boundaries, so malformed data from an agent-generated caller fails loudly at the edge instead of propagating.

### 7. Consumer-driven contract testing
Each service consumer declares the interactions it expects from a provider; provider-side contract tests verify those interactions, so two independently modified sides cannot drift silently.
- **Pattern match:** P8 (mechanical rules between components) + P3 (a standard fixed across parties).
- **Stub/extrapolation:** Deploy Pact-style consumer-driven contracts on every service interface that agents edit, and run contract verification in the provider pipeline. An agent "improving" an API then fails the build if any consumer's contract breaks — the machine, not the reviewer, holds the interface steady while agents change both sides in separate PRs.

### 8. AI-assisted code review with agent-to-agent loops
An AI reviewer is the first pass on every PR (CodeRabbit, Greptile, GitHub Copilot code review, Graphite Diamond); the authoring agent responds to reviewer feedback in a loop until reviewers are satisfied, and humans review only what escalates. OpenAI's harness team pushes almost all review effort to agent-to-agent review.
- **Pattern match:** P2 (verification as an automated, continuous process) + P1 (semantic summaries and blast-radius views make thousand-line diffs human-scale).
- **Stub/extrapolation:** Make AI review mandatory on 100% of PRs and let the authoring agent iterate against it before any human sees the diff. Configure the reviewer to emit a semantic summary — what changed, what it affects, what the risk is — so a human can triage a large diff in minutes. Treat the reviewer itself as a model that needs validation: track its false-positive and false-negative rates and tune against them (SR 11-7 logic applied to the checker).

### 9. Risk-based PR triage and human-attention routing
Score each PR by risk (files touched, churn, coverage change, whether it is agent-authored) and business impact; fast-track low-risk PRs and route high-risk ones to the strongest reviewer. CodeRabbit Triage products do this commercially; the OpenAI harness team notes that with agent throughput far exceeding human attention, corrections are cheap and waiting is expensive, so blocking gates must be selective.
- **Pattern match:** P1 (shrink the queue to what humans can hold) + P7-style backstop logic (spend scarce human attention where the failure would be worst).
- **Stub/extrapolation:** Implement triage rules in CI: auto-merge PRs that touch only docs or tests in low-criticality modules after green checks; require two human approvals for changes to auth, payments, data migrations, and anything on a critical user journey. Publish a weekly view of the queue and where attention was spent, so the team can see whether human time tracks risk.

### 10. Provenance and lineage tracking of AI-generated changes
Mark which changes were AI-generated, by which tool and model, at the commit level (trailers such as "Co-authored-by: Claude" or "🤖 Generated with Claude Code"), extending to build attestations (SLSA/in-toto) and an AI bill of materials for dependencies and generated artifacts.
- **Pattern match:** P3 (a codified standard) + the Model-Card logic of structured, checkable claims + SR 11-7's inventory-before-validation.
- **Stub/extrapolation:** Require a machine-readable trailer on every commit stating author kind (human/agent), tool, and model version. Use it to enforce differentiated policy — e.g., no auto-merge for agent-only changes to critical paths, or a higher review tier for code from less-validated models. Query history to find which tool/model produced code that later caused incidents; you cannot validate models you cannot inventory.

### 11. Golden/representative test suites and agentic regression journeys
A curated suite of representative user journeys and golden scenarios every change must pass; current tools (CodeRabbit Verify) generate journeys from the codebase and PR diff, run them against the real application, and capture recordings, screenshots, and logs as evidence.
- **Pattern match:** P5 (behavioral testing instead of inspection) + P4 (scoring against actual runtime behavior).
- **Stub/extrapolation:** Build a golden journey suite covering the top user paths and run it on every PR that touches those paths. When a journey fails, hand the evidence bundle (recording, logs, relevant diff) to the authoring agent for a fix loop. Review the suite's representativeness periodically, because agents will otherwise optimize for exactly what is tested and nothing more.

### 12. Per-change ephemeral runtime with agent-queryable observability
Give each change its own bootable instance of the application with its own logs, metrics, and traces, exposed via query APIs (LogQL, PromQL, TraceQL), so the change's behavior is observed directly instead of inferred from code. OpenAI's team boots the app per git worktree and wires Chrome DevTools Protocol into the agent runtime.
- **Pattern match:** P4 (continuous scoring against reality) + the transponder pattern (the system reports its own state on a standard channel).
- **Stub/extrapolation:** Stand up a per-change ephemeral observability stack (OpenAI used Vector fanning out to Victoria logs/metrics/traces) and give the verifying agent query access plus UI-driving tools. Prompts like "no span in these four critical journeys exceeds two seconds" become checkable by the agent itself, so verification happens against runtime behavior rather than code inspection.

### 13. Progressive delivery: feature flags, canary and shadow deployment, targeted chaos probes
Release a change to a small fraction of traffic or to shadow traffic first, behind a flag that allows instant rollback; inject faults in the canary environment to test behavior assumptions that no review could have caught.
- **Pattern match:** P4 (continuous scoring against reality in production) + P7 (a backstop that limits damage when the model of correctness is wrong).
- **Stub/extrapolation:** Require AI-authored changes to critical paths to ship behind a flag with a canary stage and automated rollback on error-rate or latency regression; run against shadow traffic before enabling. Schedule periodic fault injection (dependency timeouts, partial outages) on the modules with the highest recent agent churn, so assumptions about their behavior are tested continuously rather than during incidents.

### 14. Continuous autonomous audit agents
An agent that continuously monitors commits against a threat model, finds vulnerabilities and logic bugs, validates exploitability in a sandbox, and proposes patches for human review. OpenAI's Aardvark (now Codex Security) and CodeRabbit Security are products in this category; Aardvark reported 92% recall on golden repositories and notes that around 1.2% of commits introduce bugs.
- **Pattern match:** P2 (verification as an independent automated process) + P5 (behavioral probing — it runs code to confirm a bug rather than only reading it).
- **Stub/extrapolation:** Connect an audit agent to every repository and scan every merge against the repo's threat model. Require findings to be sandbox-validated before reaching a human, to keep false positives low. Benchmark the auditor on golden repositories with known injected faults, the way Aardvark is benchmarked, so the checker is itself checked.

### 15. Garbage-collection agents and golden-principle enforcement
Periodic background agents scan the codebase for drift — stale documentation, duplicated helpers, violations of codified principles — and open small targeted fix-up pull requests that can be reviewed in under a minute and auto-merged. OpenAI replaced a weekly manual "AI slop" cleanup ritual (20% of the week) with this, and runs doc-gardening agents against the knowledge base.
- **Pattern match:** P4 (continuous scoring, run as a standing process) + P2 (automated verification).
- **Stub/extrapolation:** Schedule weekly agent runs that check the codebase against the quality-grade document and tech-debt tracker, and let them open refactor-only PRs with a strict diff-size cap and auto-merge on green checks. Catch bad patterns daily rather than letting them spread for weeks; agents replicate existing patterns, including bad ones, so entropy control must be continuous, not periodic.

### 16. Formal methods for critical invariants (TLA+, Alloy)
State critical properties as mathematical models and model-check them exhaustively; current practice uses LLMs to translate natural-language requirements into formal specs and to search for counterexamples.
- **Pattern match:** P5 (behavioral testing taken to its limit — exhaustive checking of the state space instead of sampling) + P8 (mechanical rules).
- **Stub/extrapolation:** Identify the few subsystems where a bug is catastrophic (concurrency protocols, money movement, access control) and require a TLA+ or Alloy model for any change to them. Use an LLM to draft the formal spec from the ADR and acceptance criteria; have humans review the model, which is small enough to hold, instead of the code. This is the highest-effort candidate and should be scoped to the smallest number of subsystems that pay for it.

## Sources fetched
- cognitive-bottlenecks.md (input document, same directory)
- Birgitta Böckeler, "Harness Engineering — first thoughts," martinfowler.com, 17 Feb 2026
- Birgitta Böckeler, "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl," martinfowler.com, 15 Oct 2025
- Ryan Lopopolo (OpenAI), "Harness engineering: leveraging Codex in an agent-first world," openai.com, 11 Feb 2026
- OpenAI, "Introducing Aardvark: OpenAI's agentic security researcher," openai.com, 30 Oct 2025
- CodeRabbit product pages (Review, Triage, Explain, Security, Verify), coderabbit.ai, accessed 7 Dec 2026
- DORA research program page, dora.dev/research (2025 report summary: "AI acts as an amplifier, but the greatest returns come from focusing on the underlying sociotechnical systems")