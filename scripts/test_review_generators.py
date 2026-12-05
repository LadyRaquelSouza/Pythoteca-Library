import unittest
import time
import tracemalloc
from dataclasses import asdict
from review_generators import (Conversion, DIRECTIONS, DirectionEvidence, Mode, Profile, Result,
                               evidence_weights, numeral, pattern, present, select, select_diverse, verify)


def reference(value, base):
    return format(value, {2: "b", 10: "d", 16: "X"}[base])


class GeneratorTests(unittest.TestCase):
    def test_exhaustive_eight_bits(self):
        identities = set()
        for a, b in DIRECTIONS:
            for n in range(256):
                c = Conversion(a, b, n)
                self.assertEqual(numeral(n, a), reference(n, a))
                self.assertEqual(numeral(n, b), reference(n, b))
                self.assertEqual(verify(c, reference(n, b)), Result.CORRECT)
                self.assertEqual(verify(c, reference((n + 1) % 256, b)), Result.WRONG)
                self.assertEqual(Conversion.from_identity(c.identity), c)
                self.assertNotIn(c.identity, identities)
                identities.add(c.identity)
        self.assertEqual(len(identities), 1536)

    def test_boundaries(self):
        for n in (0, 1, 4, 5, 7, 8, 15, 16, 31, 32, 127, 128, 255, 256,
                  4095, 4096, 32767, 32768, 65535):
            for a, b in DIRECTIONS:
                c = Conversion(a, b, n)
                self.assertEqual(verify(c, reference(n, b)), Result.CORRECT)
                self.assertEqual(numeral(n, a), reference(n, a))

    def test_width(self):
        c = Conversion(10, 2, 5, 0, 8)
        self.assertEqual(verify(c, "101"), Result.INVALID)
        self.assertEqual(verify(c, "00000101"), Result.CORRECT)
        self.assertEqual(verify(c, "00000110"), Result.WRONG)
        self.assertEqual(verify(Conversion(16, 2, 0, 2, 8), "00000000"), Result.CORRECT)
        self.assertEqual(present(Conversion(2, 10, 5, 8)).prompt.split()[1], "00000101")
        self.assertEqual(len(list(Profile(8, ((10, 2),), 0, 4).instances())), 16)

    def test_invalid_parameters(self):
        for params in ((True, 10, 0), (2, 2, 0), (8, 10, 0), (2, 10, True),
                       (2, 10, -1), (2, 10, 65536), (10, 2, 256, 0, 8),
                       (10, 2, 1, 1, 0), (2, 16, 1, 3, 0)):
            with self.subTest(params=params), self.assertRaises(ValueError):
                Conversion(*params)
        for params in ((True,), (5,), (4, ((2, 10), (2, 10))),
                       (4, ((True, 10),)), (4, ((2, 10),), 0, 2)):
            with self.subTest(params=params), self.assertRaises(ValueError):
                Profile(*params)

    def test_input(self):
        c = Conversion(10, 16, 255)
        for answer in ("ff", " FF ", "000ff"):
            self.assertEqual(verify(c, answer), Result.CORRECT)
        for answer in ("", " ", "+FF", "-FF", "0xFF", "F F", "FF\n",
                       "\tFF", "ＦＦ", "FG", "F.F", "0" * 65, 255, None):
            self.assertEqual(verify(c, answer), Result.INVALID)
        self.assertEqual(verify(c, "10000"), Result.WRONG)
        self.assertEqual(verify(Conversion(10, 2, 5), "000101"), Result.CORRECT)
        self.assertEqual(verify(Conversion(10, 2, 5), "102"), Result.INVALID)
        self.assertEqual(verify(Conversion(2, 10, 5), "0005"), Result.CORRECT)

    def test_identity_and_public_result(self):
        c = Conversion(10, 2, 5)
        self.assertNotEqual(c.identity, Conversion(10, 2, 5, 0, 8).identity)
        self.assertNotEqual(c.identity, Conversion(2, 10, 5).identity)
        for identity in (c.identity.replace(":1:", ":2:", 1), c.identity + ":0",
                         c.identity.replace(":5:", ":05:"), "x", "g:base-conversion:1:10:2:５:0:0"):
            with self.assertRaises(ValueError):
                Conversion.from_identity(identity)
        self.assertEqual(set(asdict(present(c))), {"identity", "prompt"})
        self.assertNotIn("101", present(c).prompt)
        self.assertEqual(verify(c, "100").value, "INCORRETA")
        self.assertEqual(verify(c, "2").value, "INVALIDA")

    def test_selection(self):
        profiles = (Profile(4), Profile(8))
        s = select(profiles, count=50, seed=137)
        self.assertEqual(s, select(profiles, count=50, seed=137))
        self.assertEqual(s.eligible, 512)
        self.assertFalse(s.exhausted)
        ids = {q.identity for q in s.questions}
        self.assertEqual(len(ids), 50)
        new = select(profiles, count=50, seed=137, correct=frozenset(ids))
        self.assertFalse(ids.intersection(q.identity for q in new.questions))
        self.assertEqual(new.eligible, 462)
        self.assertEqual(select(profiles, count=50, seed=137, presented=frozenset(ids)).eligible, 462)

    def test_retry_and_exhaustion(self):
        p = (Profile(4, ((10, 2),)),)
        all_ids = frozenset(i.identity for i in p[0].instances())
        one = Conversion(10, 2, 1).identity
        two = Conversion(10, 2, 2).identity
        s = select(p, count=50, seed=3)
        self.assertEqual(s.eligible, 16)
        self.assertTrue(s.exhausted)
        self.assertEqual(len(s.questions), 16)
        empty = select(p, count=1, seed=3, correct=all_ids)
        self.assertTrue(empty.exhausted)
        self.assertEqual(empty.questions, ())
        retry = select(p, count=5, seed=3, correct=frozenset({one}),
                       wrong=frozenset({one, two}), mode=Mode.RETRY)
        self.assertEqual(tuple(q.identity for q in retry.questions), (two,))
        self.assertTrue(retry.exhausted)
        self.assertEqual(select(p, count=1, seed=3, correct=all_ids, mode=Mode.ROUND).eligible, 16)
        for kwargs in ({"count": True, "seed": 1}, {"count": 1, "seed": 1, "mode": "nova rodada"},
                       {"count": 1, "seed": 1, "correct": frozenset({"bad"})}):
            with self.assertRaises(ValueError):
                select(p, **kwargs)


class ExpandedGeneratorTests(unittest.TestCase):
    def test_all_eight_bit_width_combinations(self):
        # Independent allowed-width lists, and standard formatting as oracle.
        widths = {2: (0, 4, 8, 12, 16), 10: (0,), 16: (0, 1, 2, 3, 4)}
        count = 0
        identities = set()
        for a, b in DIRECTIONS:
            for wa in widths[a]:
                for wb in widths[b]:
                    for n in range(256):
                        valid = (not wa or n < a ** wa) and (not wb or n < b ** wb)
                        if not valid:
                            with self.assertRaises(ValueError):
                                Conversion(a, b, n, wa, wb)
                            continue
                        c = Conversion(a, b, n, wa, wb)
                        question = present(c)
                        source = reference(n, a).zfill(wa)
                        answer = reference(n, b).zfill(wb)
                        self.assertEqual(question.prompt.split()[1], source)
                        self.assertEqual(verify(c, answer), Result.CORRECT)
                        if wb:
                            self.assertEqual(verify(c, "0" + answer), Result.INVALID)
                        self.assertNotIn(c.identity, identities)
                        self.assertEqual(Conversion.from_identity(c.identity), c)
                        identities.add(c.identity)
                        count += 1
        self.assertEqual(count, 12640)

    def test_patterns(self):
        for value, expected in ((0, "zero"), (1, "power"), (16, "power"),
                                (15, "neighbor"), (17, "neighbor"), (10, "alternating"),
                                (21, "alternating"), (18, "internal-zero"), (6, "other")):
            self.assertEqual(pattern(Conversion(10, 2, value)), expected)

    def test_balanced_directions(self):
        profiles = (Profile(8, DIRECTIONS),)
        for seed in range(8):
            selection = select_diverse(profiles, count=18, seed=seed)
            self.assertEqual(selection, select_diverse(profiles, count=18, seed=seed))
            self.assertEqual(selection.eligible, 1536)
            instances = [Conversion.from_identity(q.identity) for q in selection.questions]
            self.assertEqual(len({i.identity for i in instances}), 18)
            self.assertEqual({(a, b): sum((i.origin, i.destination) == (a, b) for i in instances)
                              for a, b in DIRECTIONS}, dict.fromkeys(DIRECTIONS, 3))
            self.assertEqual(len({pattern(i) for i in instances}), 6)

    def test_filters_and_exhaustion_match_uniform(self):
        profiles = (Profile(4), Profile(8, ((10, 2),)), Profile(4))
        correct = frozenset({Conversion(10, 2, 5).identity})
        wrong = frozenset({Conversion(2, 10, 1).identity, Conversion(10, 2, 5).identity})
        presented = frozenset({Conversion(10, 2, 3).identity})
        for mode, expected in ((Mode.NEW, 269), (Mode.RETRY, 1), (Mode.ROUND, 272)):
            kwargs = dict(count=50, seed=2, correct=correct, wrong=wrong, presented=presented, mode=mode)
            diverse = select_diverse(profiles, **kwargs)
            uniform = select(profiles, **kwargs)
            self.assertEqual(diverse.eligible, expected)
            self.assertEqual((diverse.eligible, diverse.exhausted, len(diverse.questions)),
                             (uniform.eligible, uniform.exhausted, len(uniform.questions)))
            ids = {q.identity for q in diverse.questions}
            self.assertEqual(len(ids), len(diverse.questions))
            if mode is Mode.NEW:
                self.assertFalse(ids & (correct | presented | wrong))
            elif mode is Mode.RETRY:
                self.assertEqual(ids, wrong - correct)
        empty = select_diverse((Profile(4),), count=2, seed=1, mode=Mode.RETRY)
        self.assertTrue(empty.exhausted)
        self.assertEqual(empty.questions, ())

    def test_full_sixteen_bit_profile(self):
        start = time.perf_counter()
        result = select_diverse((Profile(16, DIRECTIONS),), count=50, seed=1)
        elapsed = time.perf_counter() - start
        tracemalloc.start()
        try:
            measured = select_diverse((Profile(16, DIRECTIONS),), count=50, seed=1)
            _, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()
        self.assertEqual(result, measured)
        print(f"GENERATOR_PROFILE_METRICS candidates={result.eligible} seconds={elapsed:.6f} traced_peak_bytes={peak}", flush=True)
        self.assertEqual(result.eligible, 393216)
        self.assertEqual(len({q.identity for q in result.questions}), 50)
        self.assertFalse(result.exhausted)


class EvidenceTests(unittest.TestCase):
    def test_weights(self):
        for correct, wrong, weight in ((0, 0, 1), (0, 2, 1), (3, 0, 1),
                                       (2, 1, 1), (2, 2, 2), (0, 3, 3)):
            self.assertEqual(evidence_weights((DirectionEvidence(2, 10, correct, wrong),)),
                             {(2, 10): weight})
        for params in ((2, 2, 0, 3), (2, 10, -1, 0), (2, 10, True, 3),
                       (2, 10, 393217, 0)):
            with self.assertRaises(ValueError):
                DirectionEvidence(*params)
        e = DirectionEvidence(2, 10, 0, 3)
        for invalid in ((e, e), (object(),), [e]):
            with self.assertRaises(ValueError):
                evidence_weights(invalid)

    def test_neutral_evidence(self):
        profiles = (Profile(8, DIRECTIONS),)
        kwargs = dict(count=18, seed=17)
        self.assertEqual(select_diverse(profiles, **kwargs),
                         select_diverse(profiles, **kwargs,
                                        evidence=(DirectionEvidence(2, 10, 0, 2),)))

    def test_weighted_selection(self):
        profiles = (Profile(8),)
        evidence = (DirectionEvidence(2, 10, 0, 12), DirectionEvidence(10, 2, 12, 0))
        aggregate = {(2, 10): 0, (10, 2): 0}
        for seed in range(64):
            kwargs = dict(count=12, seed=seed, evidence=evidence)
            result = select_diverse(profiles, **kwargs)
            self.assertEqual(result, select_diverse(profiles, **kwargs))
            self.assertEqual(result.eligible, 512)
            instances = [Conversion.from_identity(q.identity) for q in result.questions]
            self.assertEqual(len(set(i.identity for i in instances)), 12)
            counts = {d: sum((i.origin, i.destination) == d for i in instances)
                      for d in aggregate}
            self.assertLessEqual(abs(counts[(2, 10)] - counts[(10, 2)]), 2)
            self.assertEqual({(i.origin, i.destination) for i in instances[:2]}, set(aggregate))
            for d in aggregate:
                aggregate[d] += counts[d]
        self.assertGreater(aggregate[(2, 10)], aggregate[(10, 2)])

    def test_weighted_history_and_absent_direction(self):
        profiles = (Profile(4, ((10, 2),)),)
        correct = frozenset(i.identity for i in profiles[0].instances() if i.value != 3)
        evidence = (DirectionEvidence(2, 10, 0, 50), DirectionEvidence(10, 2, 0, 5))
        result = select_diverse(profiles, count=5, seed=0, correct=correct, evidence=evidence)
        self.assertEqual(result.eligible, 1)
        self.assertTrue(result.exhausted)
        self.assertEqual(result.questions[0].identity, Conversion(10, 2, 3).identity)
        empty = select_diverse(profiles, count=5, seed=0, mode=Mode.RETRY, evidence=evidence)
        self.assertEqual(empty.questions, ())


if __name__ == "__main__":
    unittest.main()
