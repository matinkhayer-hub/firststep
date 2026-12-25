# Project plan

## Goal

A stranger can clone the project, run it in under 10 minutes, turn one avoided task into a concrete plan in under
3 minutes, and see the evidence behind the suggestion.

## Scope (first version)

1. Name one task.
2. Choose what makes it hardest right now.
3. Get **one** technique, with the reason, the strength of evidence and links.
4. Write a first step and an if-then plan.
5. Later, record whether it was started.
6. See a history, export everything, delete everything.
7. A help page that is reachable from every screen.

## Out of scope

- Diagnosis, therapy, screening, scores, questionnaires, or detecting a crisis.
- Accounts, sync, analytics, AI models, or any network call made by the app's own code.
- Streaks, points, daily quotas and comparisons with other people.
- Push reminders. This is a real weakness: one trial found effects mainly in the group that received daily messages.
- Proving which technique works for a user.

## Architecture

```
app.py                       Streamlit pages only, no rules or SQL
firststep/
  data/techniques.yaml       all technique text, matching, evidence and sources
  content.py                 loads and checks that file
  plans.py                   matching, input checks, plan wording
  storage.py                 SQLite: save, check in, export, delete, recover
  history.py                 plain counts from the user's own entries
tests/                       one file per module, plus the interface
```

- **One content file.** Psychologists can review `techniques.yaml` without reading code. If it contains a broken reference, the app refuses to start and the tests fail.
- **Fixed rules.** One obstacle leads to one technique. The same answer always gives the same suggestion.
- **Local data.** `~/.firststep/firststep.db`, readable only by the user's own account. `FIRSTSTEP_DB` changes the location (tests use it).
- **Damaged database.** The file is moved aside, never overwritten, and the user is told. "Delete everything" also removes those copies.
- **Local server.** Streamlit listens on `localhost` only, with its usage statistics turned off.

## How success is measured

| Measure | Target | How it is checked |
|---|---|---|
| Install and first run | under 10 minutes | Follow the README in a fresh clone and time it |
| Task to plan | under 3 minutes | **Not yet timed with a person.** The flow has four required answers; ask a few outside users |
| Evidence is visible | Every technique has a reason, a strength and a link | Automated test |
| Data stays in the user's hands | Export, deletion and recovery work | Automated tests |
| Does it reduce procrastination? | **Unknown** | Needs a controlled study. The app cannot answer this |

## Tools and connectors

| Need | What was used | Added? |
|---|---|---|
| Papers | PubMed, Europe PMC, OpenAlex and Crossref public APIs, university repositories | No |
| Talks | Public YouTube transcripts, read with a temporary script outside the project | No |
| Existing projects | GitHub public API | No |
| Interface check | Built-in browser and Streamlit's own test tool | No |

Ready-made PubMed and OpenAlex connectors exist, but the public APIs already covered the need, so nothing was
installed and no custom connector was built.
