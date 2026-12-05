"""Editorial prototype only: trusted local code, no catalog execution or persistence."""
from dataclasses import dataclass
from enum import Enum
import random

BASES = (2, 10, 16)
DIRECTIONS = tuple((a, b) for a in BASES for b in BASES if a != b)
WIDTHS = {2: (0, 4, 8, 12, 16), 10: (0,), 16: (0, 1, 2, 3, 4)}
DIGITS = "0123456789ABCDEF"
MAX_VALUE = 65535
MAX_SESSION = 50
MAX_PROFILE = 6 * 65536


def numeral(value, base):
    if type(value) is not int or not 0 <= value <= MAX_VALUE or type(base) is not int or base not in BASES:
        raise ValueError("invalid numeral parameters")
    parts = []
    while value:
        value, remainder = divmod(value, base)
        parts.append(DIGITS[remainder])
    return "".join(reversed(parts)) or "0"


@dataclass(frozen=True, slots=True)
class Conversion:
    origin: int
    destination: int
    value: int
    origin_width: int = 0
    destination_width: int = 0

    def __post_init__(self):
        params = (self.origin, self.destination, self.value, self.origin_width, self.destination_width)
        if any(type(p) is not int for p in params):
            raise ValueError("integer parameters required")
        if (self.origin, self.destination) not in DIRECTIONS or not 0 <= self.value <= MAX_VALUE:
            raise ValueError("invalid conversion")
        for base, width in ((self.origin, self.origin_width), (self.destination, self.destination_width)):
            if width not in WIDTHS[base] or (width and self.value >= base ** width):
                raise ValueError("invalid width")

    @property
    def identity(self):
        return f"g:base-conversion:1:{self.origin}:{self.destination}:{self.value}:{self.origin_width}:{self.destination_width}"

    @classmethod
    def from_identity(cls, identity):
        if type(identity) is not str or len(identity) > 80 or not identity.isascii():
            raise ValueError("invalid identity")
        parts = identity.split(":")
        if len(parts) != 8 or parts[:3] != ["g", "base-conversion", "1"]:
            raise ValueError("unknown family or revision")
        if any(not p.isdecimal() or len(p) > 5 or (len(p) > 1 and p[0] == "0") for p in parts[3:]):
            raise ValueError("noncanonical parameters")
        result = cls(*(int(p) for p in parts[3:]))
        if result.identity != identity:
            raise ValueError("noncanonical identity")
        return result


@dataclass(frozen=True, slots=True)
class Question:
    identity: str
    prompt: str


class Result(str, Enum):
    INVALID = "INVALIDA"
    WRONG = "INCORRETA"
    CORRECT = "CORRETA"


def present(instance):
    if type(instance) is not Conversion:
        raise TypeError("conversion required")
    source = numeral(instance.value, instance.origin).zfill(instance.origin_width)
    width = (f" Use exatamente {instance.destination_width} algarismos."
             if instance.destination_width else " Zeros iniciais são permitidos.")
    return Question(instance.identity, f"Converta {source} da base {instance.origin} para a base {instance.destination}.{width}")


def verify(instance, answer):
    if type(instance) is not Conversion:
        raise TypeError("conversion required")
    if type(answer) is not str or len(answer) > 64 or not answer.isascii():
        return Result.INVALID
    answer = answer.strip(" ").upper()
    if not answer or any(ch not in DIGITS[:instance.destination] for ch in answer):
        return Result.INVALID
    if instance.destination_width and len(answer) != instance.destination_width:
        return Result.INVALID
    value = 0
    for digit in answer:
        value = value * instance.destination + DIGITS.index(digit)
        if value > MAX_VALUE:
            return Result.WRONG
    return Result.CORRECT if value == instance.value else Result.WRONG


@dataclass(frozen=True, slots=True)
class Profile:
    bits: int
    directions: tuple = ((2, 10), (10, 2))
    origin_width: int = 0
    destination_width: int = 0

    def __post_init__(self):
        if type(self.bits) is not int or self.bits not in (4, 8, 12, 16):
            raise ValueError("invalid bits")
        if type(self.directions) is not tuple or not 1 <= len(self.directions) <= 6:
            raise ValueError("invalid directions")
        if any(type(d) is not tuple or len(d) != 2 or any(type(b) is not int for b in d)
               or d not in DIRECTIONS for d in self.directions):
            raise ValueError("invalid direction")
        if len(set(self.directions)) != len(self.directions):
            raise ValueError("duplicate direction")
        for a, b in self.directions:
            Conversion(a, b, 0, self.origin_width, self.destination_width)

    def instances(self):
        for a, b in self.directions:
            end = min(2 ** self.bits,
                      a ** self.origin_width if self.origin_width else MAX_VALUE + 1,
                      b ** self.destination_width if self.destination_width else MAX_VALUE + 1)
            for value in range(end):
                yield Conversion(a, b, value, self.origin_width, self.destination_width)


class Mode(str, Enum):
    NEW = "inéditas"
    RETRY = "retomar erros"
    ROUND = "nova rodada"


@dataclass(frozen=True, slots=True)
class Selection:
    questions: tuple
    exhausted: bool
    eligible: int


def _validate_selection(profiles, count, seed, correct, presented, wrong, mode):
    if type(count) is not int or not 1 <= count <= MAX_SESSION or type(seed) is not int:
        raise ValueError("invalid selection parameters")
    if type(mode) is not Mode:
        raise ValueError("invalid mode")
    if type(profiles) is not tuple or not 1 <= len(profiles) <= 8 or any(type(p) is not Profile for p in profiles):
        raise ValueError("invalid profiles")
    for history in (correct, presented, wrong):
        if type(history) is not frozenset or len(history) > MAX_PROFILE:
            raise ValueError("invalid history")
        for identity in history:
            Conversion.from_identity(identity)


def _eligible_instances(profiles, correct, presented, wrong, mode):
    seen = set()
    for profile in profiles:
        for instance in profile.instances():
            identity = instance.identity
            if identity in seen:
                continue
            if len(seen) >= MAX_PROFILE:
                raise ValueError("profile union exceeds experimental limit")
            seen.add(identity)
            if mode is Mode.NEW and (identity in correct or identity in presented or identity in wrong):
                continue
            if mode is Mode.RETRY and (identity in correct or identity not in wrong):
                continue
            yield instance


def select(profiles, *, count, seed, correct=frozenset(), presented=frozenset(),
           wrong=frozenset(), mode=Mode.NEW):
    """Select without replacement. ROUND and RETRY require explicit caller choice."""
    _validate_selection(profiles, count, seed, correct, presented, wrong, mode)
    sample = []
    eligible = 0
    rng = random.Random(seed)
    for instance in _eligible_instances(profiles, correct, presented, wrong, mode):
        eligible += 1
        if len(sample) < count:
            sample.append(instance)
        else:
            j = rng.randrange(eligible)
            if j < count:
                sample[j] = instance
    rng.shuffle(sample)
    return Selection(tuple(present(i) for i in sample), eligible < count, eligible)


def pattern(instance):
    """Disjoint descriptive strata, not inferred difficulty or mastery."""
    n = instance.value
    if n == 0:
        return "zero"
    if n & (n - 1) == 0:
        return "power"
    if (n + 1) & n == 0 or (n > 1 and (n - 1) & (n - 2) == 0):
        return "neighbor"
    bits = numeral(n, 2)
    if len(bits) >= 4 and all(a != b for a, b in zip(bits, bits[1:])):
        return "alternating"
    if "0" in bits.strip("0"):
        return "internal-zero"
    return "other"



@dataclass(frozen=True, slots=True)
class DirectionEvidence:
    origin: int
    destination: int
    correct: int
    wrong: int

    def __post_init__(self):
        if any(type(v) is not int for v in
               (self.origin, self.destination, self.correct, self.wrong)):
            raise ValueError("integer evidence required")
        if (self.origin, self.destination) not in DIRECTIONS:
            raise ValueError("invalid evidence direction")
        if not 0 <= self.correct <= MAX_PROFILE or not 0 <= self.wrong <= MAX_PROFILE:
            raise ValueError("invalid evidence counts")


def evidence_weights(evidence):
    """A bounded experimental weight from confirmed, comparable attempts.

    No observations or fewer than three observations remain neutral.
    Errors never produce a mastery label. Caller owns provenance.
    """
    if type(evidence) is not tuple or len(evidence) > len(DIRECTIONS):
        raise ValueError("invalid evidence")
    weights = {}
    for item in evidence:
        if type(item) is not DirectionEvidence:
            raise ValueError("invalid evidence entry")
        key = (item.origin, item.destination)
        if key in weights:
            raise ValueError("duplicate evidence direction")
        total = item.correct + item.wrong
        weights[key] = 1 if total < 3 else 1 + (2 * item.wrong) // total
    return weights


def select_diverse(profiles, *, count, seed, correct=frozenset(), presented=frozenset(),
                   wrong=frozenset(), mode=Mode.NEW, evidence=()):
    """Balance directions, then patterns, among eligible instances.

    Each stratum holds a uniform reservoir of at most count instances.
    Optional directional evidence modestly weights ties in direction coverage.
    No learner deficit inference; no persistence or implicit new round.
    """
    _validate_selection(profiles, count, seed, correct, presented, wrong, mode)
    weights = evidence_weights(evidence)
    weighted = any(weight > 1 for weight in weights.values())
    rng = random.Random(seed)
    reservoirs = {}
    sizes = {}
    eligible = 0
    for instance in _eligible_instances(profiles, correct, presented, wrong, mode):
        eligible += 1
        key = ((instance.origin, instance.destination), pattern(instance))
        pool = reservoirs.setdefault(key, [])
        sizes[key] = sizes.get(key, 0) + 1
        if len(pool) < count:
            pool.append(instance)
        else:
            j = rng.randrange(sizes[key])
            if j < count:
                pool[j] = instance
    for pool in reservoirs.values():
        rng.shuffle(pool)
    directions = {}
    patterns = {}
    chosen = []
    while len(chosen) < count:
        available = [key for key, pool in reservoirs.items() if pool]
        if not available:
            break
        # First preserve direction coverage; then permit a bounded preference
        # for directions with more recorded errors. Never override eligibility.
        unseen = [key for key in available if not directions.get(key[0], 0)]
        if unseen:
            available = unseen
        least = min(directions.get(key[0], 0) for key in available)
        candidates = [key for key in available if directions.get(key[0], 0) <= least + (1 if weighted else 0)]
        best_pattern = min(patterns.get(key[1], 0) for key in candidates)
        options = sorted(key for key in candidates if patterns.get(key[1], 0) == best_pattern)
        # Choose directions before strata so more available patterns do not
        # silently amplify their weights.
        choices = sorted({key[0] for key in options})
        direction = rng.choices(choices, weights=[weights.get(d, 1) for d in choices], k=1)[0] if weighted else rng.choice(choices)
        key = rng.choice([key for key in options if key[0] == direction])
        chosen.append(reservoirs[key].pop())
        directions[key[0]] = directions.get(key[0], 0) + 1
        patterns[key[1]] = patterns.get(key[1], 0) + 1
    return Selection(tuple(present(i) for i in chosen), eligible < count, eligible)
