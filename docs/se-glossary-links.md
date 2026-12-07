- **500 hPa** | https://www.noaa.gov/jetstream/upper-air-charts/constant-pressure-charts-500-mb
- **Aardvark** | https://openai.com/index/introducing-aardvark/
- **ADR (architecture decision record)** | https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions.html
- **Alloy** | https://alloytools.org
- **ArchUnit** | https://www.archunit.org
- **ARTS (Automated Radar Terminal System)** | https://en.wikipedia.org/wiki/Automated_Radar_Terminal_System
- **Basel II / Basel III** | https://www.bis.org/bcbs/
- **BDD (behavior-driven development)** | https://en.wikipedia.org/wiki/Behavior-driven_development
- **Bill of materials (SBOM)** | https://en.wikipedia.org/wiki/Software_bill_of_materials
- **CDO (collateralized debt obligation)** | https://en.wikipedia.org/wiki/Collateralized_debt_obligation
- **Canary / shadow deployment** | https://martinfowler.com/bliki/CanaryRelease.html
- **Chaos probe** | https://en.wikipedia.org/wiki/Chaos_engineering
- **Chrome DevTools Protocol (CDP)** | https://chromedevtools.github.io/devtools-protocol/
- **CodeRabbit** | https://coderabbit.ai
- **Consumer-driven contract** | https://docs.pact.io
- **Constitution (spec-driven development)** | https://github.com/github/spec-kit
- **Drift** | — (no reasonable visitable site; see Notes)
- **EARS notation (Easy Approach to Requirements Syntax)** | https://alistairmavin.com/EARS
- **Effective challenge** | https://www.federalreserve.gov/boarddocs/srletters/2011/SR1107.htm
- **ENIAC** | https://en.wikipedia.org/wiki/ENIAC
- **Ephemeral environment** | — (no reasonable visitable site; see Notes)
- **Feature flag** | https://en.wikipedia.org/wiki/Feature_toggle
- **False positive / false negative** | https://en.wikipedia.org/wiki/Type_I_and_type_II_errors
- **fast-check** | https://github.com/dubzzz/fast-check
- **Gaussian copula** | https://en.wikipedia.org/wiki/Gaussian_copula
- **GitHub Copilot code review** | https://docs.github.com/en/copilot/concepts/agents/code-review
- **GIVEN-WHEN-THEN** | https://cucumber.io/docs/gherkin/
- **Golden repository** | https://openai.com/index/introducing-aardvark/
- **Goodhart's law** | https://en.wikipedia.org/wiki/Goodhart%27s_law
- **Graphite Diamond** | https://graphite.dev
- **Greptile** | https://greptile.ai
- **Hypothesis** | https://hypothesis.works
- **Idempotence** | https://en.wikipedia.org/wiki/Idempotence
- **in-toto** | https://in-toto.io
- **Invariant** | https://en.wikipedia.org/wiki/Invariant_(computer_science)
- **Kiro** | https://kiro.dev
- **Leverage ratio** | https://www.bis.org/committees/bcbs/basel-framework/standard/lev
- **LogQL** | https://grafana.com/docs/loki/latest/logql/
- **Mechanistic interpretability** | https://en.wikipedia.org/wiki/Mechanistic_interpretability
- **Model cards** | https://arxiv.org/abs/1810.03993
- **Model checking** | https://en.wikipedia.org/wiki/Model_checking
- **MOS (Model Output Statistics)** | https://en.wikipedia.org/wiki/Model_output_statistics
- **Mutation score** | https://en.wikipedia.org/wiki/Mutation_testing
- **mutmut** | https://github.com/boxed/mutmut
- **Observability** | https://en.wikipedia.org/wiki/Observability
- **Pact** | https://pact.io
- **Pitest** | https://pitest.org
- **PromQL** | https://prometheus.io/docs/prometheus/latest/querying/basics/
- **Provenance trailer** | https://git-scm.com/docs/git-interpret-trailers
- **QuickCheck** | https://en.wikipedia.org/wiki/QuickCheck
- **Recall** | https://en.wikipedia.org/wiki/Precision_and_recall
- **Round-trip property** | — (no reasonable visitable site; see Notes)
- **S1 index** | https://cawcr.gov.au/projects/verification/verif_web_page.html
- **SCAP (Supervisory Capital Assessment Program)** | https://en.wikipedia.org/wiki/Supervisory_Capital_Assessment_Program
- **SLSA (Supply-chain Levels for Software Artifacts)** | https://slsa.dev
- **SR 11-7** | https://www.federalreserve.gov/boarddocs/srletters/2011/SR1107.htm
- **SpecFlow** | https://specflow.org
- **spec-kit** | https://github.com/github/spec-kit
- **Stressed VaR** | https://www.bis.org/publ/bcbs158.htm
- **Stryker** | https://stryker-mutator.io
- **Survivor mutant** | https://en.wikipedia.org/wiki/Mutation_testing
- **Tessl** | https://tessl.io
- **Threat model** | https://en.wikipedia.org/wiki/Threat_model
- **TLA+** | https://lamport.azurewebsites.net/tla/tla.html
- **Traceability matrix** | https://en.wikipedia.org/wiki/Traceability_matrix
- **TraceQL** | https://grafana.com/docs/tempo/latest/traceql/
- **Transponder** | https://en.wikipedia.org/wiki/Transponder
- **VaR (Value at Risk)** | https://en.wikipedia.org/wiki/Value_at_Risk
- **Vector** | https://vector.dev
- **Victoria logs / metrics / traces** | https://docs.victoriametrics.com/

## Notes

All URLs above were verified this session with `curl -s -o /dev/null -w '%{http_code}' -L --max-time 15 URL` returning 200 (200 after redirects where applicable). 67 of 70 entries mapped; 3 have no reasonable visitable site:

- **Drift** — the document's usage (gap between system behavior and human modeling capacity, architecture drift, spec drift) is document-specific; no defining paper, standard, or reliable reference page exists for this sense.
- **Ephemeral environment** — a DevOps practice with no canonical defining source; no Wikipedia article and no standards body page.
- **Round-trip property** — a general property-based-testing concept with no canonical standalone source; the Wikipedia "Round-trip" article is a disambiguation page.

URLs replaced after a failed check:

- **Chrome DevTools Protocol (CDP)**: developer.chrome.com/docs/devtools/protocol returned 404 → https://chromedevtools.github.io/devtools-protocol/ (the official CDP reference).
- **in-toto**: in-toto.dev was unreachable (connection failed repeatedly) → https://in-toto.io (the project's reachable official site).
- **Model cards**: the ACM DL page for Mitchell et al. (dl.acm.org/doi/10.1145/3287560.3287590) returned 403 → https://arxiv.org/abs/1810.03993 (the paper's arXiv page).
- **EARS notation**: IEEE Xplore (both /document/ and /abstract/document/ forms) blocked non-browser requests (202/418) and ACM DL returned 403 → https://alistairmavin.com/EARS (co-author Alistair Mavin's official EARS guide, covering the 2009 Rolls-Royce origin).
- **Canary / shadow deployment**: en.wikipedia.org/wiki/Canary_release is a redirect to "Feature toggle" (no standalone article) → https://martinfowler.com/bliki/CanaryRelease.html.
- **False positive / false negative**: en.wikipedia.org/wiki/False_positive_test returned 404 → https://en.wikipedia.org/wiki/Type_I_and_type_II_errors.
- **Leverage ratio**: bis.org/bcbs/basel3/leverage.htm returned 404 → https://www.bis.org/committees/bcbs/basel-framework/standard/lev (Basel Framework LEV standard).
- **SR 11-7 / Effective challenge**: federalreserve.gov/supervisionreg/srletters/sr1107.htm returned 404 (both cases, with and without browser UA) → https://www.federalreserve.gov/boarddocs/srletters/2011/SR1107.htm (the SR 11-7 letter, reachable).
- **GitHub Copilot code review**: earlier-guessed docs.github.com paths returned 404 → https://docs.github.com/en/copilot/concepts/agents/code-review.
- **LogQL**: grafana.com/docs/loki/latest/query/logql/ returned 404 → https://grafana.com/docs/loki/latest/logql/.
- **TraceQL**: grafana.com/docs/tempo/latest/traces/traceql/ returned 404 → https://grafana.com/docs/tempo/latest/traceql/.
- **Graphite Diamond**: graphite.dev/product/diamond returned 404 → https://graphite.dev.
- **Alloy**: alloy.mit.edu unreachable → https://alloytools.org.
- **S1 index**: journals.ametsoc.org pages for Teweles & Wobus (1954) returned 405 and glossary.ametsoc.org returned 403 to curl → https://cawcr.gov.au/projects/verification/verif_web_page.html (forecast-verification methods FAQ that defines the S1 score from Teweles & Wobus 1954).
- **MOS (Model Output Statistics)**: the AMS page for Glahn & Lowry (1972) returned 405 (and its DOI likewise) → https://en.wikipedia.org/wiki/Model_output_statistics.
- **SpecFlow**: reqnroll.info was unreachable (connection failed repeatedly), and github.com/specflow/specflow and github.com/techtalk/SpecFlow both returned 404 → https://specflow.org (the official domain; it redirects to Tricentis's ShiftSync community hub, the product's current home, 200 after redirect).
- **ADR (architecture decision record)**: Nygard's post is served over http and redirects to the https www.cognitect.com form; the final https URL is listed.

Shared URLs (separate entries, same canonical target): **SR 11-7** and **Effective challenge** (the requirement is defined in the SR 11-7 letter); **Mutation score** and **Survivor mutant** (both defined in the Mutation testing article); **Aardvark** and **Golden repository** (the term's origin in the document is the Aardvark announcement); **Constitution (spec-driven development)** and **spec-kit** (both the spec-kit repository).