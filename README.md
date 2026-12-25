![First Step: turn a task you're avoiding into one small first step, shown as a staircase with the first step highlighted](docs/banner.png)

# First Step

A small, private tool for the moment you are avoiding a task. You name the task, say what makes it hard, and leave
with one first step and an if-then plan. Later you can note whether you started.

It runs on your own computer. No account, no API key, no tracking.

> First Step is self-help for everyday tasks. It is not therapy and does not diagnose anything. If difficulties last or
> disrupt daily life, please talk to a mental health professional. If someone may be in danger, contact your local
> emergency services or a crisis line ([findahelpline.com](https://findahelpline.com/) lists lines by country).

## The problem

Most productivity apps organise tasks. Research suggests that delay often has other causes: the task is unpleasant,
unclear or worrying, the reward is far away, or something else is more tempting. First Step begins with that question.

| A suggestion with its evidence | A finished plan | History |
|---|---|---|
| ![A technique with its reason, evidence rating and sources](docs/screenshots/suggestion.png) | ![A finished if-then plan](docs/screenshots/plan.png) | ![History with plain counts](docs/screenshots/history.png) |

*All entries in the screenshots are made up.*

## Install

You need [Python](https://www.python.org/downloads/) 3.9 or newer and [Git](https://git-scm.com/downloads).

```bash
git clone https://github.com/matinkhayer-hub/firststep.git
cd firststep
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

On Windows, use `py -m venv .venv` and `.venv\Scripts\activate` for the third and fourth lines.

Your browser opens <http://localhost:8501>. Press `Ctrl+C` in the terminal to stop. To use it another day, run
the `source` and `streamlit` lines again from the same folder. Starting from this folder matters, because the privacy
settings are stored in it. The app warns you if they were not loaded.

## Use

1. **Make a plan.** Type one task and choose what makes it hardest right now.
2. Read the suggested technique. It shows why it was chosen, how strong the evidence is, and links to the studies.
3. Write a first step of about five minutes and the moment you will do it. You get a sentence such as
   *"If I finish breakfast and sit at my desk, then I will open the document and write one rough sentence."*
4. **Check in** later: *I started*, *Not yet* or *Plans changed*. There are no streaks, points or deadlines.
5. **History** counts your own entries. It does not claim that a technique caused a result.

### Your data

Entries are stored in `~/.firststep/firststep.db`. The **Your data** page exports them as JSON or CSV and deletes
everything with one click. The file is not encrypted, so anyone who can use your computer account can read it.

If the file is ever damaged, the app keeps it, starts a new one and tells you where the old one is.

## Evidence

| Technique | Rating | In short |
|---|---|---|
| If-then plans | Mixed | 642 tests: average d = .36, about .15 after a strict correction for missing studies, .25 for academic behaviour. One experiment on academic procrastination found no effect. |
| Picture the benefit, then the obstacle | Mixed | 24 effects: g = .34, about .24 after correction, .28 when done alone from written instructions. |
| Name the feeling and start | Weak | Longer emotion-skills training reduced procrastination. This short version is untested. |
| Make it small | Weak | One large field experiment (+8% volunteering hours), not about procrastination. |
| Restart kindly | Weak | Mostly correlational for procrastination. |

(d and g describe the size of a difference between groups: about .2 is small, .5 medium.)

Full notes on 26 papers, 4 talks and 7 existing tools, including what could be read only as an abstract, are in
[docs/research.md](docs/research.md). The choice of this version is explained in [docs/decision.md](docs/decision.md).

## Limits

- **It is not known whether this app helps.** It has not been tested in a study. The largest trial found of a one-off
  digital tool for procrastination (2,209 students) showed no clear effect.
- **The matching is our own design.** No study tested pairing these techniques with these obstacles.
- There are no reminders, although one trial suggests that regular messages matter.
- The strongest evidence is for guided or multi-week programmes based on cognitive behavioural therapy. This is not one.
- Most studies involve university students and self-reported results.
- If you change page while filling in a plan, the task and obstacle are kept but the other fields are cleared.
- The interface is in English only.
- Run and tested so far on macOS with Python 3.9 and Streamlit 1.50. The workflow in `.github/workflows` covers newer
  Python versions, Linux and Windows, but it has not run yet.

## Development

```bash
pip install -r requirements-dev.txt
python -m pytest
```

Techniques, wording, matching and sources are all in
[firststep/data/techniques.yaml](firststep/data/techniques.yaml), so psychologists can review them without reading code.
See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/plan.md](docs/plan.md).

## Main references

- Åsberg, Löf & Bendtsen (2024). [Single-session digital intervention, randomized trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC11016779/).
- Gustavson & Miyake (2017). [Academic procrastination and goal accomplishment](https://pmc.ncbi.nlm.nih.gov/articles/PMC5608091/).
- Rozental et al. (2018). [Psychological treatments for procrastination, meta-analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6125391/).
- Sheeran, Listrom & Gollwitzer (2024). [If-then plans in 642 tests, meta-analysis](https://doi.org/10.1080/10463283.2024.2334563).
- Steel (2007). [The nature of procrastination, meta-analysis](https://pubmed.ncbi.nlm.nih.gov/17201571/).
- Wang, Wang & Gai (2021). [Mental contrasting with if-then plans, meta-analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC8149892/).

## Licence

[MIT](LICENSE). Streamlit (Apache 2.0) and PyYAML (MIT) are installed separately under their own licences.
