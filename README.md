# Merge Evidence Lab

**Which maintenance patches can safely skip a human merge decision?** Start with one approved, reversible change in a closed set of internal consumers. Have an agent propose the patch and explain failures. Let an independent service decide whether the exact integration candidate has earned admission. Keep release approval separate.

This is a research repository and an offline demonstration. No production credentials, active workflows, organization data, or merge permissions are required. All examples are fictional. No private index was queried.

## Read the argument

| Question | Document |
|---|---|
| Where would we start, and why? | [Decision memo](docs/01-decision.md) |
| What can Moderne actually substantiate? | [Code search and evidence](docs/02-moderne.md) |
| What does published work support? | [Research review](docs/03-research.md) |
| Who can act, and on whose evidence? | [System design and threat model](docs/04-design.md) |
| How do checks differ by workload? | [Verification playbooks](docs/05-workloads.md) |
| What evidence would justify autonomy? | [Pilot and evaluation](docs/06-pilot.md) |

The documents use primary sources and engineering judgment. Proposed controls and thresholds are hypotheses to validate locally. No source establishes a universal probability of safe merge.

## Run the rehearsal

Python 3.10+ with the standard library is sufficient. From the repository root run

```sh
python3 .agents/skills/merge-evidence/scripts/demo.py
python3 -m unittest discover -s tests -v
```

To exercise the [agent skill](.agents/skills/merge-evidence/SKILL.md) in a compatible coding agent, open a trusted checkout and ask it to **use $merge-evidence to rehearse M-17, draft correction feedback, and explain why green tests on an old artifact are held**. No model is needed to reproduce the deterministic decisions.

### Follow the evidence in both directions

Billing and Reports depend on Calendar. Calendar depends on DateCore. The approved change updates Calendar’s upstream DateCore pin. The downstream checks exercise Billing and Reports. See [the eight recorded decisions](examples/decisions.jsonl) and [the simulation contract](docs/07-rehearsal.md).

| Candidate | Gate result | Next step |
|---|---|---|
| [Original pin](examples/unchanged-pin.json) | REQUEST_FIX | Draft one scoped correction |
| [Corrected](examples/fresh-candidate.json) | ELIGIBLE | Stop at simulation |
| [Blank date changes](examples/behavior-changed.json) | HUMAN_REVIEW | Involve the consumer owner |
| [Green on stale artifact](examples/green-on-old-artifact.json) | HOLD | Recollect evidence |

**Never install this evaluator as a required production check.** Local JSON can be fabricated. Every output has `merge_authorized: false`. The lab has no live Moderne adapter, remote agent dispatcher, identity verification or merge executor.
