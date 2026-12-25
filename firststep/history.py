"""Plain counts from the user's own entries. Nothing here claims a cause."""
MIN_RECORDED = 3


def is_open(row):
    """Plans that can still be checked in, including those marked 'not yet'."""
    return row["outcome"] in (None, "not_yet")


def observations(rows):
    """Describe entries in sentences. Plans marked 'changed' are left out of the start counts."""
    if not rows:
        return []
    groups = {}
    for row in rows:
        if row["outcome"] in ("started", "not_yet"):
            started, total = groups.get(row["obstacle_label"], (0, 0))
            groups[row["obstacle_label"]] = (started + (row["outcome"] == "started"), total + 1)
    recorded = sum(total for _, total in groups.values())
    plans = "1 plan" if len(rows) == 1 else f"{len(rows)} plans"
    lines = [f"You have written {plans} and recorded how it went for {recorded}."]
    for label, (started, total) in sorted(groups.items(), key=lambda item: (-item[1][1], item[0])):
        if total >= MIN_RECORDED:
            lines.append(f"When you chose “{label}”, you recorded a start for {started} of {total} plans.")
    if len(lines) == 1:
        lines.append(f"Counts for each obstacle appear once one of them has {MIN_RECORDED} recorded results.")
    return lines
