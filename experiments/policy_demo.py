"""Offline validation of fictional dashboard proposals; no action execution."""
from dataclasses import asdict, dataclass
import json


@dataclass(frozen=True)
class Decision:
    accepted: bool
    reason: str


def validate(proposal: object) -> Decision:
    """Check a proposal against an explicit toy policy. Fail closed."""
    if type(proposal) is not dict or type(proposal.get("operation")) is not str:
        return Decision(False, "invalid_structure")

    operation = proposal["operation"]
    if operation == "view_widget":
        if set(proposal) != {"operation", "widget"}:
            return Decision(False, "invalid_fields")
        widget = proposal["widget"]
        if type(widget) is not str or widget not in ("overview", "status"):
            return Decision(False, "unknown_widget")
        return Decision(True, "policy_match")

    if operation == "set_demo_brightness":
        if set(proposal) != {"operation", "value"}:
            return Decision(False, "invalid_fields")
        value = proposal["value"]
        # bool is a subclass of int, so require an exact int type.
        if type(value) is not int or not 0 <= value <= 100:
            return Decision(False, "invalid_brightness")
        return Decision(True, "policy_match")

    return Decision(False, "unsupported_operation")


def main() -> None:
    cases = [
        {"operation": "view_widget", "widget": "overview"},
        {"operation": "set_demo_brightness", "value": 40},
        {"operation": "set_demo_brightness", "value": 120},
        {"operation": "view_widget", "widget": "unknown"},
        {"operation": "unrecognized"},
    ]
    for proposal in cases:
        print(json.dumps({"proposal": proposal, "decision": asdict(validate(proposal))}))


if __name__ == "__main__":
    main()
