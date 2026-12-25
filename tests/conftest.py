"""Every test uses a temporary database. All entries are made up."""
import pytest

from firststep import content as content_file
from firststep import plans, storage


@pytest.fixture(autouse=True)
def temporary_database(tmp_path, monkeypatch):
    path = tmp_path / "data" / "firststep.db"
    monkeypatch.setenv("FIRSTSTEP_DB", str(path))
    return path


@pytest.fixture
def content():
    return content_file.load()


@pytest.fixture
def store():
    return storage.Store()


@pytest.fixture
def make_plan(content):
    def make(task="Write the sample essay", obstacle_id="other", **changes):
        values = {"first_step": "open the file", "cue": "I finish lunch"}
        values.update(changes)
        return plans.build(content, task, obstacle_id, **values)

    return make
