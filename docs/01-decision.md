# 1 · Decision memo | Where autonomy is justified

**Fund a shadow pilot for approved dependency maintenance in a single internal Java library family.** Keep humans responsible for production merges during validation. The first candidate for delegated authority is a pinned patch update with unchanged public contracts, known consumers, a reproducible build and a tested recovery path. If the organization cannot enumerate consumers, choose a leaf application with equivalent controls instead.

## What we are buying

The expensive part of enterprise repair is often determining what will break outside the edited repository. A build answers a local question. A dependency index can locate a downstream client that only compiles monthly. Its compatibility test can detect a behavioral regression that both a local build and a reviewer miss. The business case depends on whether this extra evidence catches consequential mistakes at acceptable cost. Measure that increment explicitly.

Consider a fictional date formatter. Maintenance ticket M-17 approves upgrading its backing library from 1.4.2 to 1.4.3. The library compiles and the upstream test suite is green. An invoice exporter still expects blank dates to remain blank. The new default prints an epoch date. A signature comparison passes. A preserved consumer fixture fails. That single failure should dominate every favorable model assessment. If the approved scope is only a version pin, changing the exporter or adding an adapter requires a new decision.

Now suppose the first candidate simply updated a different manifest. The independent build reports that the target still resolves to 1.4.2. An agent can act on this discrepancy within the original mandate. A fresh build of the corrected pin plus all consumer checks can return to the queue. The distinction between these cases is the authority to remedy the failure.

## Allocate four separate powers

1. **Specify.** A service owner approves a precise outcome, exclusions, evidence requirements and a rollback owner. For an already reported security issue, the responsible security team supplies the approved fixed release and closure criteria through its existing process. A version change alone cannot close the issue.
2. **Propose.** Prefer a reviewed repeatable transformation for routine edits. Use a coding agent for context, exceptions and explaining the smallest viable correction. Neither may redefine success.
3. **Decide.** A separately governed verifier applies mandatory predicates to independently collected results. Missing, ambiguous or conflicting evidence stops automation. A model can raise a concern for review. Its confidence cannot satisfy a predicate.
4. **Release.** The delivery system controls exposure, rollback and incident response. A merged change can remain unreleased. A published package may be effectively irreversible even when a Git revert is easy.

## Alternatives and selection

| Approach | Useful property | Material gap | Role |
|---|---|---|---|
| Existing CI plus reviewer | Context for ambiguous intent | Inconsistent cross-repository coverage and queue delay | Baseline and fallback |
| Approved recipe plus existing CI | Repeatable, inexpensive edits | Same deterministic mistake can propagate across many repositories | Preferred generator for known patterns |
| Agent proposes and grades | Fast iteration on ambiguous changes | Correlated errors and no independent guarantee of scope | Advisory critique only |
| Semantic inventory plus independent policy and tests | Inspectable reasons for inclusion, exclusion and escalation | Requires reliable inventory, fixtures and platform ownership | Pilot under comparison |

Avoid a weighted score at launch. Combining ten checks over the same build does not provide ten independent observations. A weighted average can also conceal a failed contract. First decide whether every mandatory obligation is met. Among eligible patches, prioritize by expected benefit, exposure and queue capacity.

## Boundaries of the first delegation

Include one repository, one owner-approved coordinate and version transition per ticket, one ordinary manifest edit, no new transitive changes, complete internal consumer accounting, a protected baseline and a rehearsed rollback. Exclude public packages with unknown adopters, authorization and privacy behavior, data rewrites, release automation, changes to tests or gates, and urgent exceptions. Route a security-related ticket to human review in the first pilot even if its patch resembles an ordinary update. Time pressure goes to an expedited reviewer.

Expansion requires evidence for each new workload and change family. A patch release label describes publisher intent. A source-compatible change may still alter wire formats, error handling, timing, precision or resource use.

## Decision requested of a pilot sponsor

Nominate a library owner, a downstream owner and a platform engineer. Give them a fixed budget for historical replay and prospective observation. Ask for three outputs before delegating any merges.

- A reconciliation between the private index, build inventory and deployed consumers with every unexplained discrepancy recorded.
- A blinded comparison against today’s process showing which wrong decisions were prevented, what remained invisible and what extra compute cost.
- A witnessed exercise that stops the queue, identifies affected artifacts and restores the previous release.

If the portfolio is too small to estimate risk, keep generating fixes and evidence for reviewers. That can be worthwhile even if delegation never becomes economical.
