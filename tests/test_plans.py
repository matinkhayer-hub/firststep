import pytest

from firststep import plans


@pytest.mark.parametrize(
    "obstacle_id, technique_id",
    [
        ("unclear", "small_step"),
        ("too_big", "small_step"),
        ("boring", "contrast"),
        ("far_reward", "contrast"),
        ("worry", "name_feeling"),
        ("self_doubt", "name_feeling"),
        ("guilt", "kind_restart"),
        ("distraction", "shield"),
        ("other", "shield"),
    ],
)
def test_matching_rules(content, obstacle_id, technique_id):
    obstacle, technique = plans.match(content, obstacle_id)
    assert technique["id"] == technique_id
    assert obstacle["why"]


def test_every_obstacle_has_a_matching_test(content):
    # Fails when someone adds an obstacle without extending the table above.
    assert len(content["obstacles"]) == 9


@pytest.mark.parametrize("obstacle_id", [None, "", "missing"])
def test_unknown_obstacle(content, obstacle_id):
    with pytest.raises(plans.PlanError):
        plans.match(content, obstacle_id)


@pytest.mark.parametrize(
    "cue, action, expected",
    [
        ("I finish lunch", "open the file", "If I finish lunch, then I will open the file."),
        ("If I finish lunch,", "then I will open the file.", "If I finish lunch, then I will open the file."),
        ("When I sit down", "I'll open it", "If I sit down, then I will open it."),
        ("After dinner", "To read one page", "If it is after dinner, then I will read one page."),
        ("Tomorrow at 9 in the library", "read", "If it is tomorrow at 9 in the library, then I will read."),
        ("at 9:00", "read", "If it is at 9:00, then I will read."),
        ("9am", "read", "If it is 9am, then I will read."),
        ("Monday at 9", "read", "If it is Monday at 9, then I will read."),
        ("on Monday", "read", "If it is on Monday, then I will read."),
        ("At my desk", "read", "If I am at my desk, then I will read."),
        ("As soon as I get home", "read", "If I get home, then I will read."),
        ("it is 9:00 and I am at home", "read", "If it is 9:00 and I am at home, then I will read."),
        ("3 friends arrive", "read", "If 3 friends arrive, then I will read."),
        ("Monday comes", "Call Sara", "If Monday comes, then I will call Sara."),
        ("Sara calls", "PDF export", "If Sara calls, then I will PDF export."),
        ("IF", "then", "If IF, then I will then."),
        ("غذا تمام شد", "فایل را باز می‌کنم", "If غذا تمام شد, then I will فایل را باز می‌کنم."),
    ],
)
def test_if_then_wording(cue, action, expected):
    assert plans.if_then(plans.clean(cue), plans.clean(action)) == plans.clean(expected)


@pytest.mark.parametrize("empty", ["", "   ", "\n\t", None, "...", "\u200b"])
@pytest.mark.parametrize("field", ["task", "first_step", "cue"])
def test_empty_required_fields(make_plan, field, empty):
    with pytest.raises(plans.PlanError, match="Please fill in"):
        make_plan(**{field: empty})


def test_length_limits(make_plan):
    assert make_plan(task="a" * plans.MAX_TASK)
    with pytest.raises(plans.PlanError, match="shorten"):
        make_plan(task="a" * (plans.MAX_TASK + 1))
    with pytest.raises(plans.PlanError, match="shorten"):
        make_plan(cue="b" * 1_000_000)


def test_backup_needs_both_parts(make_plan):
    plan = make_plan(backup_cue="I pick up my phone", backup_action="put it away")
    assert plan["backup_plan"] == "If I pick up my phone, then I will put it away."
    assert make_plan()["backup_plan"] == ""
    with pytest.raises(plans.PlanError, match="both"):
        make_plan(backup_cue="I pick up my phone")


def test_only_known_answers_are_kept(make_plan):
    plan = make_plan(obstacle_id="worry", answers={"feeling": " nervous ", "prediction": "", "other": "x"})
    assert list(plan["answers"].values()) == ["nervous"]
