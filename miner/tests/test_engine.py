import unittest
from threading import Event
from miner.engine import run, Stats
from reference.supply import INITIAL


class MinerTests(unittest.TestCase):
    def test_pre_cancel(self):
        stop = Event()
        stop.set()
        s = run(stop, seconds=1)
        self.assertEqual((s.hashes, s.blocks, s.issued_units, s.reason), (0, 0, 0, "stopped"))

    def test_real_work(self):
        reports = []
        s = run(Event(), mode="turbo", seconds=5, max_blocks=1, report=reports.append)
        self.assertEqual(s.blocks, 1)
        self.assertEqual(s.issued_units, INITIAL)
        self.assertGreater(s.hashes, 0)
        self.assertGreater(s.hashrate, 0)
        self.assertEqual(s.reason, "block limit")
        self.assertEqual(reports[-1], s)

    def test_invalid_settings(self):
        for settings in ({"mode": "invalid"}, {"seconds": 0}, {"seconds": 301}, {"max_blocks": True}, {"max_blocks": 101}):
            with self.assertRaises(ValueError):
                run(Event(), **settings)

    def test_rate(self):
        self.assertEqual(Stats(100, 2, 0, 0).hashrate, 50)
        self.assertEqual(Stats(0, 0, 0, 0).hashrate, 0)
