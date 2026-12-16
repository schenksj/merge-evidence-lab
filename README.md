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
