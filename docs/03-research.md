# 3 · Research review | What counts as evidence?

This targeted review draws on primary empirical papers, engineering reports, product documentation and operational guidance. It is not a systematic literature review. The studies differ in languages, task selection, human intervention and outcome definitions. Pooling their success rates would obscure those differences. The central question is whether an observation supports a particular decision.

## Repair correctness

**Qi, Long, Achour and Rinard, ISSTA 2015.** [An Analysis of Patch Plausibility and Correctness for Generate-and-Validate Patch Generation Systems](https://people.csail.mit.edu/rinard/paper/issta15.pdf) examined GenProg, RSRepair and AE. The authors identified evaluation infrastructure errors and patches effectively deleting functionality. Some reported successes did not even pass the intended validation suite. This is evidence about specific older systems. It does not estimate a modern agent’s failure rate.

**Design implication.** Check that the intended tests actually ran, on the intended artifact, with expected assertions intact. A red-to-green example should be paired with preservation tests for adjacent behavior. If an agent fixes an error by dropping a record, the error count may improve while the product fails. Require a record conservation invariant. Independently exercise the test harness with a known failing case.

**Jimenez et al., ICLR 2024.** [SWE-bench](https://arxiv.org/abs/2310.06770) derives 2,294 tasks from issues and pull requests in 12 Python repositories. It provides a repeatable way to study issue resolution. [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/) describes expert review of problem clarity, restrictive tests and setup problems, resulting in 500 selected samples. Tests can reject valid alternatives as well as admit incomplete implementations.

**Design implication.** Store an owner-approved behavioral statement independent of the historical diff. Keep a stable set of previously passing tests and separately identify checks that demonstrate the requested change. When a test encodes an accidental implementation detail, send the disagreement to an owner. Do not let the coding agent modify the oracle in the same attempt. Benchmark success omits private build variants, cross-service contracts, deployment and recovery.

## Agent interfaces and industrial repair

**Yang et al., 2024.** [SWE-agent](https://arxiv.org/abs/2405.15793) studies how interface design affects a language model’s ability to navigate repositories, edit code and run tests. The result motivates a structured repair interface. It does not demonstrate that the agent can accurately decide its own readiness for release.

**Design implication.** Give the agent a small, stable vocabulary of check IDs, allowed paths, expected outcomes and retry limits. Compare it with unstructured CI feedback using identical tasks. Measure time to a valid correction and attempts to expand scope. Never pass entire logs to the agent by default.

**Meta Engineering, 2018.** [SapFix and Sapienz](https://engineering.fb.com/2018/09/13/developer-tools/finding-and-fixing-software-bugs-automatically-with-sapfix/) describes producing candidate repairs, validating them in isolation, sending them to engineers for review and tracking feedback. A reproducible crash gives a comparatively crisp signal. Many enterprise tickets lack one.

**Design implication.** Adopt the division between generation, validation and disposition. Record why an owner rejected a patch. The human approval step limits what this deployment can tell us about unattended merges.

**Ziftci et al., 2025.** [Migrating Code At Scale With LLMs At Google](https://arxiv.org/abs/2504.09691) reports 39 migrations by three developers over twelve months. Of 595 submitted code changes comprising 93,574 edits, the authors attribute 74.45% of changes and 69.46% of edits to the LLM. Their approach combines locating changes with model-assisted editing.

**Design implication.** Evaluate semantic discovery separately from generation. Submitted changes are a selected population. The reported generation fractions tell us nothing directly about the probability that an unreviewed candidate is safe. Count rejected and abandoned proposals when estimating costs.

## Integration and production evidence

**GitHub.** [Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) describes testing a temporary integration group containing current base and queued work ahead of the change. GitHub Actions checks must handle the separate `merge_group` event. A passing pull request may be tested against an obsolete base.

**Design implication.** Bind the final decision to the group SHA. Recompute affected consumers after regrouping. In the initial pilot serialize eligible changes and prohibit mixed groups. Verify plan and ruleset support before adopting a queue.

**Google SRE Workbook, chapter 16.** [Canarying Releases](https://sre.google/workbook/canarying-releases/) discusses comparing a candidate population with a control, metric selection and the hazards of noisy signals. Rollout limits exposure when traffic can be partitioned. It cannot undo a data mutation or recall a package already fetched.

**Design implication.** Require representative traffic, sufficient observations and a tested stop mechanism. For libraries, compare deployments of consumers that load different versions. For pipelines, shadow writes to an isolated destination and reconcile before promotion.

**DORA.** [Software delivery performance metrics](https://dora.dev/guides/dora-metrics-four-keys/) includes throughput, failure, recovery and rework measures. These describe delivery performance at service level. They are a poor substitute for an individual patch’s correctness.

**Design implication.** Pair review minutes saved with change failure and recovery outcomes. Attribute deploy incidents separately from merge decisions. Record unreleased changes as pending for operational outcomes.

## Evidence for a specific claim

| Claim | Strong direct observation | Useful supporting evidence | Common false inference |
|---|---|---|---|
| Requested change took effect | Rebuilt, packaged artifact has the approved dependency | Manifest diff, recipe output | A changed line determines the runtime version |
| Existing callers still work | Pinned consumers exercise candidate artifact | Typed references and API diff | Unchanged signatures preserve behavior |
| Inventory is complete within policy | Independent denominator reconciles with builds and deployments | Search results and owner declarations | No matches means nobody uses it |
| Change is ready to integrate | Protected checks on current integration group | PR checks and agent review | The branch’s previous green result is portable |
| Production is healthy | Representative control comparison and business invariants | Unit and integration tests | A merge proves a release will be safe |

No publication here demonstrates a generally safe autonomous merge rate across enterprise software. The evidence supports a bounded experiment with a falsifiable local risk target.
