"""Illustrative decision examples. Times are UTC minutes relative to Monday midnight."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Attempt:
    actor: str = "substitute"
    job: str = "Labels"
    version: int = 3
    current_version: int = 3
    minute: int = 539
    ended_early: bool = False
    pending: bool = True

def accepts(a):
    return (a.actor == "substitute" and a.job == "Labels"
            and a.version == a.current_version and a.pending
            and 480 <= a.minute < 540 and not a.ended_early)

if __name__ == "__main__":
    for label, change, expected in [
        ("before start", dict(minute=479), False),
        ("start at 08:00", dict(minute=480), True),
        ("08:59", {}, True),
        ("09:00 cutoff", dict(minute=540), False),
        ("late submission", dict(minute=541), False),
        ("different job", dict(job="Packaging"), False),
        ("different reviewer", dict(actor="visitor"), False),
        ("superseded proof", dict(current_version=4), False),
        ("reviewed latest", dict(current_version=4, version=4), True),
        ("revoked", dict(ended_early=True), False),
        ("already approved", dict(pending=False), False),
    ]:
        result = accepts(replace(Attempt(), **change))
        if result != expected:
            raise AssertionError(label)
        print(label, "accept" if result else "decline")
