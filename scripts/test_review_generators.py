import unittest
from dataclasses import asdict
from review_generators import (Conversion, DIRECTIONS, Mode, Profile, Result,
                               numeral, present, select, verify)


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


if __name__ == "__main__":
    unittest.main()
