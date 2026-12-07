# Framework research for the 16 techniques in se-deliverable-enriched.md

Research file supporting the table rows and per-section tool lists. Companion document: `se-deliverable-enriched.md` (not modified).

**Method and conventions.** All figures collected 2026-12-07. GitHub stars and last-push dates come from `gh api repos/OWNER/REPO` (authenticated) and refer to the linked GitHub repo as of 2026-12-07. npm figures are monthly downloads for the window 2026-11-07 → 2026-12-06 from `https://api.npmjs.org/downloads/point/last-month/PACKAGE`. PyPI figures are the `last_month` value from `https://pypistats.org/api/packages/PKG/recent` (accessed 2026-12-07). crates.io figures come from `https://crates.io/api/v1/crates/cargo-mutants` (accessed 2026-12-07). Closed-source products get qualitative evidence and an "(unverified)" marker instead of a number. No figure in this file is invented.

**Ease scale.** "Ease" rates how easy the technique is to implement for a typical team already using AI coding agents: **high** = easiest (small setup, small process change), **low** = hardest (heavy setup plus real process or skill change). The rationale after each rating names the setup effort and the process change.

---

## 1. Executable specifications (BDD acceptance criteria with requirement traceability)

**What it is:** Acceptance criteria written as GIVEN-WHEN-THEN scenarios that run as tests, with requirement IDs tying scenarios, tests, and commits together.

**Ease:** medium — the BDD runners install in minutes, but the traceability discipline (scenario before merge, requirement IDs cited in tasks/tests/commits, a gate that rejects untracked behavior changes) is a lasting process change.

**Effect:** Blocks behavior changes that no human reviewed as scenarios; catches untraced requirements and spec-vs-code drift at merge time instead of in production.

**Named frameworks/tools:**
- **Cucumber JS** — JS/TS, the reference Gherkin runner family. GitHub stars 5,410, last push 2026-12-06 (https://github.com/cucumber/cucumber-js, gh api, 2026-12-07); npm `@cucumber/cucumber` 10,915,807 downloads in the month to 2026-12-06 (https://api.npmjs.org/downloads/point/last-month/@cucumber/cucumber).
- **Cucumber JVM (cucumber-jvm)** — Java/JVM. GitHub stars 2,844, last push 2026-12-03 (https://github.com/cucumber/cucumber-jvm, gh api, 2026-12-07).
- **Reqnroll** — .NET; the community fork that continues SpecFlow after Tricentis declared SpecFlow end-of-life on 2024-12-31 and deleted its repos. GitHub stars 802, last push 2026-11-05 (https://github.com/reqnroll/Reqnroll, gh api, 2026-12-07); adoption evidence: "more than 5000 projects" using Reqnroll by early 2025 (https://reqnroll.net/news/2025/01/specflow-end-of-life-has-been-announced/, Jan 2025).
- **pytest-bdd** — Python; Gherkin-style scenarios inside pytest. PyPI 4,192,569 downloads in the month to 2026-12-07 (https://pypistats.org/api/packages/pytest-bdd/recent).

## 2. Spec-driven development workflow (spec-kit, Kiro, Tessl)

**What it is:** A workflow where a structured spec (requirements, design, tasks) is written before code and kept in the repo as the source of truth, with tooling scaffolding the phases and a constitution of principles applied to every change.

**Ease:** medium — scaffolding is one command (spec-kit's `specify init`, OpenSpec, BMAD installers), but keeping specs current and enforcing "spec edited before code" is a continuous habit change, and Böckeler's evaluation shows verbose specs can cost more to review than the code they describe.

**Effect:** Catches agents building the wrong thing or drifting from agreed intent; keeps intent reviewable at human scale (a 40-line spec diff instead of a 600-line code diff).

**Named frameworks/tools:**
- **spec-kit (github/spec-kit)** — agent-agnostic CLI + slash-command workflow (constitution, specify, plan, tasks, implement). GitHub stars 154,226, last push 2026-12-04, release v1.4.8 published 2026-12-04 (https://github.com/github/spec-kit, gh api, 2026-12-07).
- **OpenSpec (Fission-AI/OpenSpec)** — spec-driven change proposals for coding agents. GitHub stars 76,574, last push 2026-12-07 (https://github.com/Fission-AI/OpenSpec, gh api, 2026-12-07).
- **BMAD-METHOD (bmad-code-org/BMAD-METHOD)** — "Breakthrough Method for Agile Ai Driven Development"; agent-planning framework. GitHub stars 56,294, last push 2026-12-07 (https://github.com/bmad-code-org/BMAD-METHOD, gh api, 2026-12-07).
- **Kiro** — AWS agentic IDE generating `requirements.md` / `design.md` / `tasks.md` per feature plus steering files. Closed product: usage statistics (unverified); recency/adoption evidence: general availability 2025-11-17 with CLI, and "more than 250,000 developers used Kiro in the first three months" (vendor figure via GeekWire, https://www.geekwire.com/2025/amazons-surprise-indie-hit-kiro-launches-broadly-in-bid-to-reshape-ai-powered-software-development/, 2025-11-17; https://kiro.dev/blog/general-availability/).
- **Tessl** — spec-as-source platform (Framework + Spec Registry). Closed product: usage statistics (unverified); recency evidence: Framework and Spec Registry launched 2025-09-23, registry in open beta with "more than 10,000" library specs (vendor figure, https://tessl.io/blog/tessl-launches-spec-driven-framework-and-registry).

## 3. Architecture decision records plus a repo-local knowledge base

**What it is:** A short record of every architecturally significant decision (ADR) plus a repo-local docs/ knowledge base — architecture map, plans, tech-debt tracker, quality grades — with AGENTS.md as a table of contents.

**Ease:** high — it is markdown files plus an index; adr-tools, MkDocs, and Backstage TechDocs are cheap to stand up, and the process change (an ADR gate on structural PRs) is small.

**Effect:** Prevents decisions being silently re-litigated, forgotten, or overridden by agents that never see the rationale; keeps knowledge inside the repo where agents and new hires can read it.

**Named frameworks/tools:**
- **adr-tools (npryce/adr-tools)** — shell CLI for creating and linking ADRs. GitHub stars 5,800, last push 2024-04-25 (https://github.com/npryce/adr-tools, gh api, 2026-12-07) — note: mature and stable but low recent activity; the ADR format itself needs no active tooling.
- **Backstage (backstage/backstage)** — CNCF developer portal whose TechDocs publishes repo-local docs. GitHub stars 34,996, last push 2026-12-07 (https://github.com/backstage/backstage, gh api, 2026-12-07).
- **MkDocs + MkDocs Material** — Python static docs sites. mkdocs/mkdocs: stars 22,595, last push 2025-10-20, PyPI 17,209,146 downloads/month to 2026-12-07 (https://pypistats.org/api/packages/mkdocs/recent). squidfunk/mkdocs-material: stars 27,658, last push 2026-12-06, PyPI 15,621,108 downloads/month (https://pypistats.org/api/packages/mkdocs-material/recent); all via gh api and pypistats, 2026-12-07.

## 4. Architecture conformance tooling and static analysis

**What it is:** Mechanical checks — architecture tests encoding dependency directions and boundaries, plus linters and SAST — that run on every PR and turn violations into build failures.

**Ease:** medium — adding ArchUnit-style tests or a linter is quick, but encoding the top rules, writing remediation-style error messages, and making violations block merges (rather than becoming review comments) is real process work; Sonar/Semgrep integrations are off-the-shelf.

**Effect:** Catches layering/boundary violations and security/style defects at commit time instead of months later, so drift never accumulates silently.

**Named frameworks/tools:**
- **ArchUnit (TNG/ArchUnit)** — Java library; architecture rules as unit tests against bytecode. GitHub stars 3,920, last push 2026-12-02 (https://github.com/TNG/ArchUnit, gh api, 2026-12-07). The .NET port **NetArchTest** (BenMorris/NetArchTest) has stars 1,804 but last push 2024-07-29 — low recent activity; a community enhanced edition exists (NeVeSpl/NetArchTest.eNhancedEdition, last push 2025-06-04).
- **Semgrep** — multi-language static analysis with custom rules. GitHub stars 18,229, last push 2026-12-07 (https://github.com/semgrep/semgrep, gh api, 2026-12-07); PyPI 23,544,128 downloads/month to 2026-12-07 (https://pypistats.org/api/packages/semgrep/recent).
- **SonarQube (SonarSource/sonarqube)** — continuous code analysis platform. GitHub stars 11,243, last push 2026-12-06 (https://github.com/SonarSource/sonarqube, gh api, 2026-12-07).
- **Ruff** — Python linter/formatter. GitHub stars 51,938, last push 2026-12-07 (https://github.com/astral-sh/ruff, gh api, 2026-12-07); PyPI 442,421,554 downloads/month to 2026-12-07 (https://pypistats.org/api/packages/ruff/recent). For JS/TS the equivalent default is **ESLint** (eslint/eslint): stars 27,700, last push 2026-12-07; npm 876,603,530 downloads/month to 2026-12-06 (https://api.npmjs.org/downloads/point/last-month/eslint).

## 5. Mutation testing as an admission gate for AI-written tests

**What it is:** Injecting small faults into code and measuring the share of mutants the test suite kills, then requiring a mutation-score threshold on changed code before merge.

**Ease:** medium — the tools install per language without trouble, but runs are slow (scope them to changed code), the threshold is a policy decision, and feeding surviving mutants back to the authoring agent as seeds is new process.

**Effect:** Blocks tests that pass but prove nothing; converts "the tests pass" into a checkable number plus a list of concrete behaviors the suite fails to constrain.

**Named frameworks/tools:**
- **Pitest** — JVM mutation testing (PIT). GitHub stars 1,902, last push 2026-11-16 (https://github.com/hcoles/pitest, gh api, 2026-12-07); active Gradle plugin szpak/gradle-pitest-plugin, last push 2026-10-27.
- **Stryker** — JS/TS (also .NET and Scala) mutation testing. stryker-mutator/stryker-js: stars 3,476, last push 2026-12-04 (gh api, 2026-12-07); npm `@stryker-mutator/core` 32,089,504 downloads/month to 2026-12-06 (https://api.npmjs.org/downloads/point/last-month/@stryker-mutator/core).
- **mutmut (boxed/mutmut)** — Python. GitHub stars 1,632, last push 2026-12-06 (https://github.com/boxed/mutmut, gh api, 2026-12-07); PyPI 9,576,220 downloads/month to 2026-12-07 (https://pypistats.org/api/packages/mutmut/recent).
- **cargo-mutants (sourcefrog/cargo-mutants)** — Rust. GitHub stars 1,432, last push 2026-10-19 (https://github.com/sourcefrog/cargo-mutants, gh api, 2026-12-07); crates.io recent-downloads figure 605,972, latest version 27.1.0 updated 2026-06-02 (https://crates.io/api/v1/crates/cargo-mutants, accessed 2026-12-07).

## 6. Property-based testing at boundaries

**What it is:** Stating invariants (round-trip, idempotence, ordering, totality) once and letting a framework generate hundreds of random inputs to check them, shrinking any counterexample.

**Ease:** medium — the libraries are a simple dependency, but requiring an invariant for every AI-written boundary function and routing shrunk counterexamples back to the authoring agent changes how tests are written and reviewed.

**Effect:** Catches edge-case defects in parsers, serializers, and state machines that example-by-example tests miss; malformed data fails loudly at the boundary instead of propagating.

**Named frameworks/tools:**
- **Hypothesis** — Python. GitHub stars 9,405, last push 2026-12-06 (https://github.com/HypothesisWorks/hypothesis, gh api, 2026-12-07); PyPI 76,554,112 downloads/month to 2026-12-07 (https://pypistats.org/api/packages/hypothesis/recent).
- **fast-check** — TypeScript/JavaScript. GitHub stars 5,390, last push 2026-12-06 (https://github.com/dubzzz/fast-check, gh api, 2026-12-07); npm 312,131,038 downloads/month to 2026-12-06 (https://api.npmjs.org/downloads/point/last-month/fast-check).
- **jqwik** — Java, property-based testing on the JUnit platform. GitHub stars 860, last push 2026-11-23 (https://github.com/jqwik-team/jqwik, gh api, 2026-12-07).

## 7. Consumer-driven contract testing

**What it is:** Each service consumer declares the interactions it expects from a provider; the provider pipeline replays those contracts so two independently modified sides cannot drift silently.

**Ease:** medium — Pact libraries are per-language and well documented, but wiring consumer tests, pact files, and provider verification into every agent-edited interface is cross-team process work; hosted preview analogues (Vercel/Netlify per-PR environments) are qualitative here.

**Effect:** Blocks an agent "improving" an API from breaking a consumer in a separate PR; the failure names the consumer and the interaction instead of surfacing in production.

**Named frameworks/tools:**
- **Pact JS (pact-foundation/pact-js)** — JS/TS implementation of consumer-driven contracts. GitHub stars 1,830, last push 2026-12-07 (https://github.com/pact-foundation/pact-js, gh api, 2026-12-07); npm `@pact-foundation/pact` 4,070,423 downloads/month to 2026-12-06 (https://api.npmjs.org/downloads/point/last-month/@pact-foundation/pact).
- **Pact Python (pact-foundation/pact-python)** — Python implementation. GitHub stars 688, last push 2026-12-07 (https://github.com/pact-foundation/pact-python, gh api, 2026-12-07); PyPI `pact-python` 1,274,151 downloads/month to 2026-12-07 (https://pypistats.org/api/packages/pact-python/recent).
- **Schemathesis** — property-based, OpenAPI-driven API testing/verification. GitHub stars 3,863, last push 2026-12-07 (https://github.com/schemathesis/schemathesis, gh api, 2026-12-07); PyPI 6,093,897 downloads/month to 2026-12-07 (https://pypistats.org/api/packages/schemathesis/recent).
- **Spring Cloud Contract** — JVM contract testing from consumer-defined expectations. Caution: the repo moved to spring-attic/spring-cloud-contract and is marked archived (stars 726, last push 2026-07-06, `archived=true` as of 2026-12-07 via gh api) — no longer actively maintained; listed only because the task names it.

## 8. AI-assisted code review with agent-to-agent loops

**What it is:** An AI reviewer takes the first pass on every PR and posts line-level findings plus a semantic summary; the authoring agent iterates against that feedback until reviewers are satisfied, and humans review only escalations.

**Ease:** high — the main products are GitHub App installs configured in minutes; the deeper work (agent-to-agent loop wiring, tracking the reviewer's false-positive/false-negative rates) is incremental rather than a prerequisite.

**Effect:** Catches bugs, style issues, and security problems before human review and shrinks thousand-line diffs to what human attention can hold; the residual risk is the reviewer's own error rate, which must be tracked.

**Named frameworks/tools:**
- **Qodo PR-Agent (The-PR-Agent/pr-agent, formerly qodo-ai/pr-agent)** — open-source PR analysis/review/automation. GitHub stars 16,922, last push 2026-12-05 (https://github.com/The-PR-Agent/pr-agent, gh api, 2026-12-07); PyPI `pr-agent` 75,460 downloads/month to 2026-12-07 (https://pypistats.org/api/packages/pr-agent/recent).
- **CodeRabbit** — commercial AI review (multi-model, sandbox evidence, Learnings). Closed core: usage statistics (unverified); recency evidence: the coderabbitai GitHub org shows multiple repos pushed 2026-11/2026-12 (org scan via gh api, 2026-12-07); product docs at coderabbit.ai/review. The npm package `coderabbit` (6,093 downloads/month) is not the distribution channel.
- **Greptile** — commercial codebase-graph code review with a swarm of agents. Closed core: usage statistics (unverified); recency evidence: greptileai/greptile-vscode, stars 105, last push 2026-08-27 (gh api, 2026-12-07); product at greptile.com.
- **Graphite Diamond → Graphite Agent** — commercial, codebase-aware review inside Graphite's stacked-PR platform. Closed core: usage statistics (unverified); qualitative evidence: Diamond launched 2025-03-18 alongside a $52M Series B led by Accel; the Diamond name was deprecated 2025-10-08 and AI review folded into "Graphite Agent"; Graphite's own blog lists Shopify, Snowflake, Figma, and Perplexity as users (vendor claim) (https://graphite.dev/blog/series-b-diamond-launch via readpipe.org).
- Also in the category but closed/native: **GitHub Copilot code review** (GitHub's own reviewer; docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) — usage statistics (unverified), qualitative only.

## 9. Risk-based PR triage and human-attention routing

**What it is:** Scoring each PR by risk (files touched, churn, coverage change, agent authorship) and business impact, fast-tracking low-risk PRs and routing high-risk ones to the strongest reviewer.

**Ease:** medium — the SaaS and bot options install easily, but the scoring inputs, routing rules, and the weekly attention-versus-risk view are team-specific policy work.

**Effect:** Prevents human attention being spread evenly across the queue; low-risk docs/tests PRs auto-merge while auth/payments/migrations get two human approvals, so misroutes become visible as a rate instead of invisible as habit.

**Named frameworks/tools:**
- **Kodiak (chdsbd/kodiak)** — open-source GitHub merge-automation bot (approval requirements, merge-on-green). GitHub stars 1,123, last push 2026-11-21 (https://github.com/chdsbd/kodiak, gh api, 2026-12-07).
- **Mergify** — commercial merge queue and PR rules engine. Closed engine: usage statistics (unverified); recency evidence: the Mergifyio GitHub org shows active repos pushed through 2026-12-07 (org scan via gh api, 2026-12-07); product at mergify.io.
- **Graphite** — commercial stacked-PR platform with reviewer assignment, stack-aware merge queue, and productivity analytics. Closed core: usage statistics (unverified); vendor-claimed users Shopify, Snowflake, Figma, Perplexity (Graphite blog, see technique 8); product at graphite.dev.
- **GitHub rulesets / branch protection** — native GitHub mechanism for required reviews, path-based approval rules, and merge constraints (docs.github.com) — no usage statistic exists; qualitative.

## 10. Provenance and lineage tracking of AI-generated changes

**What it is:** Machine-readable marking of AI-generated changes (commit trailers stating author kind, tool, model version) extended to signed build attestations (SLSA/in-toto) and an AI bill of materials.

**Ease:** medium — a commit-hook trailer policy is trivial; SLSA/in-toto attestations in CI are real pipeline work, though hosted generators and Sigstore tooling reduce it.

**Effect:** Makes AI authorship auditable: blocks auto-merge of unattributed agent changes to critical paths, and lets an incident query find which tool/model produced the faulty code.

**Named frameworks/tools:**
- **cosign (sigstore/cosign)** — container/artifact signing and verification. GitHub stars 6,508, last push 2026-12-06 (https://github.com/sigstore/cosign, gh api, 2026-12-07); PyPI `sigstore` (Python client) 3,330,459 downloads/month to 2026-12-07 (https://pypistats.org/api/packages/sigstore/recent).
- **in-toto (in-toto/in-toto)** — supply-chain attestation framework. GitHub stars 1,064, last push 2026-08-27 (https://github.com/in-toto/in-toto, gh api, 2026-12-07); PyPI `in-toto` 101,797 downloads/month (https://pypistats.org/api/packages/in-toto/recent). The **in-toto Attestation Framework** (in-toto/attestation) has stars 406, last push 2026-12-07 (gh api, 2026-12-07).
- **slsa-github-generator (slsa-framework/slsa-github-generator)** — language-agnostic SLSA Build L1–L3 provenance generation for GitHub Actions. GitHub stars 608, last push 2026-12-02, but the repo is marked `archived=true` as of 2026-12-07 (gh api) — flag before adopting; the SLSA specification itself (slsa.dev/spec/v1.0/) remains the standard.

## 11. Golden/representative test suites and agentic regression journeys

**What it is:** A curated suite of representative user journeys every change must pass, with agentic tooling generating journeys from the codebase and PR diff and capturing recordings/screenshots/logs as evidence.

**Ease:** medium — Playwright/Cypress are already familiar to teams with E2E tests; curating representativeness and wiring evidence bundles into the agent fix-loop is the ongoing cost.

**Effect:** Catches user-visible regressions on the journeys that matter, with an evidence bundle (recording, logs, diff) attached, instead of relying on unit-level green checks.

**Named frameworks/tools:**
- **Playwright (microsoft/playwright)** — browser automation/E2E testing. GitHub stars 101,980, last push 2026-12-06 (https://github.com/microsoft/playwright, gh api, 2026-12-07); npm `playwright` 747,088,305 downloads/month to 2026-12-06 (https://api.npmjs.org/downloads/point/last-month/playwright).
- **Cypress (cypress-io/cypress)** — developer-first E2E testing. GitHub stars 51,085, last push 2026-12-07 (https://github.com/cypress-io/cypress, gh api, 2026-12-07); npm `cypress` 30,440,877 downloads/month to 2026-12-06 (https://api.npmjs.org/downloads/point/last-month/cypress).
- **CodeRabbit Verify** — commercial agentic application testing: journey generation from codebase + PR diff, sandboxed runs, recordings/screenshots/logs. Closed product: usage statistics (unverified); qualitative evidence: product page coderabbit.ai/verify and docs.coderabbit.ai (accessed via the source document, 2026).

## 12. Per-change ephemeral runtime with agent-queryable observability

**What it is:** A bootable instance of the application per change (e.g. per git worktree) with its own logs, metrics, and traces, exposed via query APIs (LogQL/PromQL/TraceQL) and UI-driving tools so verification agents check runtime behavior directly.

**Ease:** low — the hardest infrastructure item on the list: per-change stacks, fan-out wiring, query access for agents, and browser automation integration are significant platform engineering; hosted per-PR preview environments (Vercel, Netlify) reduce but do not remove the work.

**Effect:** Lets agents verify their own work against observed runtime behavior ("no span in these four journeys exceeds two seconds") instead of inferring behavior from code; boot failure itself becomes a monitored signal.

**Named frameworks/tools:**
- **Vector (vectordotdev/vector)** — Rust observability pipeline collecting/routing logs, metrics, traces (maintained by Datadog's open-source team). GitHub stars 23,111, last push 2026-12-04 (https://github.com/vectordotdev/vector, gh api, 2026-12-07).
- **VictoriaMetrics / VictoriaLogs** — open-source metrics and log storage (VictoriaStack). VictoriaMetrics/VictoriaMetrics: stars 18,357, last push 2026-12-05; VictoriaMetrics/VictoriaLogs: stars 2,585, last push 2026-12-06 (both gh api, 2026-12-07).
- **mcp-grafana (grafana/mcp-grafana)** — MCP server exposing Grafana (datasource queries, incidents) to agents — the "agent-queryable observability" pattern as a product. GitHub stars 3,738, last push 2026-12-07 (https://github.com/grafana/mcp-grafana, gh api, 2026-12-07).
- **Chrome DevTools Protocol** — JSON remote-debugging protocol for driving Chromium-based browsers (DOM snapshots, screenshots, navigation); part of Chromium, no standalone package statistics — qualitative (chromedevtools.github.io/devtools-protocol/). Hosted analogue: per-PR preview deployments (Vercel/Netlify) — SaaS, qualitative.

## 13. Progressive delivery: feature flags, canary and shadow deployment, targeted chaos probes

**What it is:** Releasing changes behind runtime flags to shadow or canary traffic first with automated rollback on regression, plus deliberate fault injection against high-churn modules.

**Ease:** medium — flag platforms are easy to adopt (SaaS or self-hosted); canary/shadow stages with automated rollback and scheduled chaos probes are Kubernetes/platform work, and tying probes to agent-churn data is new process.

**Effect:** Bounds the damage when the model of correctness is wrong: shadow/canary plus instant rollback catch production-only faults at small exposure, and chaos probes test behavior assumptions no review could catch.

**Named frameworks/tools:**
- **Unleash (Unleash/unleash)** — open-source feature toggles. GitHub stars 14,368, last push 2026-12-07 (https://github.com/Unleash/unleash, gh api, 2026-12-07).
- **Flagsmith (Flagsmith/flagsmith)** — open-source feature flag and remote-config platform. GitHub stars 10,630, last push 2026-12-07 (https://github.com/Flagsmith/flagsmith, gh api, 2026-12-07); npm `@flagsmith/flagsmith` 456,433 downloads/month to 2026-12-06 (https://api.npmjs.org/downloads/point/last-month/@flagsmith/flagsmith).
- **Argo Rollouts (argoproj/argo-rollouts)** — Kubernetes progressive-delivery controller (canary, blue/green, automated analysis). GitHub stars 3,639, last push 2026-12-07 (https://github.com/argoproj/argo-rollouts, gh api, 2026-12-07). Related: **Flagger** (fluxcd/flagger), stars 5,441, last push 2026-11-16 — canary/A-B automation for Istio/Linkerd/nginx/Argo.
- **Chaos Mesh (chaos-mesh/chaos-mesh)** — Kubernetes chaos-engineering platform (fault injection). GitHub stars 8,011, last push 2026-12-07 (https://github.com/chaos-mesh/chaos-mesh, gh api, 2026-12-07). Related: **Chaos Toolkit** (chaostoolkit/chaostoolkit), stars 2,036, last push 2026-10-05, PyPI 33,004 downloads/month (https://pypistats.org/api/packages/chaostoolkit/recent); vendor-neutral flag API: **OpenFeature** (open-feature/spec), stars 1,308, last push 2026-12-06, npm `@openfeature/web-sdk` 6,706,988 downloads/month (https://api.npmjs.org/downloads/point/last-month/@openfeature/web-sdk); **LaunchDarkly** is the leading closed SaaS alternative — usage statistics (unverified).

## 14. Continuous autonomous audit agents

**What it is:** An always-on agent that monitors commits against a threat model, finds vulnerabilities and logic bugs, validates exploitability in a sandbox, and proposes patches for human review.

**Ease:** medium — CodeQL/Semgrep integrations and the codex-security CLI are quick to add; the real work is keeping the threat model current and benchmarking the auditor on golden repositories so the checker is itself checked.

**Effect:** Finds vulnerabilities and logic bugs continuously with sandbox-validated evidence (low false positives), instead of pattern-matching SAST or periodic manual security review.

**Named frameworks/tools:**
- **OpenAI Codex Security (formerly Aardvark)** — agentic security researcher; announced as Aardvark 2025-10-30 (GPT-5-powered; 92% recall on golden repositories per OpenAI), renamed Codex Security 2026-03-06, harness open-sourced 2026-07-28 (Apache-2.0; hosted models do the reasoning). GitHub stars 14,597, last push 2026-12-07 (https://github.com/openai/codex-security, gh api, 2026-12-07); npm `@openai/codex-security` 753,455 downloads/month to 2026-12-06 (https://api.npmjs.org/downloads/point/last-month/@openai/codex-security); announcement https://openai.com/index/introducing-aardvark/.
- **CodeQL (github/codeql)** — semantic code-analysis engine and query libraries. GitHub stars 10,456, last push 2026-12-07 (https://github.com/github/codeql, gh api, 2026-12-07).
- **Semgrep** — see technique 4: stars 18,229, last push 2026-12-07; PyPI 23,544,128 downloads/month (gh api / pypistats, 2026-12-07).
- **CodeRabbit Security/Secure** — commercial PR/repo security scans with reachability, exploitability, and blast-radius checks. Closed product: usage statistics (unverified); qualitative evidence: coderabbit.ai/secure (accessed via the source document, 2026).

## 15. Garbage-collection agents and golden-principle enforcement

**What it is:** Periodic background agents that scan the codebase for drift — stale docs, duplicated helpers, violations of codified principles — and open small, diff-capped fix-up PRs that auto-merge on green checks.

**Ease:** medium — dependency hygiene (Renovate) is a config file; building the scan-and-fix agents themselves is harness work, and the diff caps, auto-merge policy, and quality-grade updates are process design.

**Effect:** Catches entropy daily instead of in a weekly manual cleanup ritual — agents replicate existing patterns including bad ones, so cleanup must be a standing process; violations found in review become new scan rules.

**Named frameworks/tools:**
- **Renovate (renovatebot/renovate)** — automated dependency-update bot; the established open-source tool for continuous repo hygiene. GitHub stars 23,406, last push 2026-12-07 (https://github.com/renovatebot/renovate, gh api, 2026-12-07); npm `renovate` 2,670,477 downloads/month to 2026-12-06 (https://api.npmjs.org/downloads/point/last-month/renovate).
- **ossf/allstar** — OpenSSF GitHub App that sets and enforces repository policy org-wide (the closest open-source analogue to "golden-principle enforcement" as a standing check). GitHub stars 1,465, last push 2026-12-01 (https://github.com/ossf/allstar, gh api, 2026-12-07).
- **OpenAI harness garbage-collection / doc-gardening agents** — internal practice, not a public product: described in Ryan Lopopolo, "Harness engineering: leveraging Codex in an agent-first world" (https://openai.com/index/harness-engineering/, 2026-02-11), which documents replacing the weekly manual "AI slop" cleanup (20% of the week) with recurring background Codex tasks and a doc-gardening agent. Usage statistics (unverified); qualitative source only.

## 16. Formal methods for critical invariants (TLA+, Alloy)

**What it is:** Specifying the few catastrophic-failure subsystems (concurrency, money movement, access control) as mathematical models and model-checking them exhaustively, with LLMs drafting specs from ADRs and acceptance criteria.

**Ease:** low — the highest-effort candidate: formal modeling skill is scarce, checker runtime grows with the state space, and the translated model inherits the producer's errors unless checked independently; scope it to the smallest number of subsystems that pay for it.

**Effect:** Finds design-level counterexamples (e.g. two nodes both believing they hold a lock after a partition) that testing cannot reach, before implementation; humans review a 60-line model instead of an 800-line diff.

**Named frameworks/tools:**
- **TLA+ toolset (tlaplus/tlaplus)** — Lamport's specification language with the TLC model checker and PlusCal translator. GitHub stars 3,374, last push 2026-12-06, release v1.8.0 published 2026-12-06 (https://github.com/tlaplus/tlaplus, gh api, 2026-12-07).
- **Apalache (apalache-mc/apalache)** — symbolic model checker for TLA+ and Quint. GitHub stars 648, last push 2026-12-06 (https://github.com/apalache-mc/apalache, gh api, 2026-12-07).
- **Alloy Analyzer (AlloyTools/org.alloytools.alloy)** — Jackson's lightweight formal methods tool; Alloy 6 (release v6.2.0, 2025-01-09) added temporal model checking. GitHub stars 898, last push 2026-06-11 (https://github.com/AlloyTools/org.alloytools.alloy, gh api, 2026-12-07); site alloytools.org.
- **Quint (quint-co/quint)** — executable specification language in the TLA+ lineage with modern tooling (Informalsystems). GitHub stars 2,311, last push 2026-12-05 (https://github.com/quint-co/quint, gh api, 2026-12-07).

---

## Summary of verified vs unverified claims

**Techniques with at least two verified usage statistics (stars/downloads/adoption evidence with sources): 15 of 16** — techniques 1–8 and 10–16.

**Technique 9 (risk-based PR triage) falls short with one verified usage statistic** (Kodiak, 1,123 stars): Mergify, Graphite, and GitHub rulesets are closed SaaS or native platform features with no public usage numbers; their entries carry qualitative evidence instead.

**Claims marked (unverified) in this file:**
- Kiro developer count (250,000 in first three months) — vendor/press figure, no public telemetry.
- Tessl registry size ("more than 10,000" specs) — vendor figure.
- CodeRabbit usage statistics (closed core; org activity used as recency evidence only).
- Greptile usage statistics (closed core; VS Code extension stars used as recency evidence only).
- Graphite Diamond/Agent usage statistics (customer names Shopify/Snowflake/Figma/Perplexity are vendor claims).
- GitHub Copilot code review usage statistics (closed, GitHub-native).
- Mergify engine usage statistics (closed engine; org activity used as recency evidence only).
- CodeRabbit Verify usage statistics (closed SaaS feature).
- CodeRabbit Security/Secure usage statistics (closed SaaS feature).
- OpenAI harness garbage-collection/doc-gardening agents (internal practice documented in a blog post, not a public product).
- LaunchDarkly usage statistics (closed SaaS).
- Chrome DevTools Protocol and Vercel/Netlify preview deployments (platform/protocol features with no package-manager usage statistic).

**Caveats found during verification:**
- slsa-github-generator is marked archived on GitHub as of 2026-12-07 despite a 2026-12-02 push — flagged in technique 10.
- Spring Cloud Contract moved to spring-attic and is archived — flagged in technique 7.
- adr-tools (last push 2024-04-25) and NetArchTest (last push 2024-07-29) are mature but show low recent activity — flagged in techniques 3 and 4.