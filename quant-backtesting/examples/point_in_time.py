"""SQLite revision example with UTC text timestamps and an explicit cutoff."""

import sqlite3


def make_database():
    db = sqlite3.connect(':memory:')
    db.execute('''CREATE TABLE observations (
        symbol TEXT NOT NULL, observed_at TEXT NOT NULL, available_at TEXT NOT NULL,
        version INTEGER NOT NULL, value INTEGER NOT NULL,
        PRIMARY KEY(symbol, observed_at, available_at, version),
        CHECK(available_at >= observed_at))''')
    db.executemany('INSERT INTO observations VALUES (?, ?, ?, ?, ?)',[
        ('A','2026-01-05T21:00:00Z','2026-01-05T21:05:00Z',1,100),
        ('A','2026-01-05T21:00:00Z','2026-01-07T12:00:00Z',2,108),
        ('A','2026-01-06T21:00:00Z','2026-01-08T12:00:00Z',1,105),
        ('B','2026-01-05T21:00:00Z','2026-01-05T21:03:00Z',1,200),
    ])
    return db


def asof(db, symbol, cutoff):
    return db.execute('''SELECT symbol, observed_at, available_at, version, value
        FROM observations
        WHERE symbol = ? AND observed_at <= ? AND available_at <= ?
        ORDER BY observed_at DESC, available_at DESC, version DESC LIMIT 1''',
        (symbol,cutoff,cutoff)).fetchone()


if __name__ == '__main__':
    with make_database() as db:
        for cutoff in ('2026-01-05T21:00:00Z','2026-01-05T22:00:00Z','2026-01-07T20:00:00Z','2026-01-08T20:00:00Z'):
            print(cutoff,asof(db,'A',cutoff))
