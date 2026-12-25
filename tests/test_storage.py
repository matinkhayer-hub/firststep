import csv
import io
import json
import os
import sqlite3
import stat

import pytest

from firststep import storage


def test_missing_database_is_created(store, temporary_database):
    assert not temporary_database.exists()
    assert store.all() == []
    assert temporary_database.exists()
    assert store.recovered_to is None


@pytest.mark.skipif(os.name == "nt", reason="POSIX permissions")
def test_only_the_owner_can_read_the_file(store, temporary_database):
    store.all()
    assert stat.S_IMODE(temporary_database.stat().st_mode) == 0o600
    assert stat.S_IMODE(temporary_database.parent.stat().st_mode) == 0o700


def test_save_and_reopen(store, make_plan):
    text = "Robert'); DROP TABLE plans;-- گزارش 📚"
    plan_id = store.save(make_plan(task=text, obstacle_id="guilt", answers={"friend": "it's fine"}))
    rows = storage.Store().all()
    assert [row["id"] for row in rows] == [plan_id]
    assert rows[0]["task"] == text
    assert list(rows[0]["answers"].values()) == ["it's fine"]
    assert rows[0]["outcome"] is None


def test_record_can_be_changed(store, make_plan):
    plan_id = store.save(make_plan())
    store.record(plan_id, "not_yet", "too tired")
    store.record(plan_id, "started", "")
    row = store.all()[0]
    assert (row["outcome"], row["outcome_note"]) == ("started", "")
    assert row["outcome_at"]
    with pytest.raises(ValueError):
        store.record(plan_id, "failed")
    with pytest.raises(storage.StorageError):
        store.record(999, "started")


def test_delete_one(store, make_plan):
    first, second = store.save(make_plan()), store.save(make_plan())
    store.delete(first)
    assert [row["id"] for row in store.all()] == [second]


def test_delete_everything_leaves_no_files(store, make_plan, temporary_database):
    store.save(make_plan(task="very private sample text"))
    folder = temporary_database.parent
    (folder / "firststep.db-journal").write_text("x")
    (folder / "firststep.db.damaged-1").write_text("x")
    (folder / "unrelated.txt").write_text("keep")
    assert store.delete_everything() == 3
    assert [item.name for item in folder.iterdir()] == ["unrelated.txt"]
    assert store.all() == []


def test_delete_everything_without_files(store):
    assert store.delete_everything() == 0


def test_a_deleted_plan_is_not_left_in_the_file(store, make_plan, temporary_database):
    plan_id = store.save(make_plan(task="very private sample text"))
    assert b"very private sample text" in temporary_database.read_bytes()
    store.delete(plan_id)
    assert b"very private sample text" not in temporary_database.read_bytes()


def test_export(store, make_plan):
    store.save(make_plan(task="=1+1", obstacle_id="guilt", answers={"friend": 'a "quote", and گزارش'}))
    rows = store.all()
    assert json.loads(storage.to_json(rows))["plans"] == rows
    exported = list(csv.DictReader(io.StringIO(storage.to_csv(rows))))
    assert exported[0]["task"] == "'=1+1"  # not run as a formula by a spreadsheet
    assert 'a "quote", and گزارش' in exported[0]["answers"]


def _garbage(path):
    path.write_bytes(b"this is not a database" * 100)


def _overwritten_pages(path):
    storage.Store(path).all()
    connection = sqlite3.connect(str(path))
    connection.executemany(
        "INSERT INTO plans (created_at, task, obstacle_id, obstacle_label, technique_id, technique_name,"
        " answers, first_step, cue, plan, backup_plan) VALUES ('', ?, '', '', '', '', '{}', '', '', '', '')",
        [("x" * 500,)] * 200,
    )
    connection.commit()
    connection.close()
    data = bytearray(path.read_bytes())
    data[8192:40960] = os.urandom(32768)
    path.write_bytes(data)


def _other_table_layout(path):
    connection = sqlite3.connect(str(path))
    connection.execute("CREATE TABLE plans (id INTEGER)")
    connection.commit()
    connection.close()


@pytest.mark.parametrize("damage", [_garbage, _overwritten_pages, _other_table_layout])
def test_damaged_database_is_kept_and_replaced(temporary_database, make_plan, damage):
    temporary_database.parent.mkdir()
    damage(temporary_database)
    before = temporary_database.read_bytes()
    store = storage.Store()
    assert store.all() == []
    assert store.recovered_to.read_bytes() == before
    assert store.damaged_copies() == [store.recovered_to]
    store.save(make_plan())
    assert len(storage.Store().all()) == 1


def test_a_newer_database_is_left_alone(store, temporary_database):
    store.all()
    connection = sqlite3.connect(str(temporary_database))
    connection.execute("PRAGMA user_version = 99")
    connection.close()
    before = temporary_database.read_bytes()
    with pytest.raises(storage.StorageError, match="newer version"):
        storage.Store().all()
    assert temporary_database.read_bytes() == before


def test_a_busy_database_is_not_treated_as_damaged(store, make_plan, temporary_database, monkeypatch):
    store.save(make_plan())
    connect = sqlite3.connect
    monkeypatch.setattr(storage.sqlite3, "connect", lambda path, timeout: connect(path, timeout=0.05))
    blocker = connect(str(temporary_database), isolation_level=None)
    blocker.execute("BEGIN EXCLUSIVE")
    with pytest.raises(storage.StorageError):
        store.all()
    blocker.close()
    assert store.damaged_copies() == []
    assert len(store.all()) == 1


def test_unusable_folder(tmp_path):
    (tmp_path / "file").write_text("x")
    with pytest.raises(storage.StorageError):
        storage.Store(tmp_path / "file" / "firststep.db").all()
