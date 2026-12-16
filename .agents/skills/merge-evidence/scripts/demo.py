"""Synthetic build and consumer replay. No network, Git operations or code execution from inputs."""
import json
from copy import deepcopy
from hashlib import sha256

from gate import CONSUMERS, OLD, PIN, POLICY, TARGET, digest, evaluate


def build(pin, attempt, *, regression=False):
    # Model an integration group. These identifiers are NOT real commits.
    group = sha256(f"base17/{pin}/{attempt}/{regression}".encode()).hexdigest()
    artifact = digest(pin)
    # Simulate two owner fixtures. A real runner would load the identified package.
    def format_date(value):
        if regression and value == "":
            return "1970-01-01"
        return value.strip()

    checks = {"billing": format_date("") == "",
              "reports": format_date(" 2026-01-31 ") == "2026-01-31"}
    return dict(group=group, index=CONSUMERS.copy(), attempt=attempt,
                consumers={name: dict(revision=rev, digest=artifact, group=group,
                                      **{"pass": checks[name]})
                           for name, rev in CONSUMERS.items()},
                files={PIN: pin}, resolved=pin, other_delta=False, contracts=True,
                rollback=True, ticket="M-17", digest=artifact, policy=POLICY)


def scenarios():
    first = build(OLD, 1)
    yield "unchanged pin", first, first["group"]
    # This deterministic stand-in consumes the same feedback an agent receives.
    feedback = evaluate(first, first["group"])["feedback"]
    corrected = build(feedback["required"], 2)
    group = corrected["group"]
    yield "fresh candidate", corrected, group
    broken = build(TARGET, 2, regression=True)
    yield "behavior changed", broken, broken["group"]
    cached = deepcopy(corrected)
    cached["consumers"]["billing"]["digest"] = digest(OLD)
    yield "green on old artifact", cached, group
    omitted = deepcopy(corrected)
    del omitted["index"]["reports"]
    yield "partial index", omitted, group
    yield "regrouped", corrected, broken["group"]
    drift = deepcopy(corrected)
    drift["other_delta"] = True
    yield "unexpected transitive change", drift, group
    exhausted = build(OLD, 2)
    yield "retry spent", exhausted, exhausted["group"]


if __name__ == "__main__":
    for label, record, group in scenarios():
        print(json.dumps({"scenario": label, "expected_group": group,
                          **evaluate(record, group)}))
