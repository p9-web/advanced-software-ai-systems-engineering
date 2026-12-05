"""Exact finite-horizon scheduler for a single technician."""
import json
import sqlite3
from contextlib import closing
from dataclasses import dataclass
from functools import cache
from itertools import product

import project_exploitation
import project_reservation


@dataclass(frozen=True)
class Candidate:
    equipment: str
    risk: float
    loss: float
    confidence: float
    slots: tuple[int, ...]


def utility(job):
    # Illustrative model: intervention prevents 75% of the expected loss.
    return 0.75 * job.risk * job.loss - 4


def choose(jobs, blocked, min_confidence=0.6):
    if len({job.equipment for job in jobs}) != len(jobs):
        raise ValueError("equipment must be unique")
    eligible = [job for job in jobs if job.confidence >= min_confidence]
    manual = tuple(job.equipment for job in jobs if job.confidence < min_confidence)
    alternatives = [
        (None, *(slot for slot in sorted(set(job.slots)) if (job.equipment, slot) not in blocked))
        for job in eligible
    ]
    best_score = 0.0
    best_schedule = ()
    for allocation in product(*alternatives):
        assigned = [slot for slot in allocation if slot is not None]
        if len(set(assigned)) != len(assigned):
            continue
        score = sum(utility(job) for job, slot in zip(eligible, allocation) if slot is not None)
        if score > best_score:
            best_score = score
            best_schedule = tuple((job.equipment, slot) for job, slot in zip(eligible, allocation) if slot is not None)
    return best_schedule, best_score, manual


def choose_dynamic(jobs, blocked, min_confidence=0.6):
    """Dynamic programming over (next job, technician slots already used)."""
    ordered = sorted(jobs, key=lambda job: job.equipment)
    if len({job.equipment for job in ordered}) != len(ordered):
        raise ValueError("equipment must be unique")
    manual = tuple(job.equipment for job in ordered if job.confidence < min_confidence)
    eligible = [job for job in ordered if job.confidence >= min_confidence]

    @cache
    def best(index, occupied):
        if index == len(eligible):
            return 0.0, ()
        job = eligible[index]
        score, schedule = best(index + 1, occupied)
        for slot in sorted(set(job.slots)):
            if slot in occupied or (job.equipment, slot) in blocked:
                continue
            remaining, suffix = best(index + 1, occupied | {slot})
            proposed = utility(job) + remaining
            if proposed > score:
                score, schedule = proposed, ((job.equipment, slot), *suffix)
        return score, schedule

    score, schedule = best(0, frozenset())
    return schedule, score, manual


@dataclass(frozen=True)
class Calendar:
    reservations: tuple
    occupied: frozenset


def initialize(path, sink):
    project_reservation.initialize(path)
    project_exploitation.initialize(path, sink)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS maintenance (
                slot INTEGER PRIMARY KEY,
                equipment TEXT NOT NULL,
                plan_id TEXT NOT NULL,
                event_id TEXT UNIQUE NOT NULL REFERENCES job(id)
            )
        """)


def read_calendar(db):
    reservations = db.execute(
        "SELECT equipment, start_at, end_at FROM reservation ORDER BY id"
    ).fetchall()
    occupied = db.execute("SELECT slot FROM maintenance").fetchall()
    return Calendar(tuple(reservations), frozenset(row[0] for row in occupied))


def overlaps(calendar, equipment, slot):
    return slot in calendar.occupied or any(
        owner == equipment and start <= slot < end
        for owner, start, end in calendar.reservations
    )


def candidate(calendar, jobs):
    blocked = {
        (job.equipment, slot) for job in jobs for slot in job.slots
        if overlaps(calendar, job.equipment, slot)
    }
    return choose_dynamic(jobs, blocked)


def commit(path, plan_id, expected, schedule):
    """Publish source state and outbox rows in one transaction."""
    if not plan_id:
        raise ValueError("plan_id must not be empty")
    equivalent = sorted(schedule)
    with closing(project_exploitation.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        previous = db.execute(
            "SELECT equipment, slot FROM maintenance WHERE plan_id = ? ORDER BY equipment, slot",
            (plan_id,),
        ).fetchall()
        if previous:
            return "replayed" if equivalent == previous else "key_conflict"
        current = read_calendar(db)
        if current != expected:
            return "stale"
        equipment = {owner for owner, _ in schedule}
        slots = {slot for _, slot in schedule}
        if len(equipment) != len(schedule) or len(slots) != len(schedule):
            return "invalid"
        if any(type(slot) is not int or overlaps(current, owner, slot) for owner, slot in schedule):
            return "invalid"

        for owner, slot in schedule:
            event_id = json.dumps(("maintenance", plan_id, owner), ensure_ascii=False)
            db.execute("INSERT INTO job VALUES (?, ?)", (event_id, owner))
            db.execute("INSERT INTO outbox (event_id, equipment) VALUES (?, ?)", (event_id, owner))
            db.execute("INSERT INTO maintenance VALUES (?, ?, ?, ?)", (slot, owner, plan_id, event_id))
            db.execute(
                """INSERT INTO reservation (equipment, start_at, end_at, request_id)
                   VALUES (?, ?, ?, ?)""",
                (owner, slot, slot + 1, event_id),
            )
    return "committed"


def plan(path, plan_id, jobs, mode="shadow", before_commit=lambda: None):
    """A stale active proposal yields a fresh, unpublished candidate for review."""
    if mode not in {"shadow", "active", "manual"}:
        raise ValueError("unknown mode")
    if mode == "manual":
        return mode, (), 0.0, tuple(sorted(job.equipment for job in jobs))
    with closing(sqlite3.connect(path)) as db:
        db.execute("BEGIN")
        expected = read_calendar(db)
    schedule, score, review = candidate(expected, jobs)
    if mode == "shadow":
        return mode, schedule, score, review

    before_commit()
    status = commit(path, plan_id, expected, schedule)
    if status == "stale":
        with closing(sqlite3.connect(path)) as db:
            db.execute("BEGIN")
            current = read_calendar(db)
        return "stale", *candidate(current, jobs)
    return status, schedule, score, review


if __name__ == "__main__":
    jobs = [
        Candidate("A", 0.6, 40, 0.9, (1, 2)),
        Candidate("B", 0.5, 40, 0.9, (1,)),
        Candidate("C", 0.9, 90, 0.4, (2,)),
    ]
    print(choose(jobs, blocked={("A", 3)}))
