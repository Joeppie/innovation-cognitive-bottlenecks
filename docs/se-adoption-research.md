# Adoption research for the overview table

Companion to `se-deliverable-enriched.md`. Every URL below was checked with
`curl -s -o /dev/null -w '%{http_code}' -L --max-time 20` on 2026-12-07 and
returned 200 (the code in parentheses). Nature of each source: *own* = the
adopter's own blog/repo/docs; *case study* = the vendor's case-study page naming
and quoting the customer (marked as such in the table cell).

1. **Executable specifications (BDD)**
   - Cabify — acceptance tests written as Cucumber/Gherkin specifications as documentation (own): https://tech.cabify.com/blog/engineering/acceptance-testing-go-services-using-aceptadora (200)
   - Endjin — Gherkin executable specifications for data/analytics; HMRC payroll rules specified as BDD (own): https://endjin.com/blog/2022/09/gherkin-executable-specifications-bdd-data-and-analytics (200)
2. **Spec-driven development**
   - AWS (Kiro) — spec-driven IDE with requirements/design/tasks (own docs): https://kiro.dev/docs/ (200)
   - GitHub (spec-kit) — spec-driven development toolkit (own repo): https://github.com/github/spec-kit (200)
3. **ADRs + repo-local knowledge base**
   - OpenAI — harness engineering post: docs/ directory as system of record, AGENTS.md as table of contents, doc-gardening agent (own): https://openai.com/index/harness-engineering/ (200)
   - No second verifiable adopter found; the UK GDS Way page (gds-way.digital.cabinet-office.gov.uk) was unreachable from this machine (connection failure, twice). A parallel research agent reported it reachable; the two connection failures here stand, so it is not in the table.
4. **Architecture conformance tooling**
   - CADDi — ArchUnit layer checks on a Java codebase, incl. driving AI agents with the same rules (own): https://caddi.tech/2025/04/16/093000 (200)
   - FINOS Waltz — ArchUnit rules for endpoints/services/data-access layering at build time (own project blog): https://waltz.finos.org/blog/waltz/dev/2019/01/20/arch-unit.html (200)
   - Dropped: Netflix "Scaling ArchUnit with Nebula ArchRules" (netflixtechblog.com, 403 to curl — Medium bot block); github.com/Netflix/nebula-archrules (404); Cloudflight (404).
5. **Mutation testing**
   - Atlassian — Pitest-based mutation coverage with a pull-request threshold gate in Jira backends (own): https://www.atlassian.com/blog/atlassian-engineering/rovo-dev-cli-and-mutation-testing-to-write-better-tests (200)
   - Sentry — Stryker mutation testing of the JavaScript SDKs in CI (own): https://blog.sentry.io/mutation-testing-js-sdks (200)
6. **Property-based testing**
   - Anthropic — agent that writes Hypothesis property-based tests and found bugs in NumPy/SciPy/Pandas (own research site): https://red.anthropic.com/2026/property-based-testing (200)
   - Hetzner — property-based testing of a cloud API backend rewrite, old-vs-new equivalence (own): https://www.hetzner.com/blog/cloud-api-backend-rewrite-and-property-based-testing/ (200)
   - Row Zero — property-based and invariant testing of a spreadsheet engine (own): https://rowzero.com/blog/property-based-testing (200)
7. **Consumer-driven contract testing**
   - eBay — contract-testing adoption case study with Pact and Spring Cloud Contract (own): https://innovation.ebayinc.com/tech/engineering/api-evolution-with-confidence-a-case-study-of-contract-testing-adoption-at-ebay (200)
   - GOV.UK Pay — contract testing in the build pipeline, lessons learned (own government blog): https://technology.blog.gov.uk/2019/01/29/lessons-learnt-using-contract-testing-in-gov-uk-pay (200)
   - Dropped: Delivery Hero (403 to curl), DoorDash (403 to curl).
8. **AI-assisted code review**
   - Cloudflare — orchestrating AI code review at scale: tiered reviewers by change size and sensitivity (own): https://blog.cloudflare.com/ai-code-review/ (200)
   - Swiggy — mandatory first reviewer before human approval (vendor case study naming and quoting the customer): https://www.coderabbit.ai/case-studies/how-coderabbit-is-helping-swiggy-ship-faster (200)
   - trivago — first-pass AI review before human reviewers (vendor case study naming and quoting the customer): https://www.coderabbit.ai/case-studies/trivago-raises-the-floor-for-code-review-with-coderabbit (200)
9. **Risk-based PR triage**
   - TradersPost — risk-proportional review: path-based risk tiers, review-width routing, escalation-only rule (own engineering blog): https://blog.traderspost.io/article/risk-proportional-review-for-ai-agents (200)
   - Few named adopters: the other sources found were pattern descriptions (third-party), not adopters.
10. **Provenance and lineage tracking**
    - Red Hat — software provenance with in-toto attestations and SLSA predicates in the Konflux build system (own): https://developers.redhat.com/articles/2025/05/15/how-we-use-software-provenance-red-hat (200)
    - Datadog — Turnstile: in-toto attestations for every container image, supply-chain policy enforcement (own): https://www.datadoghq.com/blog/engineering/software-supply-chain-policy-enforcement/ (200)
    - AdaCore — SLSA build level 3 with in-toto provenance files shipped to customers (own): https://www.adacore.com/blog/adacore-software-supply-chain-security-evolution (200)
    - Dropped: Palantir in-toto post (403 to curl); HashiCorp Packer provenance post (429 rate-limited, not retried into the table).
11. **Golden/representative suites and agentic regression journeys**
    - mabl — 17-test PR gate chosen from tiered real-usage user journeys, agent-assisted selection (own): https://www.mabl.com/blog/why-our-pr-gate-has-17-tests (200)
    - Apollo — replayable "ideal conversation" regression suite gating an AI assistant (own tech blog): https://netlify.apollo.io/tech-blog/how-we-enabled-reliable-testing-and-iteration-for-apollos-ai-assistant (200)
12. **Per-change ephemeral runtime**
    - Vercel — preview deployments: per-change bootable environments (own docs): https://vercel.com/docs/deployments/preview-deployments (200)
    - Netlify deploy-preview docs path 404; not included.
13. **Progressive delivery**
    - Netflix — Chaos Monkey fault-injection tooling (own repo): https://github.com/Netflix/chaosmonkey (200)
    - Google — SRE book release-engineering chapter: canarying and gradual rollout (own): https://sre.google/sre-book/release-engineering/ (200)
14. **Continuous autonomous audit agents**
    - OpenAI — Aardvark agentic security researcher (own announcement): https://openai.com/index/introducing-aardvark/ (200); harness open-sourced (own repo): https://github.com/openai/codex-security (200)
15. **Garbage-collection agents**
    - OpenAI — harness engineering post, "Entropy and garbage collection" section: Friday AI-slop ritual, doc-gardening agent (own): https://openai.com/index/harness-engineering/ (200)
16. **Formal methods**
    - AWS — automated reasoning validating every S3 ShardStore deployment (own Storage Blog): https://aws.amazon.com/blogs/storage/how-automated-reasoning-helps-us-innovate-at-s3-scale (200)
    - MongoDB — TLA+ specs with conformance checking against implementations (own): https://www.mongodb.com/company/blog/engineering/conformance-checking-at-mongodb-testing-our-code-matches-our-tla-specs (200)
    - Microsoft — spec-driven agentic migration: TLA+ specs extracted from code, model-checked, Verus-verified Rust (own Command Line blog): https://commandline.microsoft.com/agentic-software-engineering-large-scale-code-migration-language-modernization-spec-driven-development/ (200)
    - Also verified but not in the table cell: Datadog TLA+ Courier modeling (https://www.datadoghq.com/blog/engineering/formal-modeling-and-simulation/, 200); Oracle OCI TLA+ post (403 to curl, dropped).

## Notes

- Vendor case-study links (Swiggy, trivago) are marked in the table cell; the
  case study is the document that records the adopter's own quoted statements.
- Bot-blocked sources (403/429/000 to curl: Medium-hosted blogs, Oracle, GDS Way,
  Palantir, HashiCorp) were dropped rather than shipped unverified.
- All checks run 2026-12-07 from this machine.
- A parallel research subagent produced a thinner version of this file (no
  verified adopter for techniques 1, 5, 6, 7); this version supersedes it. Where
  the two disagreed (GDS Way reachability), the checks recorded here stand.