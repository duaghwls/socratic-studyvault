"""Assess demonstrated understanding independently of StudyVault choice rounds."""

from datetime import date

KINDS = {"recall", "application", "teachback", "edge"}
FIELDS = {"event_id", "vault_id", "date", "concept_id", "case", "kind", "score",
          "support", "cold", "review", "evidence"}
REVIEW_DAYS = (1, 1, 2, 4, 7, 14)


def validate_event(event, state):
    if not isinstance(event, dict) or set(event) != FIELDS:
        raise ValueError("A coaching observation must contain all documented fields")
    for key in ("event_id", "case", "concept_id", "date", "evidence", "kind", "support"):
        if not isinstance(event[key], str) or not event[key].strip():
            raise ValueError(f"Invalid observation field: {key}")
    if event["vault_id"] != state["vault_id"] or event["concept_id"] not in state["concepts"]:
        raise ValueError("Observation belongs to a different vault or an unknown concept")
    if date.fromisoformat(event["date"]).isoformat() != event["date"]:
        raise ValueError("Observation date must use YYYY-MM-DD")
    if event["kind"] not in KINDS or event["support"] not in {"none", "hint", "shown"}:
        raise ValueError("Unknown task kind or support")
    score = event["score"]
    if type(score) is not int or not 0 <= score <= 5:
        raise ValueError("Score must be an integer from zero to five")
    if type(event["cold"]) is not bool or type(event["review"]) is not bool:
        raise ValueError("cold and review must be JSON booleans")
    if event["support"] != "none" and (score > 3 or event["cold"]):
        raise ValueError("Assisted work cannot demonstrate independence or cold recall")
    if event["review"] and not event["cold"]:
        raise ValueError("Only an uncued check can be recorded as a retention review")
    if score == 5 and event["kind"] not in {"teachback", "edge"}:
        raise ValueError("Level-five evidence requires a teach-back or edge case")


def validate_observations(state):
    observations = state.get("observations", [])
    if not isinstance(observations, list):
        raise ValueError("observations must be an array")
    seen = set()
    for event in observations:
        validate_event(event, state)
        if event["event_id"] in seen:
            raise ValueError("Duplicate coaching event ID")
        seen.add(event["event_id"])


def empty_checks():
    return [{"cases": set(), "cold": set(), "teachback": set(), "edge": set()} for _ in range(6)]


def demonstrates(checks, event, threshold):
    row = checks[threshold]
    case = event["case"]
    row["cases"].add(case)
    if event["cold"]:
        row["cold"].add(case)
    if threshold == 5:
        row[event["kind"]].add(case)
        if not row["teachback"] or not row["edge"] or len(row["teachback"] | row["edge"]) < 2:
            return False
    return bool(row["cold"]) and len(row["cases"]) >= 2


def concept_mastery(events):
    level = None
    checks = empty_checks()
    latest = None
    due = None
    for event in sorted(events, key=lambda item: item["date"]):
        score = event["score"]
        latest = event
        if event["support"] == "shown":
            continue
        if level is not None and event["review"] and score < level:
            level = score
            checks = empty_checks()
        if score == 0 and level is None:
            level = 0
        for threshold in range(1, score + 1):
            if demonstrates(checks, event, threshold):
                level = max(level or 0, threshold)
        # Delayed review should come sooner after a weak or assisted performance.
        interval = REVIEW_DAYS[min(score, level or 0)]
        ordinal = date.fromisoformat(event["date"]).toordinal() + interval
        due = date.fromordinal(min(date.max.toordinal(), ordinal)).isoformat()

    return {"level": level, "pending": level is None and due is not None,
            "observations": len(events), "next_review": due,
            "latest_evidence": latest["evidence"] if latest else None}


def summarize_mastery(state):
    by_concept = {key: [] for key in state["concepts"]}
    for event in state.get("observations", []):
        by_concept[event["concept_id"]].append(event)
    return {key: concept_mastery(events) for key, events in by_concept.items()}
