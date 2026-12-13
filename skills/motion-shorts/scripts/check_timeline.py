"""Check the structure and contiguous timing of a Motion Shorts plan."""

import argparse
import json
from pathlib import Path
import sys


def validate(plan):
    if not isinstance(plan, dict):
        return ["The plan must be a JSON object."]
    duration = plan.get("duration_ms")
    if type(duration) is not int or duration <= 0:
        return ["duration_ms must be a positive integer."]
    shots = plan.get("shots")
    if not isinstance(shots, list) or not shots:
        return ["shots must be a non-empty array."]

    errors = []
    ids = set()
    cursor = 0
    for index, shot in enumerate(shots, 1):
        label = f"shot {index}"
        if not isinstance(shot, dict):
            errors.append(f"{label}: must be an object.")
            continue
        for key in ("id", "beat", "visual", "camera"):
            if not isinstance(shot.get(key), str) or not shot[key].strip():
                errors.append(f"{label}: {key} must be non-empty text.")
        shot_id = shot.get("id")
        if isinstance(shot_id, str) and shot_id.strip():
            if shot_id in ids:
                errors.append(f"{label}: duplicate id {shot_id!r}.")
            ids.add(shot_id)
        start, end = shot.get("start_ms"), shot.get("end_ms")
        if type(start) is not int or type(end) is not int or not 0 <= start < end <= duration:
            errors.append(f"{label}: require integer times 0 <= start_ms < end_ms <= duration_ms.")
            continue
        if start != cursor:
            reason = "gap" if start > cursor else "overlap"
            errors.append(f"{label}: {reason}: expected start_ms {cursor}, got {start}.")
        cursor = end
    if cursor != duration:
        errors.append(f"Last shot ends at {cursor} ms; expected {duration} ms.")
    if not isinstance(shots[0], dict) or shots[0].get("beat") != "hook":
        errors.append("The first shot must have beat 'hook'.")
    if not any(isinstance(shot, dict) and shot.get("beat") == "payoff" for shot in shots):
        errors.append("Include at least one shot with beat 'payoff'.")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        parser.exit(2, f"Cannot read plan: {exc}\n")
    errors = validate(plan)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"PASS: {len(plan['shots'])} shots cover {plan['duration_ms']} ms. Structure only.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
