"""First Step: the Streamlit interface. Rules live in firststep/, wording about techniques in the YAML file."""
import re
from datetime import datetime

import streamlit as st

from firststep import content as content_file
from firststep import history, plans, storage

PAGES = ["Make a plan", "Check in", "History", "Evidence", "Your data", "Help"]
STRENGTH_TEXT = {
    "strong": "Evidence: strong",
    "mixed": "Evidence: mixed",
    "weak": "Evidence: weak",
}
OUTCOME_TEXT = {None: "Not recorded", "started": "Started", "not_yet": "Not yet", "changed": "Plans changed"}


def safe(text):
    """Show the user's words exactly as typed, not as Markdown."""
    return re.sub(r"([\\`*_{}\[\]()#+\-.!|>~$:<&@/])", r"\\\1", text)


def local_date(iso_text):
    try:
        moment = datetime.fromisoformat(iso_text).astimezone()
    except (TypeError, ValueError):
        return "Unknown date"
    return f"{moment.day} {moment:%B %Y, %H:%M}"


def forget_current_plan():
    """Clear the plan that is still on screen, so that deleted text does not stay visible."""
    for key in ("saved_plan", "task", "obstacle"):
        st.session_state.pop(key, None)


def show_sources(content, item):
    for source_id in item["sources"]:
        source = content["sources"][source_id]
        st.markdown(f"- [{source['citation']}]({source['url']})")


def show_plan(row):
    st.markdown(f"**{safe(row['plan'])}**")
    if row["backup_plan"]:
        st.markdown(f"Backup: {safe(row['backup_plan'])}")


# Pages


def page_plan(content, store):
    saved = st.session_state.get("saved_plan")
    if saved:
        st.header("Your plan")
        with st.container(border=True):
            st.markdown(f"Task: {safe(saved['task'])}")
            show_plan(saved)
        st.write(
            "Read the plan once to yourself and picture the moment it describes. "
            "In studies, plans that people rehearsed worked a little better."
        )
        st.write("It is saved on this computer. When the moment has passed, open **Check in** to note what happened.")
        if st.button("Make another plan"):
            forget_current_plan()
            st.rerun()
        return

    st.header("What are you putting off?")
    task = st.text_input("One task", max_chars=plans.MAX_TASK, placeholder="write the introduction of my report", key="task")
    obstacles = content["obstacles"]
    obstacle_id = st.radio(
        "What makes it hardest right now?",
        list(obstacles),
        index=None,
        format_func=lambda key: obstacles[key]["label"],
        key="obstacle",
    )
    if obstacle_id is None:
        st.caption("Choose the closest one. It is only used to suggest a technique.")
        return

    obstacle, technique = plans.match(content, obstacle_id)
    with st.container(border=True):
        st.subheader(technique["name"])
        st.write(technique["summary"])
        st.write(technique["how"])
        st.markdown(f"**Why this one?** {obstacle['why']}")
        st.markdown(f"**{STRENGTH_TEXT[technique['strength']]}.** {technique['evidence_note']}")
        show_sources(content, technique)
        st.caption("Pairing this technique with your answer is our design choice. No study has tested the pairing.")

    with st.form("plan"):
        answers = {}
        for prompt in technique["prompts"]:
            answers[prompt["id"]] = st.text_input(
                f"{prompt['label']} (optional)",
                max_chars=plans.MAX_TEXT,
                placeholder=prompt["placeholder"],
                key=f"answer_{technique['id']}_{prompt['id']}",
            )
        first_step = st.text_input(
            "What is a first step you could do in about five minutes?",
            max_chars=plans.MAX_TEXT,
            placeholder="open the document and write one rough sentence",
            key="first_step",
        )
        cue = st.text_input(
            "When and where will you do it? Finish the sentence: If…",
            max_chars=plans.MAX_TEXT,
            placeholder="I finish breakfast and sit at my desk, or: it is 9:00 and I am in the library",
            key="cue",
        )
        core = content["core_plan"]
        links = ", ".join(f"[source {n}]({content['sources'][key]['url']})" for n, key in enumerate(core["sources"], 1))
        st.caption(
            f"This becomes an if-then plan. {STRENGTH_TEXT[core['strength']]}. Small average effect in studies ({links})."
        )
        backup_cue = backup_action = ""
        if "backup" in technique:
            backup = technique["backup"]
            backup_cue = st.text_input(
                f"{backup['cue_label']} (optional)",
                max_chars=plans.MAX_TEXT,
                placeholder=backup["cue_placeholder"],
                key=f"backup_cue_{technique['id']}",
            )
            backup_action = st.text_input(
                f"{backup['action_label']} (optional)",
                max_chars=plans.MAX_TEXT,
                placeholder=backup["action_placeholder"],
                key=f"backup_action_{technique['id']}",
            )
        submitted = st.form_submit_button("Save my plan", type="primary")

    if submitted:
        try:
            plan = plans.build(content, task, obstacle_id, first_step, cue, answers, backup_cue, backup_action)
        except plans.PlanError as error:
            st.error(str(error))
            return
        store.save(plan)
        st.session_state["saved_plan"] = plan
        st.rerun()


def page_check_in(content, store):
    st.header("How did it go?")
    message = st.session_state.pop("check_in_message", None)
    if message:
        st.info(message)
    rows = [row for row in store.all() if history.is_open(row)]
    if not rows:
        st.write("There is nothing to check in. Plans you make will appear here.")
        return
    st.write("Any answer is useful, and there is no deadline.")
    replies = {
        "started": "Noted that you started. Starting counts, even if the task is not finished.",
        "not_yet": "Noted. That can mean the step was too big or the moment didn't fit. "
        "The plan stays here, and you can write a new one with a smaller step.",
        "changed": "Noted. Plans change, and this one is closed.",
    }
    for row in rows:
        with st.container(border=True):
            st.markdown(f"Task: {safe(row['task'])}")
            show_plan(row)
            st.caption(f"Written {local_date(row['created_at'])}")
            note = st.text_input(
                "Anything you noticed? (optional)",
                value=row["outcome_note"],
                max_chars=plans.MAX_TEXT,
                key=f"note_{row['id']}",
            )
            columns = st.columns(3)
            for column, (outcome, label) in zip(
                columns, [("started", "I started"), ("not_yet", "Not yet"), ("changed", "Plans changed")]
            ):
                if column.button(label, key=f"{outcome}_{row['id']}"):
                    store.record(row["id"], outcome, plans.clean(note)[: plans.MAX_TEXT])
                    st.session_state["check_in_message"] = replies[outcome]
                    st.rerun()


def page_history(content, store):
    st.header("History")
    rows = store.all()
    if not rows:
        st.write("Your plans will appear here.")
        return
    for line in history.observations(rows):
        st.write(safe(line))
    st.caption(
        "These are counts of your own entries. They don't show that a technique caused anything: "
        "the tasks, the days and what you chose to record all differ."
    )
    for row in rows:
        with st.expander(f"{safe(row['task'])} · {OUTCOME_TEXT.get(row['outcome'], 'Not recorded')}"):
            show_plan(row)
            st.markdown(f"What made it hard: {safe(row['obstacle_label'])}")
            st.markdown(f"Technique: {safe(row['technique_name'])}")
            for label, answer in row["answers"].items():
                st.markdown(f"{safe(label)} {safe(answer)}")
            if row["outcome_note"]:
                st.markdown(f"Your note: {safe(row['outcome_note'])}")
            st.caption(f"Written {local_date(row['created_at'])}")
            if st.button("Delete this plan", key=f"delete_{row['id']}"):
                store.delete(row["id"])
                forget_current_plan()
                st.rerun()


def page_evidence(content, store):
    st.header("Evidence")
    st.write(
        "The effects behind these techniques are mostly small, and results differ between people and studies. "
        "The largest trial we found of a one-off digital tool for procrastination, with 2,209 students, "
        "[found no clear effect](https://pmc.ncbi.nlm.nih.gov/articles/PMC11016779/). "
        "This app itself has not been tested in a study."
    )
    for item in [content["core_plan"], *content["techniques"].values()]:
        with st.container(border=True):
            st.subheader(item["name"])
            st.markdown(f"**{STRENGTH_TEXT[item['strength']]}.** {item['evidence_note']}")
            show_sources(content, item)
    st.caption(
        "Strong: several good studies agree. Mixed: there is support, but it is small, uneven, disputed or indirect. "
        "Weak: plausible, with little direct evidence for procrastination. Full notes are in docs/research.md."
    )


def page_data(content, store):
    st.header("Your data")
    if st.session_state.pop("deleted_message", False):
        st.info("Everything was deleted from this computer. Files you exported earlier are not affected.")
    st.write("Your entries stay in one file on this computer. There is no account, and the app sends them nowhere.")
    st.code(str(store.path), language=None)
    rows = store.all()
    copies = store.damaged_copies()

    st.subheader("Export")
    if rows:
        columns = st.columns(2)
        columns[0].download_button(
            "Export as JSON", storage.to_json(rows), "firststep-export.json", "application/json"
        )
        columns[1].download_button(
            "Export as CSV", storage.to_csv(rows), "firststep-export.csv", "text/csv"
        )
    else:
        st.write("There are no entries to export.")

    st.subheader("Delete")
    if copies:
        st.write("Copies of a damaged database are also stored, and will be deleted too:")
        st.code("\n".join(item.name for item in copies), language=None)
    st.write("This removes every entry at once and cannot be undone. Export first if you want to keep a copy.")
    if st.button("Delete everything", disabled=not rows and not copies):
        store.delete_everything()
        forget_current_plan()
        st.session_state.pop("recovered_to", None)
        st.session_state["deleted_message"] = True
        st.rerun()


def page_help(content, store):
    st.header("Help")
    st.subheader("If you may be in danger")
    st.markdown(
        "If you or someone else may be in danger, contact your local emergency services now. "
        "You can also reach a crisis line. [findahelpline.com](https://findahelpline.com/) lists lines by country "
        "(an outside website, so it needs the internet)."
    )
    st.write("This app cannot notice a crisis, and nobody reads what you write here.")
    st.subheader("When to talk to a professional")
    st.write(
        "Consider talking to a doctor, a psychologist or your university counselling service if difficulties have "
        "lasted for weeks, keep coming back, or get in the way of daily life, study, work, sleep or relationships. "
        "Putting things off can go along with anxiety, low mood, attention difficulties or exhaustion, and a "
        "professional can look at the whole picture with you."
    )
    st.subheader("What this app is")
    st.write(
        "First Step is a self-help tool for everyday tasks. It is not therapy, it does not diagnose anything, "
        "and it does not score or label you."
    )
    st.subheader("If a plan didn't work")
    st.write(
        "Try a smaller step, a clearer moment, or a different answer to what makes the task hard. "
        "Sometimes delaying is also the right choice, for example when you need rest or more information."
    )


def main():
    st.set_page_config(page_title="First Step", layout="centered")
    st.title("First Step")
    page = st.radio("Page", PAGES, horizontal=True, label_visibility="collapsed", key="page")

    # Streamlit forgets a field when its page is left. This keeps the first two answers.
    for key in ("task", "obstacle"):
        if key in st.session_state:
            st.session_state[key] = st.session_state[key]

    if st.get_option("browser.gatherUsageStats") or st.get_option("server.address") != "localhost":
        st.warning(
            "The privacy settings were not loaded. Please stop the app and start it from the project folder "
            "with: streamlit run app.py"
        )

    store = storage.Store()
    try:
        content = content_file.load()
        store.all()  # opens the file now, so that recovery is reported before anything else
        if store.recovered_to:
            st.session_state["recovered_to"] = str(store.recovered_to)
        if st.session_state.get("recovered_to"):
            st.warning("Your saved entries could not be read, so the app started with a new, empty file. The old file was kept:")
            st.code(st.session_state["recovered_to"], language=None)
            if st.button("Dismiss"):
                del st.session_state["recovered_to"]
                st.rerun()
        {
            "Make a plan": page_plan,
            "Check in": page_check_in,
            "History": page_history,
            "Evidence": page_evidence,
            "Your data": page_data,
            "Help": page_help,
        }[page](content, store)
    except storage.StorageError as error:
        st.error(f"{error} Your entries were not changed.")
    except content_file.ContentError as error:
        st.error(f"{error}")

    st.divider()
    st.caption(
        "A self-help tool for everyday tasks, not therapy or diagnosis. "
        "If things feel heavy or don't improve, open **Help** at the top of the page."
    )


main()
