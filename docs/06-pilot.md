# 6 · Pilot design and promotion criteria

## Testable proposition

For a predeclared cohort of reversible maintenance changes, semantic discovery plus independent verification will reduce unsafe recommendations relative to existing CI, while saving reviewer time relative to manual evidence collection. The pilot can fail on safety, economics or coverage. A gate that abstains on everything has no demonstrated utility.

## Study design

1. **Define the cohort prospectively.** Record language, owner, artifact, supported versions, change family, downstream exposure, release cadence and exclusions. Freeze thresholds and observation windows before viewing outcomes. Include attempted, rejected, reverted and abandoned changes. Record unavailable histories.
2. **Reconstruct a time-correct baseline.** Use the original base, dependency locks, available inventory and tests as of each decision. Keep subsequent fixes and incident reports hidden until labeling. A patch already public in training data is a weak test of generation. Prefer prospective internal cases for that comparison.
3. **Run paired comparisons.** Apply A, current CI alone, B, CI plus approved recipe and local contract checks, and C, B plus semantic inventory and downstream validation, to the same candidate. Record the cases where decisions differ. Separately compare recipe-only and agent-assisted proposals with the verifier held fixed. This separates finding better patches from rejecting poor ones.
4. **Adjudicate independently.** Two owners blinded to the generating method label intended outcome, preserved behavior and operational acceptability. A third resolves disagreement. Keep unknowns distinct. Record both pre-merge defects detected by reviewers and observed post-release failures. A rejected patch without deployment has no observed production outcome.
5. **Stress the evaluator.** Add synthetic cases with stale revisions, omitted consumer, wrong artifact, extra file, misleading green checks, unavailable telemetry, partial build and exhausted retries. These test invariants. Never count seeded cases as naturally observed incident frequencies.
6. **Run prospectively in shadow.** Timestamp each recommendation before humans decide. Keep current protections. Review every eligible case and sample abstentions. Follow actual deployments for a defined window, for example 30 days plus one full reporting cycle where relevant. Censor cases with insufficient follow-up. Investigate any evidence that the recommendation influenced the supposedly independent reviewer.

## Scorecard

| Metric | Numerator and denominator | Interpretation |
|---|---|---|
| Unsafe recommendation rate | Independently judged unsafe among fully adjudicated eligible decisions | Primary pre-merge risk |
| Evidence coverage | Complete cases divided by all in-scope submissions | Exposes inventory and CI gaps |
| Eligibility | Eligible divided by all in-scope submissions | Prevents abstention from masquerading as safety |
| Missed opportunities | Safe cases in a representative adjudicated sample of holds and reviews | Cost of conservative rules |
| Incremental detection | Unsafe candidates admitted by B and stopped by C, with reasons | Value of downstream evidence |
| Repair yield | Cases reaching eligibility within budget divided by cases sent for correction | Feedback utility |
| Operational harm | Attributable failed releases divided by observed releases with completed follow-up | Separate from pre-merge labels |
| Cost and latency | Reviewer minutes, compute, model cost and p50/p95 time per submitted case | Include blocked and retried cases |

Report counts, uncertainty and severity by cohort. Show unresolved cases and a sensitivity analysis treating every unresolved eligible case as unsafe. Distinguish correlated changes sharing one recipe, dependency, owner or deployment. A hundred applications receiving one identical edit may reveal only one underlying failure mechanism.

## Quantifying what zero failures means

For independent Bernoulli outcomes with a fixed common failure probability, observing zero failures in n trials gives an exact one-sided 95% upper bound of `1 - 0.05^(1/n)`. This follows by setting the probability of zero failures, `(1-p)^n`, to 0.05.

| Fully observed independent cases | Failures | Upper bound |
|---:|---:|---:|
| 100 | 0 | 2.95% |
| 300 | 0 | 0.994% |
| 1,000 | 0 | 0.299% |
| 2,995 | 0 | 0.100% rounded |

For an illustrative risk ceiling of 0.1%, at least 2,995 independent zero-failure observations are needed at a fixed analysis point. This is a sample-size illustration, not a recommended enterprise tolerance. Nonzero failures require an appropriate interval. Repeated looks, correlated campaigns, censored outcomes and changing policies invalidate a naive reading. Predefine analysis points, group by campaign, use cluster-aware analysis and consult a statistician for rare high-impact failures. Never combine shadow labels with deployment outcomes to clear a threshold.

## Operating plan

| Stage | Owner and exit evidence | Maximum authority |
|---|---|---|
| Inventory | Platform and service owners reconcile a representative slice, document gaps and confirm query provenance | Read-only discovery |
| Replay | Quality lead reproduces baseline, demonstrates rejection of every prohibited fixture and verifies the test harness | Offline recommendations |
| Shadow | Independent adjudicators report paired results, unknowns, decision time and uncertainty against signed risk/cost targets | Human merge |
| Limited delegation | Risk owner accepts cohort-specific residual risk, exercises stop and recovery, verifies ruleset and check identity | One in-flight change, one approved family |
| Expansion | Owners repeat evaluation for each new workload, model, recipe or materially changed policy | Explicitly approved scope only |

Proposed emergency rule for the pilot: pause on any material regression, unexpected authority, coverage contradiction, invalid evidence accepted or failed rollback drill. A platform owner operates the stop switch. Service owners restore affected consumers. The policy owner must document cause and successful replay before resumption. Continue human review during pauses.

## Decision log template

Record case and cohort, scope version, exact subject, evidence pointers, issuer identities, missing obligations, decision, agent attempts, override owner and reason, final disposition, release exposure, follow-up deadline, observed harms, recovery time and learning action. Keep private evidence in its approved store. Share only aggregate findings outside that boundary.

At the review meeting, ask which unsafe cases were caught only by downstream verification, which risks escaped all checks, which holds were avoidable, and how many reviewer hours remained saved after CI and incident costs. If the evidence cannot answer these questions, extend shadow operation.
