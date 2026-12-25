"""Runs the real interface without a browser."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from firststep import storage

APP = str(Path(__file__).parents[1] / "app.py")


@pytest.fixture
def app():
    return AppTest.from_file(APP, default_timeout=20).run()


def go(app, page):
    return app.radio(key="page").set_value(page).run()


def text_of(app):
    parts = [*app.markdown, *app.caption, *app.info, *app.warning, *app.error, *app.header, *app.subheader, *app.code]
    return "\n".join(str(part.value) for part in parts).replace("\\", "")


def press(app, label):
    return next(button for button in app.button if button.label == label).click().run()


def write_plan(app, obstacle="distraction", task="Sample report"):
    app.text_input(key="task").input(task)
    app.radio(key="obstacle").set_value(obstacle).run()
    app.text_input(key="first_step").input("Open the file")
    app.text_input(key="cue").input("I finish breakfast")
    return press(app, "Save my plan")


def test_full_path_from_task_to_check_in(app):
    write_plan(app)
    assert not app.exception
    assert "If I finish breakfast, then I will open the file." in text_of(app)
    go(app, "Check in")
    app.text_input(key="note_1").input("went fine")
    press(app, "I started")
    assert "Starting counts" in text_of(app)
    assert storage.Store().all()[0]["outcome"] == "started"
    assert storage.Store().all()[0]["outcome_note"] == "went fine"
    go(app, "History")
    assert "They don't show that a technique caused anything" in text_of(app)
    assert app.expander[0].label.endswith("Started")


def test_every_obstacle_shows_reason_strength_and_link(app, content):
    for obstacle in content["obstacles"].values():
        app.radio(key="obstacle").set_value(obstacle["id"]).run()
        assert not app.exception
        technique = content["techniques"][obstacle["technique"]]
        shown = text_of(app)
        assert obstacle["why"] in shown
        assert f"Evidence: {technique['strength']}" in shown
        assert content["sources"][technique["sources"][0]]["url"] in shown


def test_empty_fields_show_a_message_and_save_nothing(app):
    app.radio(key="obstacle").set_value("unclear").run()
    press(app, "Save my plan")
    assert "Please fill in" in app.error[0].value
    assert storage.Store().all() == []


@pytest.mark.parametrize("page", ["Make a plan", "Check in", "History", "Evidence", "Your data", "Help"])
def test_every_page_offers_help_and_says_it_is_not_therapy(app, page):
    go(app, page)
    assert not app.exception
    assert "Help" in app.radio(key="page").options
    assert "not therapy" in text_of(app)


def test_help_page_content(app):
    shown = text_of(go(app, "Help"))
    for phrase in ("local emergency services", "crisis line", "psychologist", "cannot notice a crisis"):
        assert phrase in shown


def test_the_users_words_are_not_formatted(app):
    write_plan(app, task="**bold** :red[x] <b>y</b> [a](http://example.com)")
    assert "\\*\\*bold\\*\\* \\:red\\[x\\] \\<b\\>y" in "\n".join(item.value for item in app.markdown)


def test_delete_everything(app, temporary_database):
    write_plan(app)
    go(app, "Your data")
    press(app, "Delete everything")
    assert not app.exception
    assert "Everything was deleted" in text_of(app)
    assert storage.Store().all() == []
    go(app, "Make a plan")
    assert "Sample report" not in text_of(app)


def test_deleting_one_plan_also_clears_it_from_the_screen(app):
    write_plan(app)
    go(app, "History")
    press(app, "Delete this plan")
    go(app, "Make a plan")
    assert "Sample report" not in text_of(app)
    assert app.text_input(key="task").value == ""


def test_the_if_then_evidence_is_shown_for_every_obstacle(app, content):
    link = content["sources"][content["core_plan"]["sources"][0]]["url"]
    for obstacle_id in content["obstacles"]:
        app.radio(key="obstacle").set_value(obstacle_id).run()
        assert any("if-then plan. Evidence: mixed" in item.value and link in item.value for item in app.caption)


def test_damaged_database_is_explained(temporary_database):
    temporary_database.parent.mkdir()
    temporary_database.write_bytes(b"broken" * 500)
    app = AppTest.from_file(APP, default_timeout=20).run()
    assert not app.exception
    assert "The old file was kept" in text_of(app)
    write_plan(app)
    assert len(storage.Store().all()) == 1


def test_unusable_database_shows_a_message(tmp_path, monkeypatch):
    (tmp_path / "file").write_text("x")
    monkeypatch.setenv("FIRSTSTEP_DB", str(tmp_path / "file" / "x.db"))
    app = AppTest.from_file(APP, default_timeout=20).run()
    assert not app.exception
    assert "could not be used" in app.error[0].value


def test_privacy_settings():
    config = (Path(APP).parent / ".streamlit" / "config.toml").read_text(encoding="utf-8")
    assert "gatherUsageStats = false" in config
    assert 'address = "localhost"' in config
