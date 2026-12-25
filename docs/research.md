# Research notes

Searches and reading done on 25 December 2026, through Europe PMC, PubMed, OpenAlex,
Crossref, university repositories, YouTube transcripts and the GitHub API.

**How to read this file**

- **Access** says what was actually read: *full text* (read or searched in full, not
  necessarily every page), *abstract only*, or *transcript*. Treat "abstract only" entries
  with more caution: design details could not be checked.
- **Strength** rates how well the source supports *using the technique in this tool*, not
  how good the paper is. Strong / mixed / weak.
- `d` and `g` are standardised differences between groups. Rough guide: 0.2 small,
  0.5 medium, 0.8 large.

## Short answer

| Question | Answer | Strength |
|---|---|---|
| Is procrastination only a time-management problem? | No. Task aversiveness, low self-efficacy, impulsiveness and distance of the reward all matter. | Strong (correlational) |
| Is it *mainly* an emotion problem? | Partly supported. Emotions clearly take part, but they are not the only cause. | Mixed |
| Do if-then plans help people act? | Yes on average, but the effect is small once publication bias is corrected, and the one direct test on academic procrastination found nothing. | Mixed |
| Does mental contrasting plus an if-then plan help? | Small to medium effect, smaller when people do it alone on paper or screen. | Mixed |
| Does CBT reduce procrastination? | Yes, the best-supported *treatment*. But that means guided or multi-week programmes, not a short app. | Strong for treatment, weak for a small tool |
| Do small steps help? | Plausible, with one large field experiment outside procrastination. | Weak to mixed |
| Does self-compassion help? | People who are kinder to themselves procrastinate less (correlation). Almost no direct experiments on procrastination. | Weak |
| Does a one-off digital tool work? | The largest trial found no clear effect. | Evidence *against* expecting much |

The last row matters most for this project. It is repeated in the README and in the app.

## The emotion claim, tested

> "Procrastination is often linked to emotions such as boredom, anxiety or self-doubt."

**For:**
- Steel (2007) [1]: task aversiveness and low self-efficacy are among the strong, consistent predictors.
- Tice et al. (2001) [2]: when people believed their bad mood could not be changed, they stopped procrastinating "for fun", which suggests that delay is sometimes used to repair a mood.
- Eckert et al. (2016) [3] and Schuenemann et al. (2022) [4]: training people to handle unpleasant emotions reduced procrastination compared with a waiting list.
- Pietruch et al. (2026) [5]: in CBT, improvement went along with less negative and more positive feeling about the task.

**Against, or limiting it:**
- Steel (2007) [1]: *neuroticism* (a general tendency to negative emotion) is only weakly related. Impulsiveness, distractibility, organisation and distance of the reward are strong predictors too.
- Gustavson et al. (2014) [6]: procrastination overlaps heavily with impulsivity (r = .65).
- Pietruch et al. (2026) [5]: the lagged (over time) route ran through *task value* and *proactive control*. The emotion route was only seen within the same time point.

**Verdict: partly supported.** The claim is safe as "often linked to", not as "caused by". So the app asks
what makes the task hard and includes both emotional answers (boring, worrying, self-doubt, guilt) and
practical ones (unclear, too big, distractions, reward too far away).

## Why people procrastinate

### [1] Steel (2007), *Psychological Bulletin* — meta-analysis
- Link: https://pubmed.ncbi.nlm.nih.gov/17201571/ · **Access:** abstract only
- **Sample:** 691 correlations. **Comparison / follow-up:** none (correlational).
- **Finding:** strong, consistent predictors are task aversiveness, task delay, self-efficacy, impulsiveness and conscientiousness (self-control, distractibility, organisation, achievement motivation). Neuroticism, rebelliousness and sensation seeking are weak.
- **Limits:** correlations do not show cause; mostly self-report.
- **Strength:** strong. **For this project:** the obstacle list must be wider than emotions.

### [2] Tice, Bratslavsky & Baumeister (2001), *J. Personality and Social Psychology* — 3 experiments
- Link: https://pubmed.ncbi.nlm.nih.gov/11195891/ · **Access:** abstract only
- **Finding:** believing a bad mood was "frozen" removed the tendency to procrastinate (Experiment 3).
- **Limits:** a classic lab study; abstract gives no effect size or sample; I found no direct replication.
- **Strength:** mixed. **For this project:** supports asking about feelings, not only schedules.

### [6] Gustavson, Miyake, Hewitt & Friedman (2014), *Psychological Science* — twin study
- Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC4185275/ · **Access:** abstract only
- **Finding:** procrastination and impulsivity correlate at r = .65 and share genetic influences; both are moderately heritable.
- **Limits:** heritable does not mean fixed; not an intervention study.
- **Strength:** strong for the link. **For this project:** "distractions" is a real obstacle, and nobody should be blamed for it.

### [7] Sirois & Monaghan (2026), *British J. Health Psychology* — multi-sample meta-analysis
- Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC13452009/ · **Access:** abstract only
- **Sample:** 36 cross-sectional samples, N = 8,603.
- **Finding:** chronic procrastination goes with poorer self-rated health (average r = .21 [.19, .23]), partly explained by stress.
- **Limits:** cross-sectional; small-to-medium correlation.
- **Strength:** strong for the link, says nothing on cause. **For this project:** avoid adding stress or guilt.

## Technique 1: if-then plans (implementation intentions)

Format: "If [situation], then I will [action]."

### [8] Gollwitzer & Sheeran (2006), *Advances in Experimental Social Psychology* — classic meta-analysis
- Link: https://doi.org/10.1016/S0065-2601%2806%2938002-1 · **Access:** abstract page of the scanned chapter, plus the authors' own summary at the [US National Cancer Institute](https://cancercontrol.cancer.gov/brp/research/constructs/goal_intent_attain.pdf)
- **Sample:** 94 independent tests. **Comparison:** mostly people with a goal but no if-then plan.
- **Finding:** d = .65 on goal attainment; d = .61 for problems with *getting started*.
- **Limits:** written by the technique's main developers; later work shows this figure is too high (see [9]).
- **Strength:** mixed today. **For this project:** a historical reference. The app does not headline .65.

### [9] Sheeran, Listrom & Gollwitzer (2024), *European Review of Social Psychology* — updated meta-analysis
- Link: https://doi.org/10.1080/10463283.2024.2334563 ([open copy](https://kops.uni-konstanz.de/bitstreams/d703c468-46e9-47fc-8900-d32d7d19c8d9/download)) · **Access:** full text (results and limitations read)
- **Sample:** 642 tests.
- **Finding:** average d = .36 [.33, .40]; behaviour change d = .27; **academic behaviours d = .25 [.03, .47] (14 tests)**. Larger effects when the plan uses a real if-then format, when people are motivated, and when they rehearse the plan.
- **Follow-up:** no steady decline over time (d = .48 under one week, .51 at 6+ months).
- **Limits:** the authors call publication bias "substantial". Trim-and-fill gives d = .35, but the stricter model (RoBMA) gives **d = .15 [.08, .22]**. Results vary widely. Not preregistered.
- **Replicated:** yes as a general effect, but small and uneven.
- **Strength:** mixed. **For this project:** use the literal "If … then …" format and ask the user to read the plan once to themselves. Call the effect small.

### [10] Owens, Bowman & Dill (2008), *J. Applied Social Psychology* — experiment
- Link: https://doi.org/10.1111/j.1559-1816.2007.00309.x · **Access:** abstract only
- **Sample:** 152 university students. **Comparison:** no plan. **Outcome:** turning up to an appointment.
- **Finding:** people with a plan were nearly 8 times more likely (odds ratio) to attend; it did not depend on how much they procrastinate.
- **Limits:** one simple, one-time action; an odds ratio sounds larger than the difference in percentages.
- **Strength:** mixed. **For this project:** plans fit one concrete action, so the app plans only the *first step*.

### [11] Gustavson & Miyake (2017), *Learning and Individual Differences* — experiment, **null result**
- Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC5608091/ · **Access:** abstract and discussion sections
- **Sample:** 177 undergraduates. **Follow-up:** 3 weeks.
- **Finding:** neither SMART goals nor if-then plans significantly reduced academic procrastination. The authors say there was still no causal evidence that if-then plans reduce procrastination itself.
- **Limits:** one study, self-report, a single session of exercises.
- **Strength:** the most direct counter-evidence. **For this project:** never promise that a plan "cures" procrastination.

## Technique 2: mental contrasting (with if-then plans: MCII or "WOOP")

Picture the good outcome, then the main inner obstacle, then plan for that obstacle.

### [12] Wang, Wang & Gai (2021), *Frontiers in Psychology* — meta-analysis
- Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC8149892/ · **Access:** full text
- **Sample:** 24 effect sizes, N = 15,907.
- **Finding:** g = .336 [.229, .443]. With an experimenter g = .465; **by document alone g = .277**; academic setting g = .255.
- **Limits:** medium heterogeneity; Egger's test points to publication bias; trim-and-fill lowers it to **g = .242**. Could not compare follow-up lengths.
- **Strength:** mixed. **For this project:** expect the lower "document" figure.

### [13] Sezer et al. (2025), *Psychology & Health* — registered report
- Link: https://pubmed.ncbi.nlm.nih.gov/40219795/ · **Access:** abstract only
- **Sample:** 297 adults. **Comparison:** daily MCII against one-time MCII. **Follow-up:** one week.
- **Finding:** daily use led to less bedtime procrastination than doing it once.
- **Limits:** bedtime, not work or study; no untreated group; effect size not in the abstract.
- **Strength:** mixed. **For this project:** one plan at a time, meant to be repeated.

### [14] Zhou et al. (2026), *Acta Psychologica* — randomized trial
- Link: https://pubmed.ncbi.nlm.nih.gov/41601124/ · **Access:** abstract only
- **Sample:** 81 students at one private university. **Comparison:** positive thinking. **Follow-up:** one week.
- **Finding:** MCII made tasks feel less aversive and raised willingness to start.
- **Limits:** small, short, self-reported *willingness* rather than observed starting; not replicated.
- **Strength:** weak to mixed. **For this project:** supports using contrast when the reward feels far away.

## Technique 3: small steps

### [15] Rai, Sharif, Chang, Milkman & Duckworth (2023), *J. Applied Psychology* — preregistered field experiment
- Link: https://pubmed.ncbi.nlm.nih.gov/36107684/ · **Access:** abstract only
- **Sample:** 9,108 volunteers at a crisis counselling organisation. **Follow-up:** 12 weeks.
- **Finding:** turning "200 hours a year" into 4 hours a week or 8 hours every two weeks raised hours volunteered by 8%. The flexible version lasted better.
- **Limits:** this is about volunteering hours, not procrastinated tasks; a modest gain.
- **Strength:** mixed for goals, weak for procrastination. **For this project:** small, flexible steps, no strict daily quota.

### Related: deadlines — [16] Hyndman & Bisin (2026), *Psychological Science*
- Link: https://pubmed.ncbi.nlm.nih.gov/42456006/ · **Access:** abstract only
- **Finding:** a replication of the well-known Ariely & Wertenbroch study did **not** reproduce it: evenly spaced deadlines had a negligible effect.
- **Limits:** one replication at one US university; sample size not in the abstract.
- **Strength:** mixed, and it weakens the case for deadlines.
- **For this project:** the app does not push self-set deadlines as a technique.

## Technique 4: self-compassion

### [17] Sirois (2014), *Self and Identity* — four samples
- Link: https://eprints.whiterose.ac.uk/id/eprint/91791/ · **Access:** full text (author's version)
- **Sample:** four samples (145, 339 and 190 students, 94 adults).
- **Finding:** a moderate negative link between procrastination and self-compassion (95% CI −.38 to −.23; the point estimate was unreadable in the PDF, so it is not given here).
- **Limits:** correlational. It cannot show that self-compassion reduces procrastination.
- **Strength:** weak as evidence for a technique. **For this project:** a reason to avoid blame, not proof that a kindness prompt works.

### [18] Breines & Chen (2012), *Personality and Social Psychology Bulletin* — 4 experiments
- Link: https://pubmed.ncbi.nlm.nih.gov/22645164/ · **Access:** abstract only
- **Finding:** after a failure, people given a short self-compassion prompt studied longer for a second test than people in the comparison conditions.
- **Limits:** motivation and study time, not procrastination; no long follow-up; no effect size in the abstract.
- **Strength:** mixed for motivation, weak for procrastination. **For this project:** used only as an optional opening when guilt or self-doubt is the obstacle, labelled weak. It also supports the no-shame tone.

*A frequently quoted study on self-forgiveness and exam procrastination (Wohl and colleagues, 2010) is not
used: I could open only a news digest about it, not the paper.*

## Technique 5: cognitive behavioural therapy (CBT) and emotion regulation

### [19] Rozental et al. (2018), *Frontiers in Psychology* — meta-analysis
- Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC6125391/ · **Access:** full text
- **Sample:** 12 randomized trials, N = 718. **Comparison:** no treatment or waiting list.
- **Finding:** all treatments g = .34 [.11, .56]; CBT g = .55 [.32, .77], from only three studies (N = 236).
- **Limits:** measured right after treatment; 92% of studies had high risk of bias from lack of blinding.
- **Strength:** strong that treatment helps somewhat, mixed on how much. **For this project:** Help points people with lasting difficulty to professionals, because that is where the better evidence is.

### [20] van Eerde & Klingsieck (2018), *Educational Research Review* — meta-analysis
- Link: https://dare.uva.nl/id/12627c11-4b2f-401a-b9fc-1a7ee4d7cf91 · **Access:** abstract only
- **Sample:** 24 studies, N = 1,173.
- **Finding:** a large reduction after interventions, stable at follow-up; CBT reduced procrastination more than the other types.
- **Limits:** the abstract describes before/after change, which overstates effects compared with a control group.
- **Strength:** strong for CBT as a treatment. **For this project:** the app borrows small elements and does not claim these results.

### [21] Rozental et al. (2017), *Cognitive Behaviour Therapy* — one-year follow-up
- Link: https://pubmed.ncbi.nlm.nih.gov/27682415/ · **Access:** abstract only
- **Sample:** 150 adults, internet CBT with or without a guide. **Follow-up:** one year.
- **Finding:** gains lasted (within-group d = .97 to 1.64).
- **Limits:** within-group figures; no untreated group at one year.
- **Strength:** mixed. **For this project:** a 10-week programme can last; nothing here shows that a single plan does.

### [22] Rozental et al. (2018), *Behavior Therapy* — internet against group CBT
- Link: https://pubmed.ncbi.nlm.nih.gov/29530258/ · **Access:** abstract only
- **Sample:** 92 students, 8 weeks. **Follow-up:** 6 months.
- **Finding:** both improved a lot. Afterwards the group format held its gains, while **self-guided internet CBT showed some signs of slipping back**.
- **Limits:** no untreated group; effect sizes are within-group.
- **Strength:** mixed. **For this project:** self-guided tools may fade. People with lasting difficulty should be pointed to real support.

### [23] Browarczyk et al. (2026), preprint — four-arm randomized trial
- Link: https://doi.org/10.31234/osf.io/245au_v1 · **Access:** abstract only, **not peer reviewed**
- **Sample:** 255 students, five weekly online group sessions. **Comparison:** waiting list. **Follow-up:** 6 months.
- **Finding:** large effects against waiting list (d = 1.24 to 1.54), no difference between "realistic planning and timely beginning", working-time restriction and Pomodoro. 39.7% of completers reported some negative effect, mostly mild or moderate.
- **Limits:** self-report; the waiting list was not followed to six months; students who asked for help.
- **Strength:** mixed. **For this project:** no single behavioural trick is clearly best, so the app must not claim that its matching is optimal.

### [24] Mousavi, Rief & Wilhelm (2026), *Psychotherapy and Psychosomatics* — single-session trial
- Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC13688516/ · **Access:** full text
- **Sample:** 151 students with a currently postponed task. **Comparison:** no intervention. **Follow-up:** 2 weeks.
- **Finding:** one 60-minute face-to-face CBT or ACT session reduced state procrastination a lot (d about 1.35 and 1.33), with no difference between them.
- **Limits:** no active control, self-report only, short follow-up, personal contact. The authors themselves say the effects are unusually large.
- **Strength:** mixed. **For this project:** encouraging for "one task, one session", but not transferable to an app without a person.

### [3] Eckert et al. (2016), *Learning and Individual Differences* — three studies, one randomized
- Link: https://doi.org/10.1016/j.lindif.2016.10.001 · **Access:** abstract only
- **Finding:** training to *tolerate and modify* unpleasant emotions reduced procrastination.
- **Limits:** no effect size in the abstract; the training was far longer than a prompt in an app.
- **Strength:** mixed for training, weak for a short version. **For this project:** the feeling step is offered, labelled weak.

### [4] Schuenemann et al. (2022), *Frontiers in Psychology* — randomized trial
- Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC8980531/ · **Access:** full text (results and limitations)
- **Sample:** 148 students, 9-week online emotion-regulation training. **Comparison:** waiting list.
- **Finding:** procrastination fell more than on the waiting list (difference between within-group effects d = .55).
- **Limits:** no active control, no later follow-up; the authors ask for replication.
- **Strength:** mixed. **For this project:** a short "name the feeling, start anyway" step is a *much* smaller dose than was tested.

### [5] Pietruch et al. (2026), *Behaviour Research and Therapy* — how CBT works
- Link: https://pubmed.ncbi.nlm.nih.gov/42424684/ · **Access:** abstract only
- **Sample:** 459 people pooled from two trials.
- **Finding:** higher task value and proactive control came before less procrastination. People with more emotion-regulation difficulty benefited more.
- **Limits:** secondary analysis.
- **Strength:** mixed. **For this project:** supports a "why this matters to me" prompt.

## Closest to what this project builds

### [25] Åsberg, Löf & Bendtsen (2024), *Internet Interventions* — single-session digital tool, **no clear effect**
- Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC11016779/ · **Access:** full text (methods, results, discussion)
- **Sample:** 2,209 Swedish students. **Comparison:** only seeing their own score. **Follow-up:** 2 months.
- **Finding:** no marked difference (standardised effect −.03 [−.095, .033]).
- **Limits:** about half did not answer at follow-up; the control group also received feedback.
- **Participants said** they had trouble turning advice into action without ongoing support.
- **Strength:** strong warning. **For this project:** advice pages are not enough. The tool must end in a concrete plan and come back later to ask what happened.

### [26] Eckert et al. (2018), *Frontiers in Psychology* — two-week online training
- Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC6042057/ · **Access:** full text (results)
- **Sample:** 161 students. **Comparison:** waiting list. **Follow-up:** 8 weeks.
- **Finding:** with daily text messages d = .57 [.18, .96]; **without them d = .29, and the interval includes zero**.
- **Limits:** 34.8% had dropped out by the final follow-up; self-report; waiting-list comparison.
- **Strength:** mixed. **For this project:** reminders and follow-up may matter more than content. This app has no push reminders, which is a real limit.

## Talks (transcripts read in full)

Talks explain ideas; they are not counted as evidence of effect.

| # | Talk | Speaker | Used for | Caution |
|---|---|---|---|---|
| T1 | [Teaching Talk: Helping Students Who Procrastinate](https://www.youtube.com/watch?v=tqeL12xitMo) (59 min; uploaded 2022-11-15, recording date unclear) | Tim Pychyl, then psychology faculty, Carleton University | Delay is not always procrastination; vague goals feel like "tomorrow", concrete ones like "today"; if-then plans; boredom, frustration and resentment go with delay | This is a re-upload by another channel. It presents willpower as a limited resource, an idea now widely disputed, so the app does not use it. |
| T2 | [Here's the real reason you procrastinate](https://www.youtube.com/watch?v=xTEPNxx0MsA), TEDxNewcastle (15 min; uploaded 2023-01-01) | Fuschia Sirois, psychology professor | Procrastination as avoiding a feeling; task meaning; no blame | Says self-compassion is *effective* for reducing procrastination. The papers above support a link, not yet that conclusion. |
| T3 | [Self Worth Theory](https://www.youtube.com/watch?v=52lZmIafep4), TEDxPrincetonU (21 min; uploaded 2017-12-20) | Nic Voge, Princeton University learning centre | Fear of failing as self-protection; tiny first steps | Speaker is a learning specialist, not a psychology researcher; the talk gives no data. |
| T4 | [Interview on WOOP](https://www.youtube.com/watch?v=f9RzrFVYVJc) (51 min; uploaded 2025-02-05) | Gabriele Oettingen, psychology professor, New York University and Hamburg | The order matters: outcome first, then the inner obstacle; "if obstacle, then action" | A podcast interview, not a lecture, with the method's own developer. |

**Tried and not used** because no transcript was available: `mhFQA998WiA` and `5efBJgoMZKM` (other copies of T1),
`Rrjc8Y6ZT28` (American Psychological Association interview with Sirois) and `FsvWs65qarc` (Oettingen).
`Sl5fp6iKOII` turned out to be the same lecture as T1.

## Has it been replicated?

| Technique | Replication |
|---|---|
| If-then plans | Yes, across hundreds of tests in many areas. For academic procrastination, the one direct test found nothing [11]. |
| Mental contrasting with a plan | Yes for goals in general (24 effects) [12]. The small academic procrastination trial [14] has no replication that I found. |
| Small steps | No direct replication of the field experiment [15] found in this search. |
| Self-compassion | The link appeared in four samples [17]. No replicated experiment on procrastination found. |
| CBT | Yes, several separate trials favour it over waiting lists [19, 23, 24]. |
| Emotion-regulation training | Two trials by overlapping authors [3, 4]. No independent replication found. |
| Evenly spaced deadlines | Replication failed [16]. |

## Existing tools

Licence and last activity come from the GitHub API on 25 December 2026.

| Tool | What it does | Licence | Last push | What it lacks for this problem |
|---|---|---|---|---|
| [Super Productivity](https://github.com/super-productivity/super-productivity) | To-do list, time tracking, day planner; offline, no account | MIT | 2026-12-25 | Organises tasks; does not ask why one is being avoided |
| [Habitica](https://github.com/HabitRPG/habitica) | Habits as a role-playing game | GPL-3.0 code, CC BY-NC-SA assets | 2026-12-21 | Built for repeated habits and rewards, not one avoided task; needs a server |
| [Loop Habit Tracker](https://github.com/iSoron/uhabits) | Habit charts and streaks on Android | GPL-3.0 | 2026-10-22 | Habits and streaks, no planning help |
| [OpenHabitTracker](https://github.com/Jinjinov/OpenHabitTracker) (formerly ididit!) | Notes, tasks and habits without streaks | GPL-3.0 | 2026-12-24 | Good no-streak idea; no obstacle or evidence step |
| [Keystone](https://github.com/amogh-code/keystone-habits) | Games that teach habits and end in one if-then plan; cites 20 studies | MIT | 2026-12-23 | Closest in spirit. About habits, takes around 30 minutes, no log of whether you started |
| [Goblin Tools](https://goblin.tools/About) | Splits tasks into steps with AI | Proprietary | Active website | Needs the internet and AI models; shows no evidence |
| [WOOP](https://woopmylife.org/en/home) | Guided wish, outcome, obstacle, plan | No open licence found | Active website | One method for every situation |

Small GitHub projects that pair "procrastination" with Streamlit exist, but the ones found are mostly
AI or machine-learning demos with no licence.

**Gap:** none of the tools reviewed starts from *what makes this task hard*, shows how strong the evidence is,
ends in one plan, and later asks without judgement whether it was started.

## Questionnaires

None are used. Licence terms for the Pure and Irrational Procrastination Scales were not stated in anything I
found, and I could not confirm terms for the Self-Compassion Scale. The app has its own plain-language obstacle
list. **That list is not a validated scale, produces no score and measures nothing.**

## What was kept

| Candidate | Decision |
|---|---|
| If-then plans | **Keep** as the core that every plan ends in |
| Mental contrasting | **Keep** when the reward feels far away or the task feels pointless |
| Small steps | **Keep**, labelled weak-to-mixed |
| Self-compassion | **Keep as a short optional opening**, labelled weak; also shapes the tone |
| CBT / emotion regulation | **Borrow two small elements** (name the feeling and start anyway; test a worrying prediction). Not called CBT in the app |
| Self-set deadlines, Pomodoro, streaks, willpower tips | **Leave out**: failed replication, no advantage found, or risk of pressure |

## Not tested by anyone

**The matching itself** (for example "worry → name the feeling") is a design rule made for this project. No source
above tested matching a technique to an obstacle. The app and the README both say so.
