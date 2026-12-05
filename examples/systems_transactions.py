"""An atomic reservation, replay and outbox example using SQLite."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import sqlite3
from tempfile import TemporaryDirectory
from pathlib import Path


SCHEMA = """
CREATE TABLE reservation (
  id INTEGER PRIMARY KEY,
  equipment TEXT NOT NULL,
  start INTEGER NOT NULL,
  end INTEGER NOT NULL CHECK (start < end),
  actor TEXT NOT NULL,
  request_key TEXT NOT NULL,
  UNIQUE (actor, request_key)
);
CREATE TABLE outbox (
  reservation_id INTEGER PRIMARY KEY REFERENCES reservation(id)
);
"""


def reserve(db, equipment, start, end, actor, key):
    if start >= end:
        raise ValueError("interval must have positive duration")

    with closing(sqlite3.connect(db, timeout=5)) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        with connection:
            # One writer at a time across connections to this SQLite database.
            connection.execute("BEGIN IMMEDIATE")
            previous = connection.execute(
                "SELECT id, equipment, start, end FROM reservation WHERE actor = ? AND request_key = ?",
                (actor, key),
            ).fetchone()
            if previous:
                reservation_id, old_equipment, old_start, old_end = previous
                if (equipment, start, end) != (old_equipment, old_start, old_end):
                    return "key_conflict", None
                return "confirmed", reservation_id

            overlap = connection.execute(
                "SELECT 1 FROM reservation WHERE equipment = ? AND start < ? AND ? < end",
                (equipment, end, start),
            ).fetchone()
            if overlap:
                return "unavailable", None

            reservation_id = connection.execute(
                "INSERT INTO reservation (equipment, start, end, actor, request_key) VALUES (?, ?, ?, ?, ?)",
                (equipment, start, end, actor, key),
            ).lastrowid
            connection.execute("INSERT INTO outbox VALUES (?)", (reservation_id,))
            return "confirmed", reservation_id


def check():
    with TemporaryDirectory() as directory:
        db = Path(directory) / "workshop.db"
        with closing(sqlite3.connect(db)) as connection:
            connection.executescript(SCHEMA)

        with ThreadPoolExecutor(max_workers=2) as pool:
            first = pool.submit(reserve, db, "bench", 7, 9, "alice", "request")
            second = pool.submit(reserve, db, "bench", 8, 10, "bob", "request")
            results = [first.result(), second.result()]

        assert sorted(result[0] for result in results) == ["confirmed", "unavailable"]
        winner = results.index(next(result for result in results if result[0] == "confirmed"))
        actor = ["alice", "bob"][winner]
        start = [7, 8][winner]
        assert reserve(db, "bench", start, start + 2, actor, "request") == results[winner]
        assert reserve(db, "bench", start, start + 3, actor, "request") == ("key_conflict", None)
        with closing(sqlite3.connect(db)) as connection:
            assert connection.execute("SELECT COUNT(*) FROM reservation").fetchone() == (1,)
            assert connection.execute("SELECT COUNT(*) FROM outbox").fetchone() == (1,)
    print("SQLite: overlapping writers, replay, key conflict and atomic outbox passed.")


if __name__ == "__main__":
    check()
