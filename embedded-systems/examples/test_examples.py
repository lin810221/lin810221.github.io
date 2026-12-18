from unittest import TestCase

from logger import Debouncer, Logger
from run_logger import replay


class DebounceTests(TestCase):
    def test_bouncing_press_is_confirmed_on_exact_threshold_once(self):
        button = Debouncer(20)
        inputs = [(3, True), (6, False), (9, True), (28, True), (29, True), (40, True)]
        self.assertEqual([t for t, raw in inputs if button.update(t, raw)], [29])

    def test_release_rearms_next_press(self):
        button = Debouncer(20)
        inputs = [(0, True), (20, True), (40, False), (60, False), (80, True), (100, True)]
        self.assertEqual([t for t, raw in inputs if button.update(t, raw)], [20, 100])


class LoggerTests(TestCase):
    def test_elapsed_deadlines_are_counted_not_filled_with_fake_samples(self):
        logger = Logger()
        records = [logger.step(t, False, 123, True) for t in (100, 200, 550, 599, 600)]
        self.assertIsNone(records[3])
        self.assertEqual([(r.seq, r.time_ms, r.skipped) for r in records if r],
                         [(1, 100, 0), (2, 200, 0), (5, 550, 2), (6, 600, 2)])

    def test_overflow_retains_pending_press_and_preserves_fifo(self):
        logger = Logger(capacity=1)
        logger.step(100, False, 500, False)
        logger.step(105, True, 501, False)
        logger.step(125, True, 502, False)
        self.assertEqual(logger.step(200, True, 900, True).seq, 1)
        row = logger.step(300, True, 600, True)
        self.assertEqual((row.seq, row.adc, row.marked, row.dropped), (3, 600, 1, 1))
        self.assertEqual(logger.step(400, True, 601, True).marked, 0)

    def test_input_bounds(self):
        with self.assertRaises(ValueError):
            Logger(capacity=0)
        logger = Logger()
        logger.step(100, False, 4095, True)
        for now, code in [(99, 0), (101, 4096), (101, -1)]:
            with self.assertRaises(ValueError):
                logger.step(now, False, code, True)

    def test_project_replay_accounts_for_both_kinds_of_gap(self):
        records = list(replay())
        self.assertEqual([r.seq for r in records], [1, 2, 3, 4, 5, 6, 9, 10, 12, 13, 14, 15])
        self.assertEqual([r.seq for r in records if r.marked], [1])
        self.assertEqual((records[-1].skipped, records[-1].dropped), (1, 2))
