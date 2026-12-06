"""Synthetic editorial coverage simulation. No grading, user data or runtime contract."""
from dataclasses import dataclass
from enum import Enum

VERSION = "numeric-pilot-0.2"
POLICY = "synthetic-coverage-0.1"


@dataclass(frozen=True)
class Slot:
    key: str
    focus: str
    method: str
    required: bool = True


SLOTS = (
    Slot("N01", "simbolos", "recognize-and-justify"),
    Slot("N02", "pesos", "weighted-sum"),
    Slot("N03", "selecao", "accepted-rejected-weights"),
    Slot("N04", "divisoes", "quotients-and-remainders"),
    Slot("N05", "largura", "fixed-width"),
    Slot("N06", "largura", "minimum-width-boundary"),
    Slot("N07", "conferencia", "detect-and-correct"),
    Slot("N08", "largura", "value-versus-length"),
    Slot("N09", "transferencia", "address-capacity", False),
)


class Verdict(Enum):
    CORRECT = "correct"
    PARTIAL = "partial"
    INCORRECT = "incorrect"
    PENDING = "pending"
    TECHNICAL = "technical"
    INCONCLUSIVE = "inconclusive"
    EXPERIMENTAL = "experimental"


FINAL = frozenset((Verdict.CORRECT, Verdict.PARTIAL, Verdict.INCORRECT))


def instance(form, slot):
    if form not in ("A", "B") or slot not in SLOTS:
        raise ValueError("Unknown synthetic form or slot")
    return f"{VERSION}:{form}:{slot.key}"


@dataclass(frozen=True)
class Choice:
    slot: Slot
    identity: str
    blocked: str | None


@dataclass(frozen=True)
class Plan:
    form: str
    choices: tuple[Choice, ...]


def select(form, *, exposed=(), unavailable=()):
    """Fixed forms; no recycling, no method substitution, no random mixing."""
    if form not in ("A", "B"):
        raise ValueError("Unknown synthetic form")
    exposed, unavailable = frozenset(exposed), frozenset(unavailable)
    known = {instance(f, s) for f in ("A", "B") for s in SLOTS}
    if not exposed <= known or not unavailable <= {s.key for s in SLOTS}:
        raise ValueError("Unknown fixture identity or slot")
    choices = []
    for slot in SLOTS:
        identity = instance(form, slot)
        blocked = ("exposed" if identity in exposed else
                   "evaluator-unavailable" if slot.key in unavailable else None)
        choices.append(Choice(slot, identity, blocked))
    return Plan(form, tuple(choices))


@dataclass(frozen=True)
class Observation:
    identity: str
    verdict: Verdict
    assisted: bool = False

    def __post_init__(self):
        if not isinstance(self.verdict, Verdict) or type(self.assisted) is not bool:
            raise ValueError("Invalid synthetic observation")


@dataclass(frozen=True)
class Finding:
    choice: Choice
    state: str
    verdict: Verdict | None = None
    assisted: bool = False

    @property
    def autonomous(self):
        return self.state == "observed"


@dataclass(frozen=True)
class Report:
    form: str
    findings: tuple[Finding, ...]
    version: str = VERSION
    policy: str = POLICY

    @property
    def core(self):
        return tuple(f for f in self.findings if f.choice.slot.required)

    @property
    def core_covered(self):
        return all(f.autonomous for f in self.core)

    @property
    def core_all_correct(self):
        # A statement about the fixture only, never a domain certificate.
        return self.core_covered and all(f.verdict is Verdict.CORRECT for f in self.core)


def summarize(plan, observations=()):
    # Only accept the fixed, ordered fixture and valid blocked reasons.
    if tuple(c.slot for c in plan.choices) != SLOTS or any(
        c.identity != instance(plan.form, c.slot) or c.blocked not in
        (None, "exposed", "evaluator-unavailable") for c in plan.choices
    ):
        raise ValueError("Invalid synthetic plan")
    eligible = {c.identity for c in plan.choices if c.blocked is None}
    indexed = {}
    for obs in observations:
        if obs.identity not in eligible or obs.identity in indexed:
            raise ValueError("Unknown, blocked or duplicate observation")
        indexed[obs.identity] = obs
    findings = []
    for c in plan.choices:
        obs = indexed.get(c.identity)
        if c.blocked:
            findings.append(Finding(c, c.blocked))
        elif obs is None:
            findings.append(Finding(c, "pending"))
        elif obs.verdict not in FINAL:
            findings.append(Finding(c, obs.verdict.value, obs.verdict, obs.assisted))
        else:
            findings.append(Finding(c, "formative" if obs.assisted else "observed",
                                    obs.verdict, obs.assisted))
    return Report(plan.form, tuple(findings))


@dataclass(frozen=True)
class Comparison:
    comparable: tuple[str, ...]
    unavailable: tuple[str, ...]
    changed: tuple[str, ...]
    review_suggested: tuple[str, ...]


def compare(previous, recent):
    """Compare equivalent fixture positions; retain both immutable reports."""
    if (previous.version, previous.policy) != (VERSION, POLICY) or (
        recent.version, recent.policy) != (VERSION, POLICY
    ) or previous.form == recent.form or {previous.form, recent.form} != {"A", "B"}:
        raise ValueError("Incompatible or repeated form")
    for report in (previous, recent):
        if tuple(f.choice.slot for f in report.findings) != SLOTS or any(
            f.choice.identity != instance(report.form, f.choice.slot)
            for f in report.findings
        ):
            raise ValueError("Incompatible slot map")
    comparable, unavailable, changed, review = [], [], [], []
    for old, new in zip(previous.findings, recent.findings):
        key = old.choice.slot.key
        if not (old.autonomous and new.autonomous):
            unavailable.append(key)
            continue
        comparable.append(key)
        if old.verdict != new.verdict:
            changed.append(key)
        if new.verdict in (Verdict.PARTIAL, Verdict.INCORRECT):
            review.append(key)
    return Comparison(tuple(comparable), tuple(unavailable), tuple(changed), tuple(review))
