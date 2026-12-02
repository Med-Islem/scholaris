"""SQLite connection helpers for Scholaris."""
import sqlite3
from pathlib import Path

from scholaris import config

SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def get_connection(db_path=None) -> sqlite3.Connection:
    """Open a connection to the database.

    Pass ":memory:" for a temporary database (used by the tests).
    """
    path = db_path if db_path is not None else config.DB_PATH
    if str(path) != ":memory:":
        Path(path).parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row           # access columns by name: row["login"]
    conn.execute("PRAGMA foreign_keys = ON")  # SQLite ignores foreign keys by default!
    return conn


def init_db(conn: sqlite3.Connection) -> None:
    """Create all tables if they do not exist yet."""
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
    conn.commit()