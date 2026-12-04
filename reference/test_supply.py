import unittest
from supply import UNIT, MAX_SUPPLY, PIONEER, POW_CAP, INITIAL, INTERVAL, subsidy, issued_after


class SupplyTests(unittest.TestCase):
    def test_allocations(self):
        self.assertEqual(PIONEER + POW_CAP, MAX_SUPPLY)

    def test_boundary(self):
        self.assertEqual(subsidy(0), INITIAL)
        self.assertEqual(subsidy(INTERVAL - 1), INITIAL)
        self.assertEqual(subsidy(INTERVAL), INITIAL // 2)
        self.assertEqual(issued_after(INTERVAL + 1), INTERVAL * INITIAL + INITIAL // 2)

    def test_limit(self):
        end = INTERVAL * INITIAL.bit_length()
        self.assertEqual(subsidy(end), 0)
        self.assertEqual(issued_after(end), issued_after(end + INTERVAL))
        self.assertLessEqual(issued_after(end), POW_CAP)
        self.assertLessEqual(PIONEER + issued_after(end), MAX_SUPPLY)

    def test_invalid(self):
        for value in (-1, 1.5, True, '1'):
            for function in (subsidy, issued_after):
                with self.assertRaises(ValueError):
                    function(value)

    def test_accounting(self):
        self.assertEqual(issued_after(0), 0)
        for block in (0, 1, INTERVAL - 1, INTERVAL, INTERVAL * 31):
            self.assertEqual(issued_after(block + 1) - issued_after(block), subsidy(block))


if __name__ == '__main__':
    unittest.main()
