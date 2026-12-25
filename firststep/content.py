"""Load and check the technique file."""
from functools import lru_cache
from pathlib import Path

import yaml

CONTENT_PATH = Path(__file__).parent / "data" / "techniques.yaml"
STRENGTHS = ("strong", "mixed", "weak")


class ContentError(ValueError):
    """The technique file is incomplete or refers to something that is missing."""


def _index(items, kind):
    found = {}
    for item in items or []:
        if item["id"] in found:
            raise ContentError(f"Duplicate {kind} id: {item['id']}")
        found[item["id"]] = item
    if not found:
        raise ContentError(f"No {kind} entries found")
    return found


def parse(text):
    """Turn the YAML text into dictionaries keyed by id, or raise ContentError."""
    try:
        raw = yaml.safe_load(text)
        content = {
            "obstacles": _index(raw["obstacles"], "obstacle"),
            "techniques": _index(raw["techniques"], "technique"),
            "sources": _index(raw["sources"], "source"),
            "core_plan": raw["core_plan"],
        }
        for obstacle in content["obstacles"].values():
            if not obstacle["label"] or not obstacle["why"]:
                raise ContentError(f"Obstacle {obstacle['id']} needs a label and a reason")
            if obstacle["technique"] not in content["techniques"]:
                raise ContentError(f"Unknown technique: {obstacle['technique']}")
        for item in [*content["techniques"].values(), content["core_plan"]]:
            if item["strength"] not in STRENGTHS:
                raise ContentError(f"Unknown strength: {item['strength']}")
            if not item["evidence_note"] or not item["sources"]:
                raise ContentError(f"{item['name']} needs an evidence note and a source")
            for source_id in item["sources"]:
                if source_id not in content["sources"]:
                    raise ContentError(f"Unknown source: {source_id}")
        for source in content["sources"].values():
            if not source["url"].startswith("https://"):
                raise ContentError(f"Source {source['id']} needs an https link")
    except (yaml.YAMLError, KeyError, TypeError, AttributeError) as error:
        raise ContentError(f"The technique file could not be read: {error!r}") from error
    return content


@lru_cache(maxsize=1)
def load():
    return parse(CONTENT_PATH.read_text(encoding="utf-8"))
