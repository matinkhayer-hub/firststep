"""Matching, input checks and plan wording. No interface and no database here."""
import re

MAX_TASK = 200
MAX_TEXT = 300

# Openers that people often capitalise at the start of a field. Only these are lowered,
# so names such as "Sara" or "Monday" keep their capital letter.
_CUE_OPENERS = {
    "a", "after", "an", "as", "at", "before", "during", "every", "in", "it", "it's", "my",
    "on", "once", "right", "someone", "the", "there", "tomorrow", "tonight", "we",
}


class PlanError(ValueError):
    """Something the user can fix. The message is shown in the interface."""


def match(content, obstacle_id):
    """Return (obstacle, technique) for an obstacle id. The same id always gives the same result."""
    obstacle = content["obstacles"].get(obstacle_id)
    if obstacle is None:
        raise PlanError("Please choose what makes the task hard.")
    return obstacle, content["techniques"][obstacle["technique"]]


def clean(text):
    """Join lines, collapse spaces and drop control characters."""
    text = "".join(ch if ch.isprintable() else " " for ch in (text or ""))
    return " ".join(text.split())


def check(text, field, limit=MAX_TEXT, required=True):
    text = clean(text)
    if required and not re.search(r"\w", text):
        raise PlanError(f"Please fill in: {field}")
    if len(text) > limit:
        raise PlanError(f"Please shorten this to {limit} characters or fewer: {field}")
    return text


def _strip_opening(text, pattern):
    # Keep the original if nothing would be left, for example when the whole text is "then".
    stripped = re.sub(pattern, "", text, flags=re.IGNORECASE)
    return stripped if re.search(r"\w", stripped) else text


_DAY = r"(mon|tues|wednes|thurs|fri|satur|sun)day"
# Answers that name a time or a place instead of an event, such as "after dinner" or "at 9".
_TIME = re.compile(
    rf"(after|before|during|tomorrow|tonight|at \d|on {_DAY}|"
    rf"{_DAY}( (at|morning|afternoon|evening|night)|$)|"
    r"\d{1,2}([:.]\d\d)?\s?(am|pm)?( (at|in|on|today|tomorrow|tonight)|$))\b",
    re.IGNORECASE,
)
_PLACE = re.compile(r"(at|in|on) ", re.IGNORECASE)


def _complete_cue(cue):
    """Turn 'after dinner' into 'it is after dinner' so that the sentence reads naturally."""
    if _TIME.match(cue):
        return f"it is {cue}"
    if _PLACE.match(cue):
        return f"I am {cue}"
    return cue


def if_then(cue, action):
    """Build 'If ..., then I will ....' without doubling words the user already typed."""
    cue = _strip_opening(cue, r"^(if|when|whenever|once|as soon as)\s+").rstrip(" .,;")
    action = _strip_opening(action, r"^(then\s+)?(i will|i'll|i’ll|i am going to|i'm going to)\s+")
    action = _strip_opening(action, r"^(then|to)\s+").rstrip(" .,;")
    first, _, rest = cue.partition(" ")
    if first.lower() in _CUE_OPENERS:
        cue = f"{first.lower()} {rest}".strip()
    cue = _complete_cue(cue)
    # Actions start with a verb, so a single leading capital is only typing habit.
    if len(action) > 1 and action[0].isupper() and action[1].islower():
        action = action[0].lower() + action[1:]
    return f"If {cue}, then I will {action}."


def build(content, task, obstacle_id, first_step, cue, answers=None, backup_cue="", backup_action=""):
    """Check every field and return a plan that is ready to be saved."""
    obstacle, technique = match(content, obstacle_id)
    answers = answers or {}
    plan = {
        "task": check(task, "the task", MAX_TASK),
        "obstacle_id": obstacle["id"],
        "obstacle_label": obstacle["label"],
        "technique_id": technique["id"],
        "technique_name": technique["name"],
        "answers": {},
        "first_step": check(first_step, "your first step"),
        "cue": check(cue, "the moment you will start"),
        "backup_plan": "",
    }
    for prompt in technique["prompts"]:
        answer = check(answers.get(prompt["id"], ""), prompt["label"], required=False)
        if answer:
            plan["answers"][prompt["label"]] = answer
    plan["plan"] = if_then(plan["cue"], plan["first_step"])
    if "backup" in technique:
        labels = technique["backup"]
        backup_cue = check(backup_cue, labels["cue_label"], required=False)
        backup_action = check(backup_action, labels["action_label"], required=False)
        if bool(backup_cue) != bool(backup_action):
            raise PlanError("For the backup plan, please fill in both boxes or leave both empty.")
        if backup_cue:
            plan["backup_plan"] = if_then(backup_cue, backup_action)
    return plan
