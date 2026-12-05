import random
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from threading import Barrier

import project_decision as decision
import project_exploitation as operations
import project_maintenance as ml
import project_reservation as app


class ReservationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "reservations.db"
        app.initialize(self.path)

    def test_boundaries_and_idempotence(self):
        state, reservation_id = app.reserve(self.path, "A", 0, 10, "same")
        self.assertEqual(state, "created")
        self.assertEqual(app.reserve(self.path, "A", 0, 10, "same"), ("replayed", reservation_id))
        self.assertEqual(app.reserve(self.path, "B", 0, 10, "same")[0], "key_conflict")
        self.assertEqual(app.reserve(self.path, "A", 10, 20, "other")[0], "created")
        self.assertEqual(app.reserve(self.path, "A", 15, 15, "empty")[0], "invalid")
        self.assertEqual(app.reserve(self.path, "A", 5, 15, "overlap")[0], "overlap")

    def test_concurrent_overlapping_writers(self):
        barrier = Barrier(2)

        def request(key):
            barrier.wait(timeout=5)
            return app.reserve(self.path, "B", 0, 10, key)[0]

        with ThreadPoolExecutor(max_workers=2) as executor:
            self.assertCountEqual(executor.map(request, ("left", "right")), ("created", "overlap"))
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(db.execute(
                "SELECT equipment, start_at, end_at FROM reservation"
            ).fetchall(), [("B", 0, 10)])


class OperationsTests(unittest.TestCase):
    def test_crash_after_delivery(self):
        with tempfile.TemporaryDirectory() as directory:
            source, sink = (Path(directory) / f"{name}.db" for name in ("source", "sink"))
            operations.initialize(source, sink)
            operations.open_job(source, "job1", "A")

            def interrupt():
                raise RuntimeError("simulated crash")

            with self.assertRaisesRegex(RuntimeError, "simulated crash"):
                operations.dispatch_once(source, sink, interrupt)
            self.assertTrue(operations.dispatch_once(source, sink))
            self.assertFalse(operations.dispatch_once(source, sink))
            with sqlite3.connect(sink) as db:
                self.assertEqual(db.execute("SELECT * FROM work_queue").fetchall(), [("job1", "A")])
        self.assertEqual(operations.good_fraction([(True, 10), (True, 20), (False, 5)], 15), 1 / 3)
        self.assertIsNone(operations.good_fraction([], 15))


class MaintenanceTests(unittest.TestCase):
    def test_fixed_fixture(self):
        train, validation, test = ml.split(ml.generate())
        self.assertEqual((len(train), len(validation), len(test)), (272, 96, 176))
        self.assertLess(max(row.week + 1 for row in train), min(row.week for row in validation))
        self.assertLess(max(row.week + 1 for row in validation), min(row.week for row in test))
        threshold = ml.select_threshold(validation)
        self.assertIn(threshold, (0.08, 0.12, 0.16, 0.22))
        result = ml.metrics(test, threshold)
        self.assertEqual(sum(result[key] for key in ("tp", "fp", "tn", "fn")), len(test))
        self.assertLessEqual(*ml.comparison_interval(test, threshold))

        initial = ml.fit_logistic(train, iterations=0)
        self.assertEqual(initial.probability(train[0]), 0.5)
        model = ml.fit_logistic(train)
        self.assertLess(model.intercept, 0)
        prediction = lambda row, cutoff: model.probability(row) >= cutoff
        learned_threshold = ml.select_threshold(validation, prediction)
        self.assertEqual(learned_threshold, 0.12)
        self.assertEqual(ml.metrics(test, learned_threshold, prediction)["cost"], 139)


class DecisionTests(unittest.TestCase):
    def test_global_optimum_abstention_and_blackout(self):
        jobs = [
            decision.Candidate("A", 0.6, 40, 0.9, (1, 2, 3)),
            decision.Candidate("B", 0.5, 40, 0.9, (1,)),
            decision.Candidate("C", 0.9, 90, 0.4, (2,)),
        ]
        self.assertEqual(decision.choose(jobs, {("A", 3)}), ((("A", 2), ("B", 1)), 25.0, ("C",)))
        self.assertEqual(decision.choose(jobs, {("A", 2), ("A", 3)})[1], 14)
        self.assertEqual(decision.choose([], set()), ((), 0, ()))


    def test_dynamic_program_against_oracle(self):
        rng = random.Random(74)
        for _ in range(100):
            jobs = [
                decision.Candidate(f"M{index}", rng.random(), rng.randrange(20), rng.random(),
                                   tuple(slot for slot in range(4) if rng.random() < 0.7))
                for index in range(rng.randrange(6))
            ]
            blocked = {(job.equipment, slot) for job in jobs for slot in job.slots if rng.random() < 0.2}
            outcome = decision.choose_dynamic(jobs, blocked)
            expected = decision.choose(jobs, blocked)
            with self.subTest(jobs=jobs, blocked=blocked):
                schedule, score, manual = outcome
                lookup = {job.equipment: job for job in jobs}
                self.assertAlmostEqual(score, expected[1])
                self.assertEqual(manual, expected[2])
                self.assertEqual(len({owner for owner, _ in schedule}), len(schedule))
                self.assertEqual(len({slot for _, slot in schedule}), len(schedule))
                self.assertAlmostEqual(score, sum(decision.utility(lookup[owner]) for owner, _ in schedule))
                for owner, slot in schedule:
                    self.assertNotIn((owner, slot), blocked)
                    self.assertNotIn(owner, manual)
                    self.assertIn(slot, lookup[owner].slots)

    def test_snapshot_rejection_replan_and_manual_fallback(self):
        with tempfile.TemporaryDirectory() as directory:
            source, sink = (Path(directory) / f"{name}.db" for name in ("source", "sink"))
            decision.initialize(source, sink)
            jobs = [decision.Candidate("A", 0.6, 40, 0.9, (1, 2)), decision.Candidate("B", 0.5, 40, 0.9, (1,))]

            self.assertEqual(decision.plan(source, "shadow", jobs)[1], (("A", 2), ("B", 1)))

            def reservation_between_read_and_commit():
                self.assertEqual(app.reserve(source, "A", 2, 3, "user-booking")[0], "created")

            stale = decision.plan(source, "trial", jobs, "active", reservation_between_read_and_commit)
            self.assertEqual(stale, ("stale", (("A", 1),), 14, ()))
            with closing(sqlite3.connect(source)) as db:
                self.assertEqual(db.execute("SELECT count(*) FROM maintenance").fetchone(), (0,))
                self.assertEqual(db.execute("SELECT count(*) FROM outbox").fetchone(), (0,))

            self.assertEqual(decision.plan(source, "accepted", jobs, "active")[0], "committed")
            self.assertEqual(app.reserve(source, "A", 1, 2, "blocked")[0], "overlap")
            self.assertTrue(operations.dispatch_once(source, sink))
            self.assertFalse(operations.dispatch_once(source, sink))

            self.assertEqual(decision.plan(source, "rollback", jobs, "manual"), ("manual", (), 0, ("A", "B")))
            with closing(sqlite3.connect(source)) as db:
                self.assertEqual(db.execute("SELECT count(*) FROM maintenance").fetchone(), (1,))
                self.assertEqual(db.execute("SELECT count(*) FROM outbox").fetchone(), (1,))
            with closing(sqlite3.connect(sink)) as db:
                self.assertEqual(db.execute("SELECT equipment FROM work_queue").fetchall(), [("A",)])


if __name__ == "__main__":
    unittest.main()
