from firststep import history


def rows(*outcomes, label="It is boring"):
    return [{"outcome": outcome, "obstacle_label": label} for outcome in outcomes]


def test_nothing_to_describe():
    assert history.observations([]) == []


def test_open_plans():
    assert [history.is_open(row) for row in rows(None, "not_yet", "started", "changed")] == [True, True, False, False]


def test_small_groups_are_not_described():
    lines = history.observations(rows("started", "started"))
    assert lines[0] == "You have written 2 plans and recorded how it went for 2."
    assert not any("boring" in line for line in lines)


def test_counts_leave_out_changed_and_unrecorded_plans():
    lines = history.observations(rows("started", "started", "not_yet", "changed", None))
    assert lines[0] == "You have written 5 plans and recorded how it went for 3."
    assert lines[1] == "When you chose “It is boring”, you recorded a start for 2 of 3 plans."


def test_wording_never_claims_a_cause():
    text = " ".join(history.observations(rows("started", "started", "started"))).lower()
    for word in ("because", "works", "effective", "best", "%", "caused"):
        assert word not in text
