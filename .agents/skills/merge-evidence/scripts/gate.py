"""Offline classroom model. Never invoke as an authoritative CI status check."""
import argparse
import hashlib
import json
from pathlib import Path

POLICY = "calendar-v1"
PIN = "calendar/datecore.lock"
OLD, TARGET = "1.4.2", "1.4.3"
CONSUMERS = {"billing": "b17", "reports": "r32"}
REQUIRED = {"group", "index", "consumers", "attempt", "files", "resolved",
            "other_delta", "contracts", "rollback", "ticket", "digest", "policy"}


def digest(version):
    return hashlib.sha256(("Calendar+DateCore@" + version).encode()).hexdigest()


def result(decision, *reasons):
    return {"mode": "simulation", "merge_authorized": False,
            "decision": decision, "reasons": list(reasons)}


def evaluate(e, expected_group):
    """Inputs are synthetic. The controller supplies the expected group separately."""
    hold = lambda reason: result("HOLD", reason)
    if type(e) is not dict or set(e) != REQUIRED:
        return hold("schema")
    if (type(expected_group) is not str or len(expected_group) != 64
            or any(c not in "0123456789abcdef" for c in expected_group)
            or e["group"] != expected_group or e["policy"] != POLICY):
        return hold("subject_or_policy")
    if type(e["attempt"]) is not int or e["attempt"] < 1:
        return hold("attempt")
    if e["index"] != CONSUMERS or type(e["consumers"]) is not dict or set(e["consumers"]) != set(CONSUMERS):
        return hold("inventory")
    if any(type(e[k]) is not bool for k in ("other_delta", "contracts", "rollback")):
        return hold("unknown_check")
    if type(e["files"]) is not dict or type(e["resolved"]) is not str or type(e["ticket"]) is not str:
        return hold("malformed_input")
    if e["digest"] != digest(e["resolved"]):
        return hold("artifact")
    failed = []
    for name, revision in CONSUMERS.items():
        row = e["consumers"][name]
        if (type(row) is not dict or set(row) != {"revision", "digest", "pass", "group"}
                or row["revision"] != revision or row["digest"] != e["digest"]
                or row["group"] != expected_group or type(row["pass"]) is not bool):
            return hold("consumer_evidence." + name)
        if not row["pass"]:
            failed.append("downstream." + name)
    review = []
    if e["ticket"] != "M-17":
        review.append("owner_required")
    if set(e["files"]) != {PIN} or e["files"].get(PIN) not in (OLD, TARGET):
        review.append("scope")
    if e["attempt"] > 2:
        review.append("budget")
    if e["other_delta"] or e["files"].get(PIN) != e["resolved"]:
        review.append("upstream_graph")
    if not e["contracts"]:
        review.append("contract")
    if not e["rollback"]:
        review.append("recovery")
    if review or failed:
        return result("HUMAN_REVIEW", *review, *failed)
    if e["resolved"] == OLD:
        if e["attempt"] == 2:
            return result("HUMAN_REVIEW", "budget")
        return dict(result("REQUEST_FIX", "upstream.pin"), feedback={
            "ticket": "M-17", "only_path": PIN, "observed": OLD, "required": TARGET,
            "remaining": 1, "instruction": "Change only the pin. Request fresh verification."
        })
    return result("ELIGIBLE", "all_modeled_obligations_met")


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate key")
        obj[key] = value
    return obj


def read_record(path):
    raw = Path(path).read_bytes()
    if len(raw) > 65536:
        raise ValueError("oversized")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record")
    parser.add_argument("--group", required=True)
    args = parser.parse_args()
    try:
        outcome = evaluate(read_record(args.record), args.group)
    except (OSError, ValueError, RecursionError):
        outcome = result("HOLD", "unreadable_input")
    print(json.dumps(outcome, indent=2))
    raise SystemExit(0 if outcome["decision"] == "ELIGIBLE" else 2)
