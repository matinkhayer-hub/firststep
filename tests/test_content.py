import pytest

from firststep import content as content_file

TEXT = content_file.CONTENT_PATH.read_text(encoding="utf-8")


def test_every_technique_is_used(content):
    used = {item["technique"] for item in content["obstacles"].values()}
    assert used == set(content["techniques"])


def test_every_technique_shows_strength_note_and_link(content):
    for item in [*content["techniques"].values(), content["core_plan"]]:
        assert item["strength"] in content_file.STRENGTHS
        assert len(item["evidence_note"]) > 40
        assert item["sources"]


def test_sources_also_appear_in_the_research_notes(content):
    notes = (content_file.CONTENT_PATH.parents[2] / "docs" / "research.md").read_text(encoding="utf-8")
    for source in content["sources"].values():
        assert source["url"] in notes


def test_no_shaming_words():
    for word in ("lazy", "laziness", "failure to", "excuses", "streak", "should have"):
        assert word not in TEXT.lower()


@pytest.mark.parametrize(
    "old, new",
    [
        ("technique: small_step", "technique: missing"),
        ("strength: weak", "strength: amazing"),
        ("sources: [rai2023]", "sources: [nobody1999]"),
        ("sources: [rai2023]", "sources: []"),
        ("https://pubmed.ncbi.nlm.nih.gov/36107684/", "javascript:alert(1)"),
        ("id: too_big", "id: unclear"),
        ("obstacles:", "obstacles: ["),
        ("obstacles:", "something_else:"),
    ],
)
def test_broken_files_are_refused(old, new):
    assert old in TEXT
    with pytest.raises(content_file.ContentError):
        content_file.parse(TEXT.replace(old, new, 1))


def test_an_empty_file_is_refused():
    with pytest.raises(content_file.ContentError):
        content_file.parse("")
