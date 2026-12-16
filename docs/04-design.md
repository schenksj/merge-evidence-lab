# 4 · System design | The evidence required to merge

## Direction matters

Follow **depends on** arrows from the consumer to the provider.

```text
Billing application  ──depends on──▶  Calendar library  ──depends on──▶  DateCore
Reports pipeline     ──depends on──▶  Calendar library
       downstream                       change target                    upstream
```

For Calendar, upstream assurance asks whether the approved DateCore version reached the artifact and whether any other dependency moved. Downstream assurance asks whether Billing and Reports still behave correctly when they load the new Calendar. The direction is relative. Calendar is upstream of Billing and downstream of DateCore. For data lineage a producer is upstream of its consuming pipeline, while records flow from producer to consumer. Always label the edge meaning.

## Control flow

1. **Intake.** A trusted controller opens a case against a known maintenance ticket. Freeze target repository, base, exact allowed edit, owner, approved artifact, expected consumers, prohibited side effects and expiration. Accept already-triaged security cases from the responsible team. Keep their details in the restricted case system. Require human sign-off on closure.
2. **Discovery.** A read-only process collects the baseline build graph and private index snapshot. Map deployed versions, consumer owners and data contracts. Investigate discrepancies before granting the change a low-risk classification. The agent may propose missing consumers. It cannot remove any.
3. **Proposal.** Run an approved recipe on an isolated checkout where possible. Give the coding agent only the ticket, allowed files, sanitized facts and a narrow workspace. Generate a candidate commit. Store generator, recipe version and attempt number separately from the source tree.
4. **Verification.** A protected controller computes the actual tree diff, including modes, deletions, symlinks, generated files and submodules. Rebuild baseline and candidate in isolated environments. Verify the intended outcome, absence of unrelated changes, upstream resolution, downstream compatibility, owner restrictions and recovery readiness.
5. **Repair or abstention.** Return a bounded reason code for an in-scope mismatch. Other failures go to the responsible owner. If evidence collection fails, route to platform operations. Do not prompt the agent to repair a broken evaluator.
6. **Integration.** PR evidence can qualify a candidate for queue entry. The final gate verifies a new set of evidence for the merge group with the latest base. A protected GitHub App can report one required check for the exact group. Use the platform’s merge mechanism with no bypass. Enforce human approvals whenever required by repository policy.
7. **Observation.** Record the merged tree and built artifact digest, follow exposure through releases, watch the defined outcome window and connect subsequent incidents to the decision. Halt the cohort on material harm or evidence integrity failure.

## Evidence envelope for a production implementation

| Authority | Required fields | Invalidating event |
|---|---|---|
| Controller | Tenant, repository ID, PR, issue, base, head, group SHA, attempt, policy digest, expiry | Push, rebase, regroup, policy update or ticket withdrawal |
| Inventory service | Expected repositories and revisions, index build mapping, exclusions, completeness and source-set coverage | Freshness breach, poor attribution, inventory drift or partial results |
| Trusted build service | Input tree, toolchain, locked graph, artifact digests, baseline comparison, runner identity | Artifact substitution, dependency drift or missing build |
| Consumer owners’ CI | Consumer commit, candidate artifact digest actually loaded, suites, test counts, failures, skips and fixture versions | Missing, skipped, flaky, mismatched or stale job |
| Release controller | Owner, rollback target, drill result, observation criteria, rollout capacity | No safe restoration path or exhausted error budget |
| Policy service | Signed decision, input digests, reason codes, timestamps and superseded decision | Changed evidence or manual suspension |

These are design requirements. The offline demonstration models a subset with local data and simulated identities. It cannot authenticate issuers.

Store immutable records outside the PR. Validate issuer identity and signature against platform-managed keys, ensure the subject and audience match, reject unexpected schemas, duplicate records and expired attestations, and use a trusted clock. Verify checks came from the designated application. A passing status with the same display name from another source is insufficient. Restrict decision records by tenant and retain evidence according to the organization’s data policy.

## Decision semantics

| Precedence | Condition | Disposition | Who can unblock |
|---|---|---|---|
| 1 | Malformed or missing evidence, conflicting revisions, invalid authority or stale group | Hold | Controller recollects trusted evidence |
| 2 | Excluded change, broken downstream invariant, ambiguous intent, rollback gap or exhausted retries | Human review | Service, platform or security owner |
| 3 | Reproducible mismatch with an approved in-scope correction | Request correction | Coding agent commits a new attempt |
| 4 | Every required check passes for the current permitted candidate | Eligible under this policy | Independent platform gate evaluates integration |

A missing fact outranks a repairable mismatch. An agent must never fix around an unknown consumer. Use an atomic transition keyed by case, group and policy version. Before consuming a decision, compare current state with that key. Deduplicate event redelivery. Serialize retries per case and cap both attempts and elapsed time. A new commit invalidates prior candidate results. A new ticket cannot be used to reset an exhausted budget without owner review.

## Failure analysis

| Failure | Control | Evidence that the control works |
|---|---|---|
| Candidate includes instructions in source or logs | Treat all content as data, isolate the proposer, return fixed messages | Replay an instruction-like string and verify it never enters feedback |
| Proposed edit weakens tests or policy | Independent diff and protected fixtures outside the editable tree | A mixed manifest and test edit cannot qualify |
| Local tests silently exercise the released library | Require the loaded artifact digest from each consumer | A green result for the old artifact is rejected |
| Index misses an unbuilt consumer | Independent expected set, exact revision reconciliation | Omit one green consumer and expect a hold |
| Flaky check passes after repeated retries | Preserve all attempts, separate infrastructure retries, escalate inconsistent results | Conflicting results cannot be collapsed to the latest pass |
| Many repositories receive one flawed recipe | Small waves, campaign-level stop switch, independent sample review | Simulate suspension and verify new admissions stop |
| Agent and evaluator share the same assumption | Owner fixtures, held-out replay and independent reviewers | A plausible patch that violates an invariant fails |

Untrusted builds should have no merge authority, signing material, production access or unrestricted outbound access. Run them on disposable workers, isolate caches and restrict dependency sources. The policy service consumes validated records without executing candidate code. Never run privileged workflows from the proposed branch.

## Recovery and audit

Pause admissions first. Preserve the case, candidate, policy and affected artifact list. Remove pending groups, stop distribution and have the release owner restore a known good version or follow the pre-agreed forward repair plan. Confirm recovery using the same invariants that signaled failure. A revert is another change subject to review. Resume only after the owner adds a regression case, reruns the affected cohort and records a decision. Review override frequency separately so exceptions cannot silently become the norm.
