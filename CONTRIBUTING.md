# Contributing

Thank you for helping. You don't need to write code to contribute.

## Reviewing a technique

Everything about the techniques is in `firststep/data/techniques.yaml`: wording, evidence rating, sources and which
obstacle leads to which technique. Comments at the top explain the format. Useful feedback includes:

- a claim that is stronger than its source,
- a newer or better study, especially one with a null result,
- wording that could cause guilt or pressure,
- a technique that could be unhelpful for some people.

When you add or change a source:

1. Read it. If you could read only the abstract, say so.
2. Add it to `docs/research.md` with the link, sample, comparison group, follow-up, effect size, limits and rating.
3. Use the same link in `techniques.yaml`. A test checks that both files agree.

Do not copy items from questionnaires. Many are copyrighted.

## Principles

- **No diagnosis, scores or labels**, and no claim that the app can notice a crisis.
- **No shame.** Avoid words such as "lazy" or "failed". No streaks, points or daily targets.
- **Private.** No analytics, accounts or network calls. Entries stay on the user's computer.
- **Honest.** Say when evidence is weak. Never describe the user's history as proof.
- **Small.** One task, one technique, one plan.

## Changing code

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest
```

- Keep rules in `firststep/`, and only interface code in `app.py`.
- Add a test for each change. Tests use a temporary database, never your own.
- To try the app without touching your own entries: `FIRSTSTEP_DB=/tmp/firststep-demo.db streamlit run app.py`
- Use made-up entries in tests, screenshots, issues and pull requests. **Never attach your real database or export.**
