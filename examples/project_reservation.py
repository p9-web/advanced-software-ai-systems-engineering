"""SQLite reference for half-open reservations and idempotent creation."""
import sqlite3
from contextlib import closing


def initialize(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS reservation (
                id INTEGER PRIMARY KEY,
                equipment TEXT NOT NULL,
                start_at INTEGER NOT NULL,
                end_at INTEGER NOT NULL CHECK (start_at < end_at),
                request_id TEXT UNIQUE NOT NULL
            );
            CREATE INDEX IF NOT EXISTS by_equipment_start
            ON reservation(equipment, start_at);
        """)


def reserve(path, equipment, start_at, end_at, request_id):
    if not equipment or not request_id or type(start_at) is not int or type(end_at) is not int:
        return "invalid", None
    if start_at >= end_at:
        return "invalid", None

    with closing(sqlite3.connect(path, timeout=5)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        previous = db.execute(
            "SELECT id, equipment, start_at, end_at FROM reservation WHERE request_id = ?",
            (request_id,),
        ).fetchone()
        if previous:
            if previous[1:] != (equipment, start_at, end_at):
                return "key_conflict", None
            return "replayed", previous[0]

        conflicts = db.execute(
            """SELECT 1 FROM reservation
               WHERE equipment = ? AND start_at < ? AND end_at > ? LIMIT 1""",
            (equipment, end_at, start_at),
        ).fetchone()
        if conflicts:
            return "overlap", None

        result = db.execute(
            """INSERT INTO reservation (equipment, start_at, end_at, request_id)
               VALUES (?, ?, ?, ?)""",
            (equipment, start_at, end_at, request_id),
        )
        return "created", result.lastrowid
