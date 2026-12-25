"""Everything that touches the SQLite file on the user's computer."""
import csv
import io
import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_VERSION = 1
OUTCOMES = ("started", "not_yet", "changed")
COLUMNS = (
    "id", "created_at", "task", "obstacle_id", "obstacle_label", "technique_id", "technique_name",
    "answers", "first_step", "cue", "plan", "backup_plan", "outcome", "outcome_note", "outcome_at",
)
_CREATE = """
CREATE TABLE IF NOT EXISTS plans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT NOT NULL,
    task TEXT NOT NULL,
    obstacle_id TEXT NOT NULL,
    obstacle_label TEXT NOT NULL,
    technique_id TEXT NOT NULL,
    technique_name TEXT NOT NULL,
    answers TEXT NOT NULL,
    first_step TEXT NOT NULL,
    cue TEXT NOT NULL,
    plan TEXT NOT NULL,
    backup_plan TEXT NOT NULL,
    outcome TEXT,
    outcome_note TEXT NOT NULL DEFAULT '',
    outcome_at TEXT
)
"""


class StorageError(RuntimeError):
    """The database cannot be used right now. The message is shown in the interface."""


class _Damaged(Exception):
    pass


def default_path():
    custom = os.environ.get("FIRSTSTEP_DB")
    return Path(custom).expanduser() if custom else Path.home() / ".firststep" / "firststep.db"


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


class Store:
    def __init__(self, path=None):
        self.path = Path(path) if path else default_path()
        self.recovered_to = None  # set when a damaged file was moved aside

    # Opening and recovery

    def _open(self):
        connection = sqlite3.connect(str(self.path), timeout=5)
        try:
            connection.row_factory = sqlite3.Row
            connection.execute("PRAGMA secure_delete = ON")
            version = connection.execute("PRAGMA user_version").fetchone()[0]
            if version > SCHEMA_VERSION:
                raise StorageError("This database was made by a newer version of First Step. Please update the app.")
            if connection.execute("PRAGMA quick_check").fetchone()[0] != "ok":
                raise _Damaged
            connection.execute(_CREATE)
            found = {row["name"] for row in connection.execute("PRAGMA table_info(plans)")}
            if not set(COLUMNS) <= found:
                raise _Damaged
            connection.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
            connection.commit()
            return connection
        except sqlite3.OperationalError as error:
            connection.close()
            # "locked" or "unable to open" is a temporary or permission problem, not damage.
            raise StorageError(f"The database could not be opened ({error}).") from error
        except sqlite3.DatabaseError as error:
            connection.close()
            raise _Damaged from error
        except BaseException:
            connection.close()
            raise

    def _set_aside(self):
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        target = self.path.with_name(f"{self.path.name}.damaged-{stamp}")
        self.path.rename(target)
        for suffix in ("-journal", "-wal", "-shm"):
            extra = self.path.with_name(self.path.name + suffix)
            if extra.exists():
                extra.rename(target.with_name(target.name + suffix))
        self.recovered_to = target

    @contextmanager
    def _connect(self):
        try:
            if not self.path.parent.exists():
                self.path.parent.mkdir(parents=True, mode=0o700)
            if not self.path.exists():
                os.close(os.open(str(self.path), os.O_CREAT | os.O_WRONLY, 0o600))
            try:
                connection = self._open()
            except _Damaged:
                self._set_aside()
                os.close(os.open(str(self.path), os.O_CREAT | os.O_WRONLY, 0o600))
                connection = self._open()
        except OSError as error:
            raise StorageError(f"The data folder could not be used ({error}).") from error
        try:
            with connection:
                yield connection
        except sqlite3.Error as error:
            raise StorageError(f"The database reported a problem ({error}).") from error
        finally:
            connection.close()

    # Plans

    def save(self, plan):
        row = dict(plan, created_at=_now(), answers=json.dumps(plan["answers"], ensure_ascii=False))
        fields = COLUMNS[1:12]
        with self._connect() as connection:
            cursor = connection.execute(
                f"INSERT INTO plans ({', '.join(fields)}) VALUES ({', '.join('?' for _ in fields)})",
                [row[field] for field in fields],
            )
            return cursor.lastrowid

    def all(self):
        """Newest first."""
        with self._connect() as connection:
            rows = [dict(row) for row in connection.execute("SELECT * FROM plans ORDER BY id DESC")]
        for row in rows:
            try:
                row["answers"] = json.loads(row["answers"])
            except ValueError:
                row["answers"] = {}
        return rows

    def record(self, plan_id, outcome, note=""):
        if outcome not in OUTCOMES:
            raise ValueError(f"Unknown outcome: {outcome}")
        with self._connect() as connection:
            changed = connection.execute(
                "UPDATE plans SET outcome = ?, outcome_note = ?, outcome_at = ? WHERE id = ?",
                (outcome, note, _now(), plan_id),
            ).rowcount
        if not changed:
            raise StorageError("That plan is no longer there.")

    def delete(self, plan_id):
        with self._connect() as connection:
            connection.execute("DELETE FROM plans WHERE id = ?", (plan_id,))

    # The user's own data

    def _files(self):
        """The database, SQLite's helper files and any damaged copies."""
        names = {self.path.name + suffix for suffix in ("", "-journal", "-wal", "-shm")}
        if not self.path.parent.exists():
            return []
        return [
            item for item in self.path.parent.iterdir()
            if item.name in names or item.name.startswith(self.path.name + ".damaged-")
        ]

    def delete_everything(self):
        """Remove every file this app created for the user. Returns how many were removed."""
        try:
            files = self._files()
            for item in files:
                item.unlink()
        except OSError as error:
            raise StorageError(f"Some files could not be deleted ({error}).") from error
        self.recovered_to = None
        return len(files)

    def damaged_copies(self):
        return sorted(item for item in self._files() if ".damaged-" in item.name)


def to_json(rows):
    return json.dumps({"app": "firststep", "plans": rows}, ensure_ascii=False, indent=2)


def _csv_safe(value):
    # Spreadsheets run cells that begin with these characters as formulas.
    text = "" if value is None else str(value)
    return "'" + text if text.startswith(("=", "+", "-", "@", "\t", "\r")) else text


def to_csv(rows):
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(COLUMNS)
    for row in rows:
        values = dict(row, answers="; ".join(f"{k} {v}" for k, v in row["answers"].items()))
        writer.writerow([_csv_safe(values[column]) for column in COLUMNS])
    return buffer.getvalue()
