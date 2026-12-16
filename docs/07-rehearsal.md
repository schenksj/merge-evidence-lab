# 7 · Rehearsal and limits

## Run a single case

From the repository root, check the corrected fixture against the group from the exercise schedule.

```sh
python3 .agents/skills/merge-evidence/scripts/gate.py examples/fresh-candidate.json \
  --group 67d928f941712a74ddae11544bc08a7ced8fef941b7cf1639462c63a4502d7da
```

Repeat with `examples/green-on-old-artifact.json` and the same group. The Billing check says it passed, but its artifact identifier differs. Expect HOLD and exit code 2. Exit 0 means the simulated candidate was eligible. Always inspect the JSON. A nonzero exit without a valid decision is an evaluator failure.

## What the demonstration computes

- [demo.py](../.agents/skills/merge-evidence/scripts/demo.py) constructs a synthetic baseline attempt, reads structured feedback, applies the required pin in memory and generates a fresh group. A deterministic function stands in for a coding agent. A second scenario changes blank-date handling while retaining a passing local contract flag. The two consumer assertions execute in Python.
- [gate.py](../.agents/skills/merge-evidence/scripts/gate.py) compares the record with a fixed policy and separately supplied expected group. It checks the exact consumer set and revisions, binds results to the modeled coordinate digest and group, checks flags and scope, and limits corrections to one. Duplicate JSON keys, missing fields and non-boolean test results cannot produce an eligible decision.
- [The skill](../.agents/skills/merge-evidence/SKILL.md) directs an agent to interpret results, report missing obligations and compose a narrow correction. It cannot authorize a write. The tests exercise the Python evaluator and feedback contract. They do not measure model compliance.

## The evidence gap

| Lab shortcut | Required production replacement |
|---|---|
| Fixed dictionary of consumer revisions | Authorized inventory plus independently reconciled private index, build status, query records and freshness |
| Simulated manifest and a resolved string | Actual trusted tree comparison, baseline and candidate builds, full dependency graph and packaged artifact inspection |
| Hash of a version label | Digest of actual artifact bytes verified at build, distribution and load time |
| Synthetic group and supplied attempt | Trusted queue event, durable case ledger, deduplication, revocation and expiry |
| Boolean checks | Authenticated suite reports, test counts, protected fixtures and independently witnessed rollback |
| Python stand-in | Sandboxed proposal worker with scoped edits and an external controller |
| Local JSON result | Independent, authenticated decision service and protected integration policy |

The same version label can represent different behavior in this exercise. An attacker or mistaken producer can fabricate an internally consistent fixture. Even a perfect test run here provides no estimate of production risk.

## Integration sequence

Implement a read-only adapter first. Export a small authorized inventory and build manifest, corroborate every expected revision, and preserve unmatched consumers. Replay real protected CI reports without granting write permissions. Replace each simplified assertion with a verifier over authenticated records. Run the [pilot](06-pilot.md) before considering any merge authority. Keep synthetic data and real enterprise evidence in separate environments.
