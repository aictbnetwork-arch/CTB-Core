import unittest
from dataclasses import replace
from hashlib import sha256
from devnet.core import Block, Chain, mine, GENESIS_PARENT, TARGET
from reference.supply import INITIAL

RECIPIENT = sha256(b"test recipient").digest()


class CoreTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.first = mine(Chain().template(RECIPIENT))
        chain = Chain()
        chain.append(cls.first)
        cls.second = mine(chain.template(RECIPIENT))

    def test_work_and_replay(self):
        chain = Chain.replay([self.first, self.second])
        self.assertEqual(len(chain.blocks), 2)
        self.assertEqual(chain.issued, 2 * INITIAL)
        self.assertEqual(self.first.previous, GENESIS_PARENT)
        self.assertLessEqual(int.from_bytes(self.first.digest(), "big"), TARGET)
        self.assertEqual(chain.tip, self.second.digest())

    def test_reject_unmined(self):
        candidate = Chain().template(RECIPIENT)
        while candidate.valid_work():
            candidate = replace(candidate, nonce=candidate.nonce + 1)
        chain = Chain()
        with self.assertRaisesRegex(ValueError, "proof of work"):
            chain.append(candidate)
        self.assertEqual(chain.issued, 0)

    def test_reject_excess_and_negative(self):
        chain = Chain()
        with self.assertRaisesRegex(ValueError, "subsidy"):
            chain.append(mine(replace(chain.template(RECIPIENT), reward=INITIAL + 1)))
        with self.assertRaises(ValueError):
            chain.append(replace(self.first, reward=-1))
        self.assertEqual(chain.blocks, ())

    def test_reject_duplicate_and_orphan(self):
        chain = Chain.replay([self.first])
        with self.assertRaisesRegex(ValueError, "position"):
            chain.append(self.first)
        with self.assertRaisesRegex(ValueError, "position"):
            Chain().append(self.second)

    def test_reject_malformed_and_unsupported(self):
        chain = Chain()
        for b in (replace(self.first, height=True), replace(self.first, recipient=b"bad"),
                  replace(self.first, nonce=1 << 64), replace(self.first, recipient=bytes(32)), {}):
            with self.assertRaises(ValueError):
                chain.append(b)
        self.assertEqual(chain.issued, 0)

    def test_header_commitment(self):
        b = self.first
        self.assertEqual(b.digest(), sha256(sha256(b.encode()).digest()).digest())
        self.assertNotEqual(b.digest(), replace(b, recipient=sha256(b"other").digest()).digest())
        self.assertNotEqual(b.digest(), replace(b, reward=b.reward + 1).digest())

    def test_budget(self):
        with self.assertRaises(ValueError):
            mine(self.first, max_attempts=0)


if __name__ == "__main__":
    unittest.main()
