from __future__ import annotations

from datetime import date

import streamlit as st


st.set_page_config(
    page_title="BuildFlow AI",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


st.markdown(
    """
    <style>
    :root {
        --ink: #0b1220;
        --muted: #61708a;
        --line: #e5dfda;
        --soft: #faf9f8;
        --orange: #ff850b;
        --green: #00a94f;
        --red: #ff3b3f;
        --yellow: #ffd66b;
    }

    html, body, [data-testid="stAppViewContainer"] {
        background: #f4f3f1;
        color: var(--ink);
        font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    [data-testid="stHeader"], [data-testid="stToolbar"], footer {
        display: none;
    }

    .block-container {
        max-width: 1740px;
        padding: 28px 64px 48px;
    }

    div[data-testid="stRadio"] {
        display: flex;
        justify-content: center;
        margin-bottom: 28px;
    }

    div[data-testid="stRadio"] > label {
        display: none;
    }

    div[data-testid="stRadio"] [role="radiogroup"] {
        gap: 8px;
        padding: 8px;
        border: 1px solid var(--line);
        border-radius: 999px;
        background: white;
        box-shadow: 0 12px 28px rgba(15, 23, 42, 0.08);
    }

    div[data-testid="stRadio"] [role="radio"] {
        border-radius: 999px;
        padding: 8px 16px;
        color: var(--muted);
        font-size: 18px;
    }

    .hero {
        text-align: center;
        margin: 0 0 42px;
    }

    .hero h1 {
        font-size: clamp(46px, 4vw, 72px);
        line-height: 1;
        margin: 0 0 22px;
        font-weight: 900;
        letter-spacing: 0;
    }

    .hero p {
        font-size: 28px;
        color: var(--muted);
        margin: 0;
    }

    .shell {
        background: white;
        border: 1px solid var(--line);
        border-radius: 22px;
        box-shadow: 0 22px 45px rgba(15, 23, 42, 0.08);
        padding: 0;
        overflow: hidden;
    }

    .shell-header {
        border-bottom: 1px solid var(--line);
        padding: 28px 36px;
        margin: -1px -1px 28px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 24px;
    }

    .title-row {
        display: flex;
        align-items: center;
        gap: 18px;
    }

    .back-text {
        font-size: 22px;
        font-weight: 900;
        margin-right: 14px;
    }

    .logo {
        width: 64px;
        height: 64px;
        border-radius: 16px;
        display: inline-grid;
        place-items: center;
        background: var(--orange);
        color: white;
        font-size: 31px;
        box-shadow: 0 8px 18px rgba(255, 133, 11, 0.2);
    }

    .app-title {
        font-size: 34px;
        font-weight: 900;
        margin: 0;
    }

    .subtitle {
        margin-top: 4px;
        color: var(--muted);
        font-size: 21px;
    }

    .section-title {
        color: var(--muted);
        font-size: 24px;
        font-weight: 900;
        letter-spacing: .04em;
        margin: 18px 0 18px;
        text-transform: uppercase;
    }

    .metric-card {
        border: 1px solid var(--line);
        border-radius: 18px;
        background: var(--soft);
        padding: 26px;
        min-height: 178px;
    }

    .metric-green { background: #e5f7ed; color: var(--green); border-color: #d5eee0; }
    .metric-orange { background: #fff0e6; color: #ff6b00; border-color: #ffe1cc; }
    .metric-gray { background: #edeff2; color: #61708a; border-color: #e5e7eb; }
    .metric-red { background: #ffeceb; color: var(--red); border-color: #ffbab9; }

    .metric-number {
        font-size: 44px;
        font-weight: 900;
        margin: 18px 0 2px;
    }

    .metric-label {
        color: var(--muted);
        font-size: 24px;
    }

    .green { color: var(--green); }
    .red { color: var(--red); }
    .orange { color: #ff6b00; }
    .muted { color: var(--muted); }

    .project-card, .update-card, .mini-card {
        border: 1px solid var(--line);
        border-radius: 18px;
        background: white;
        padding: 22px;
        margin-bottom: 16px;
    }

    .update-card {
        background: #fafafa;
        display: grid;
        grid-template-columns: 62px 1fr;
        gap: 18px;
        align-items: center;
    }

    .update-card.highlight {
        border: 3px solid var(--yellow);
        background: white;
    }

    .avatar {
        width: 58px;
        height: 58px;
        border-radius: 50%;
        display: grid;
        place-items: center;
        font-weight: 900;
        font-size: 20px;
    }

    .avatar-red { background: #ffe6e6; color: var(--red); }
    .avatar-orange { background: #fff2de; color: #ff6b00; }
    .avatar-green { background: #e7f8ed; color: var(--green); }
    .avatar-cream { background: #fff7e8; color: var(--muted); }

    .item-title {
        font-size: 26px;
        font-weight: 900;
        margin-bottom: 8px;
    }

    .item-text {
        font-size: 21px;
        color: var(--muted);
        line-height: 1.4;
    }

    .pill {
        display: inline-block;
        border-radius: 999px;
        padding: 8px 14px;
        font-size: 17px;
        font-weight: 900;
    }

    .pill-green { background: #e4f8ec; color: var(--green); }
    .pill-red { background: #ffe8e8; color: var(--red); }
    .pill-orange { background: #fff0e6; color: #ff6b00; }
    .pill-gray { background: #f0eeee; color: var(--muted); }
    .pill-yellow { background: #fff4d8; color: #c78000; }

    div.stButton > button {
        border-radius: 13px;
        font-weight: 900;
        border: 1px solid var(--line);
        min-height: 42px;
    }

    div.stButton > button[kind="primary"] {
        background: var(--orange);
        border-color: var(--orange);
        box-shadow: 0 8px 14px rgba(255, 133, 11, 0.22);
    }

    div[data-testid="stForm"] {
        border: 1px solid var(--line);
        border-radius: 18px;
        background: white;
        padding: 18px 20px;
        box-shadow: 0 18px 30px rgba(15, 23, 42, 0.06);
    }

    @media (max-width: 900px) {
        .block-container { padding: 18px 12px 32px; }
        .shell-header { flex-direction: column; align-items: flex-start; }
        .hero p { font-size: 20px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def init_state() -> None:
    if "projects" not in st.session_state:
        st.session_state.projects = [
            {
                "id": "harbor",
                "name": "Harbor View Apartments",
                "subtitle": "Waterfront residential development",
                "location": "Berlin",
                "start": "Dec 11",
                "status": "Active",
            },
            {
                "id": "tech",
                "name": "Tech Park Building A",
                "subtitle": "Commercial construction phase 1",
                "location": "Berlin",
                "start": "Nov 1",
                "status": "Active",
            },
        ]

    if "workers" not in st.session_state:
        st.session_state.workers = [
            {"id": "dmitri", "name": "Dmitri Petrov", "role": "Carpenter",
                "status": "Working", "project_id": None, "station": ""},
            {"id": "miroslav", "name": "Miroslav Novak", "role": "Electrician",
                "status": "Sick", "project_id": None, "station": ""},
            {"id": "luka", "name": "Luka Babic", "role": "HVAC Technician",
                "status": "Working", "project_id": "tech", "station": "Floor 3"},
            {"id": "marko", "name": "Marko Jovic", "role": "General Labor",
                "status": "Sick", "project_id": None, "station": ""},
            {"id": "petar", "name": "Petar Simic", "role": "Foreman",
                "status": "Working", "project_id": "harbor", "station": "Exterior"},
            {"id": "ivan", "name": "Ivan Kovac", "role": "Plumber",
                "status": "Working", "project_id": "harbor", "station": "Floor 1"},
            {"id": "pavel", "name": "Pavel Horvat", "role": "Painter",
                "status": "Working", "project_id": "harbor", "station": "Floor 2"},
            {"id": "anton", "name": "Anton Kowalski", "role": "Electrician",
                "status": "Working", "project_id": "tech", "station": "Floor 3"},
        ]

    if "tasks" not in st.session_state:
        st.session_state.tasks = [
            {"id": "t1", "title": "Install electrical wiring Floor 3", "project_id": "tech",
                "assignee_id": "anton", "notes": "Completed ahead of schedule", "status": "Completed"},
            {"id": "t2", "title": "Replace broken window", "project_id": "harbor",
                "assignee_id": None, "notes": "Created from photo report", "status": "In Progress"},
            {"id": "t3", "title": "Install HVAC ducts", "project_id": "tech",
                "assignee_id": "luka", "notes": "Add note", "status": "In Progress"},
            {"id": "t4", "title": "Fix bathroom leak", "project_id": "harbor",
                "assignee_id": "ivan", "notes": "Created from worker report", "status": "Not Started"},
            {"id": "t5", "title": "Paint hallway walls", "project_id": "tech",
                "assignee_id": "pavel", "notes": "Waiting for primer to dry", "status": "In Progress"},
        ]

    if "issues" not in st.session_state:
        st.session_state.issues = [
            {"id": "i1", "title": "Flooding issue at the Vienna site", "project_id": None, "reported_by": "System",
                "assigned_to": None, "priority": "Medium", "status": "Open", "notes": "Help is on the way."},
            {"id": "i2", "title": "Concrete quality concern", "project_id": "tech", "reported_by": "Nikolai Popov",
                "assigned_to": None, "priority": "High", "status": "Open", "notes": "Needs manager review."},
            {"id": "i3", "title": "Missing materials - steel beams", "project_id": "harbor", "reported_by": "Stefan Marinov",
                "assigned_to": None, "priority": "Medium", "status": "Open", "notes": "Supplier confirmation pending."},
        ]

    st.session_state.setdefault("page", "Dashboard")
    st.session_state.setdefault("selected_project", "harbor")
    st.session_state.setdefault("panel", None)
    st.session_state.setdefault("detail", None)
    st.session_state.setdefault("prefill_worker", None)
    st.session_state.setdefault("prefill_project", None)


def project_name(project_id: str | None) -> str:
    if project_id is None:
        return "Unassigned"
    return next((p["name"] for p in st.session_state.projects if p["id"] == project_id), "Unknown project")


def worker_name(worker_id: str | None) -> str:
    if worker_id is None:
        return "Assign"
    return next((w["name"] for w in st.session_state.workers if w["id"] == worker_id), "Unknown worker")


def make_id(name: str) -> str:
    base = "".join(ch.lower() if ch.isalnum()
                   else "-" for ch in name).strip("-")
    existing = {item["id"]
                for item in st.session_state.projects + st.session_state.workers}
    candidate = base or "item"
    suffix = 2
    while candidate in existing:
        candidate = f"{base}-{suffix}"
        suffix += 1
    return candidate


def set_page(page: str, project_id: str | None = None) -> None:
    st.session_state.page = page
    if project_id:
        st.session_state.selected_project = project_id
    st.session_state.panel = None
    st.session_state.detail = None
    st.rerun()


def open_panel(panel: str, worker_id: str | None = None, project_id: str | None = None) -> None:
    st.session_state.panel = panel
    st.session_state.prefill_worker = worker_id
    st.session_state.prefill_project = project_id
    st.session_state.detail = None


def open_detail(kind: str, item_id: str) -> None:
    st.session_state.detail = {"kind": kind, "id": item_id}
    st.session_state.panel = None


def status_pill(status: str) -> str:
    classes = {
        "Working": "pill-green",
        "Sick": "pill-red",
        "Completed": "pill-green",
        "In Progress": "pill-orange",
        "Not Started": "pill-gray",
        "Open": "pill-red",
        "Closed": "pill-green",
        "High": "pill-red",
        "Medium": "pill-yellow",
        "Low": "pill-green",
        "Active": "pill-green",
    }
    return f'<span class="pill {classes.get(status, "pill-gray")}">{status}</span>'


def shell_header(title: str, subtitle: str | None = None, back: bool = False) -> None:
    back_html = '<span class="back-text">‹ Back</span>' if back else ""
    subtitle_html = f'<div class="subtitle">{subtitle}</div>' if subtitle else ""
    st.html(
        f"""
        <div class="shell-header">
            <div class="title-row">
                {back_html}
                <div class="logo">🏗️</div>
                <div>
                    <div class="app-title">{title}</div>
                    {subtitle_html}
                </div>
            </div>
        </div>
        """
    )


def title_block(title: str, subtitle: str | None = None) -> None:
    subtitle_html = f'<div class="subtitle">{subtitle}</div>' if subtitle else ""
    st.html(
        f"""
        <div class="title-row" style="padding:14px 0 18px;">
            <div class="logo">🏗️</div>
            <div>
                <div class="app-title">{title}</div>
                {subtitle_html}
            </div>
        </div>
        """
    )


def metric_card(icon: str, number: int, label: str, detail: str = "", variant: str = "") -> None:
    st.html(
        f"""
        <div class="metric-card {variant}">
            <div style="font-size:31px;">{icon}</div>
            <div class="metric-number">{number}</div>
            <div class="metric-label">{label}</div>
            <div class="muted" style="font-size:18px;">{detail}</div>
        </div>
        """
    )


def render_action_panel() -> None:
    panel = st.session_state.panel
    if not panel:
        return

    st.divider()

    if panel == "create_project":
        with st.form("create_project_form", clear_on_submit=True):
            st.subheader("Create Project")
            name = st.text_input(
                "Project name", placeholder="New residential tower")
            subtitle = st.text_input(
                "Description", placeholder="Short project description")
            location = st.text_input("Location", value="Berlin")
            start = st.date_input("Start date", value=date.today())
            submitted = st.form_submit_button("Create Project", type="primary")

        if submitted and name:
            project_id = make_id(name)
            st.session_state.projects.append(
                {
                    "id": project_id,
                    "name": name,
                    "subtitle": subtitle or "New construction project",
                    "location": location or "Unspecified",
                    "start": start.strftime("%b %d"),
                    "status": "Active",
                }
            )
            st.success(f"{name} created.")
            set_page("Project Detail", project_id)

    elif panel == "add_worker":
        project_options = {"Unassigned": None}
        project_options.update({p["name"]: p["id"]
                               for p in st.session_state.projects})
        default_project = st.session_state.prefill_project
        default_project_name = next((name for name, pid in project_options.items(
        ) if pid == default_project), "Unassigned")

        with st.form("add_worker_form", clear_on_submit=True):
            st.subheader("Add Worker")
            name = st.text_input("Worker name", placeholder="Alex Morgan")
            role = st.text_input("Role", placeholder="Carpenter")
            status = st.selectbox("Status", ["Working", "Sick"])
            project = st.selectbox("Assign to project", list(
                project_options), index=list(project_options).index(default_project_name))
            station = st.text_input("Station", placeholder="Floor 2")
            submitted = st.form_submit_button("Add Worker", type="primary")

        if submitted and name and role:
            st.session_state.workers.append(
                {
                    "id": make_id(name),
                    "name": name,
                    "role": role,
                    "status": status,
                    "project_id": project_options[project],
                    "station": station,
                }
            )
            st.success(f"{name} added.")
            st.session_state.panel = None
            st.rerun()

    elif panel == "assign_worker":
        worker_options = {w["name"]: w["id"] for w in st.session_state.workers}
        project_options = {p["name"]: p["id"]
                           for p in st.session_state.projects}
        pre_worker = st.session_state.prefill_worker
        pre_project = st.session_state.prefill_project
        worker_index = list(worker_options.values()).index(
            pre_worker) if pre_worker in worker_options.values() else 0
        project_index = list(project_options.values()).index(
            pre_project) if pre_project in project_options.values() else 0

        with st.form("assign_worker_form"):
            st.subheader("Assign Worker")
            worker = st.selectbox("Worker", list(
                worker_options), index=worker_index)
            project = st.selectbox("Project", list(
                project_options), index=project_index)
            station = st.text_input("Station", placeholder="Floor 1 / Zone B")
            submitted = st.form_submit_button("Assign Worker", type="primary")

        if submitted:
            for item in st.session_state.workers:
                if item["id"] == worker_options[worker]:
                    item["project_id"] = project_options[project]
                    item["station"] = station or item["station"]
                    item["status"] = "Working"
            st.success(f"{worker} assigned to {project}.")
            st.session_state.panel = None
            st.rerun()

    elif panel == "add_task":
        project_options = {p["name"]: p["id"]
                           for p in st.session_state.projects}
        worker_options = {"Unassigned": None}
        worker_options.update(
            {w["name"]: w["id"] for w in st.session_state.workers if w["status"] == "Working"})

        with st.form("add_task_form", clear_on_submit=True):
            st.subheader("Add Task")
            title = st.text_input(
                "Task", placeholder="Install temporary lighting")
            project = st.selectbox("Project", list(project_options))
            assignee = st.selectbox("Assignee", list(worker_options))
            notes = st.text_area(
                "Notes", placeholder="Add context from site chat")
            submitted = st.form_submit_button("Add Task", type="primary")

        if submitted and title:
            st.session_state.tasks.append(
                {
                    "id": f"t{len(st.session_state.tasks) + 1}",
                    "title": title,
                    "project_id": project_options[project],
                    "assignee_id": worker_options[assignee],
                    "notes": notes or "Created by site manager",
                    "status": "Not Started",
                }
            )
            st.success(f"Task added: {title}.")
            st.session_state.panel = None
            st.rerun()

    elif panel == "add_issue":
        project_options = {"Unassigned": None}
        project_options.update({p["name"]: p["id"]
                               for p in st.session_state.projects})

        with st.form("add_issue_form", clear_on_submit=True):
            st.subheader("Add Issue")
            title = st.text_input(
                "Issue", placeholder="Blocked access near Zone C")
            project = st.selectbox("Project", list(project_options))
            priority = st.selectbox("Priority", ["Medium", "High", "Low"])
            notes = st.text_area("Notes")
            submitted = st.form_submit_button("Add Issue", type="primary")

        if submitted and title:
            st.session_state.issues.append(
                {
                    "id": f"i{len(st.session_state.issues) + 1}",
                    "title": title,
                    "project_id": project_options[project],
                    "reported_by": "Site manager",
                    "assigned_to": None,
                    "priority": priority,
                    "status": "Open",
                    "notes": notes or "Created from dashboard.",
                }
            )
            st.success(f"Issue added: {title}.")
            st.session_state.panel = None
            st.rerun()


def render_detail_panel() -> None:
    detail = st.session_state.detail
    if not detail:
        return

    st.divider()
    kind = detail["kind"]
    item_id = detail["id"]

    if kind == "update":
        updates = {
            "u1": ("System", "Issue reported via API", "Flooding issue at the Vienna site. Help is on the way.", "136d ago"),
            "u2": ("Miroslav Novak", "Worker availability", "Miroslav called in sick. Reassign electrical checks if needed.", "144d ago"),
            "u3": ("Anton Kowalski", "Task completed", "Install electrical wiring Floor 3 was completed from a voice message.", "144d ago"),
            "u4": ("Bob", "AI task created", "Fix bathroom leak was created from Stefan's voice message.", "144d ago"),
        }
        author, title, body, time = updates[item_id]
        st.info(f"{title} by {author} · {time}")
        st.write(body)

    if kind == "worker":
        worker = next(
            w for w in st.session_state.workers if w["id"] == item_id)
        st.subheader(worker["name"])
        st.write(f"Role: {worker['role']}")
        st.write(f"Status: {worker['status']}")
        st.write(f"Project: {project_name(worker['project_id'])}")
        st.write(f"Station: {worker['station'] or 'Not assigned'}")

    if kind == "project":
        project = next(
            p for p in st.session_state.projects if p["id"] == item_id)
        set_page("Project Detail", project["id"])

    if kind == "invoice":
        st.success("Invoice draft created for the completed project.")
        st.write(
            "Labor, materials, and issue resolution notes were grouped into a draft invoice.")

    if st.button("Close details"):
        st.session_state.detail = None
        st.rerun()


def top_nav() -> None:
    page = st.radio(
        "View",
        ["Dashboard", "Workers", "Tasks", "Issues", "Project Detail"],
        index=["Dashboard", "Workers", "Tasks", "Issues",
               "Project Detail"].index(st.session_state.page),
        horizontal=True,
        label_visibility="collapsed",
    )
    if page != st.session_state.page:
        st.session_state.page = page
        st.session_state.panel = None
        st.session_state.detail = None
        st.rerun()


def render_dashboard() -> None:
    st.html(
        """
        <div class="hero">
            <h1>Try the Dashboard</h1>
            <p>Explore a fully functional dashboard connected to a sample database.</p>
        </div>
        """
    )

    with st.container(border=True):
        head_left, head_right = st.columns([1, 0.22])
        with head_left:
            st.html(
                """
                <div class="title-row" style="padding:22px 18px;">
                    <div class="logo">🏗️</div>
                    <div class="app-title">Site Lead Dashboard</div>
                </div>
                """
            )
        with head_right:
            st.write("")
            if st.button("+ Create Project", type="primary", use_container_width=True):
                open_panel("create_project")

        st.divider()

        workers = st.session_state.workers
        tasks = st.session_state.tasks
        issues = st.session_state.issues
        completed = sum(1 for task in tasks if task["status"] == "Completed")
        in_progress = sum(
            1 for task in tasks if task["status"] == "In Progress")
        not_started = sum(
            1 for task in tasks if task["status"] == "Not Started")
        open_issues = sum(1 for issue in issues if issue["status"] == "Open")

        c1, c2, c3, c4 = st.columns([1.2, 0.9, 0.9, 0.95])
        with c1:
            metric_card("👷", len(workers), "Workers",
                        f"<span class='green'>{sum(w['status'] == 'Working' for w in workers)} available</span> &nbsp; <span class='red'>{sum(w['status'] != 'Working' for w in workers)} unavailable</span>")
            if st.button("Manage workers", use_container_width=True):
                set_page("Workers")
        with c2:
            metric_card("●", completed, "Completed", "+3", "metric-green")
            if st.button("See completed tasks", use_container_width=True):
                set_page("Tasks")
        with c3:
            metric_card("●", in_progress, "In Progress", "+1", "metric-orange")
            if st.button("See active tasks", use_container_width=True):
                set_page("Tasks")
        with c4:
            metric_card("⚠️", open_issues, "Open Issues", "", "metric-red")
            if st.button("Review issues", use_container_width=True):
                set_page("Issues")

        render_action_panel()
        render_detail_panel()

        left, right = st.columns(2)
        with left:
            st.html('<h3 class="section-title">Recent Updates</h3>')
            update_data = [
                ("u1", "!", "avatar-red", "System",
                 "Issue reported via API: We have registered the flooding issue at the Vienna site. Help is on the way.", "136d ago"),
                ("u2", "M", "avatar-orange", "Miroslav Novak",
                 "called in sick.", "144d ago"),
                ("u3", "A", "avatar-green", "Anton Kowalski",
                 "completed task “Install electrical wiring Floor 3” via voice message.", "144d ago"),
                ("u4", "▣", "avatar-cream", "Bob",
                 "created task “Fix bathroom leak” from voice message by Stefan for Main Street 12.", "144d ago"),
            ]
            for update_id, avatar, cls, name, text, time in update_data:
                highlight = " highlight" if update_id == "u4" else ""
                st.html(
                    f"""
                    <div class="update-card{highlight}">
                        <div class="avatar {cls}">{avatar}</div>
                        <div>
                            <div class="item-text"><b style="color:#0b1220;">{name}</b> {text}</div>
                            <div class="muted">◷ {time}</div>
                        </div>
                    </div>
                    """
                )
                if st.button("Show details", key=f"update_{update_id}", use_container_width=True):
                    open_detail("update", update_id)
                    st.rerun()

        with right:
            st.html('<h3 class="section-title">Active Projects</h3>')
            for project in st.session_state.projects:
                project_workers = [
                    w for w in workers if w["project_id"] == project["id"]]
                project_tasks = [
                    t for t in tasks if t["project_id"] == project["id"]]
                project_issues = [i for i in issues if i["project_id"]
                                  == project["id"] and i["status"] == "Open"]
                st.html(
                    f"""
                    <div class="project-card">
                        <div class="item-title">{project['name']}</div>
                        <div class="item-text">⌖ {project['location']} &nbsp; ▣ Start: {project['start']}</div>
                        <div class="item-text" style="margin-top:18px;">
                            <span class="green">● {sum(t['status'] == 'Completed' for t in project_tasks)}</span>
                            &nbsp; <span class="orange">● {sum(t['status'] == 'In Progress' for t in project_tasks)}</span>
                            &nbsp; <span class="muted">◴ {sum(t['status'] == 'Not Started' for t in project_tasks)}</span>
                            &nbsp; <span class="red">⚠️ {len(project_issues)}</span>
                            <span style="float:right;">👷 <span class="green">{sum(w['status'] == 'Working' for w in project_workers)}</span> / <span class="red">{sum(w['status'] != 'Working' for w in project_workers)}</span></span>
                        </div>
                    </div>
                    """
                )
                b1, b2, b3 = st.columns(3)
                with b1:
                    if st.button("Open", key=f"open_{project['id']}", use_container_width=True):
                        set_page("Project Detail", project["id"])
                with b2:
                    if st.button("Assign worker", key=f"assign_{project['id']}", use_container_width=True):
                        open_panel("assign_worker", project_id=project["id"])
                with b3:
                    if st.button("Add task", key=f"task_{project['id']}", use_container_width=True):
                        open_panel("add_task")

        st.html('<div class="section-title">Past Projects</div>')
        p1, p2 = st.columns(2)
        for col, name in [(p1, "Residential South"), (p2, "Office Complex Central")]:
            with col:
                st.html(
                    f"""
                    <div class="mini-card">
                        <div class="item-title">{name}</div>
                        <div class="item-text">Completed: Dec 2025</div>
                    </div>
                    """
                )
                a, b, c = st.columns(3)
                with a:
                    if st.button("Create invoice", key=f"invoice_{name}", use_container_width=True):
                        open_detail("invoice", name)
                with b:
                    if st.button("Documents", key=f"docs_{name}", use_container_width=True):
                        st.info(
                            f"Documents opened for {name}: contracts, permits, photos, and invoices.")
                with c:
                    if st.button("Tasks & issues", key=f"ti_{name}", use_container_width=True):
                        set_page("Tasks")


def render_workers() -> None:
    with st.container(border=True):
        h1, h2, h3 = st.columns([0.16, 0.64, 0.2])
        with h1:
            if st.button("‹ Back", use_container_width=True):
                set_page("Dashboard")
        with h2:
            title_block("All Workers")
        with h3:
            st.write("")
            if st.button("+ Add Worker", type="primary", use_container_width=True):
                open_panel("add_worker")

        render_action_panel()
        render_detail_panel()
        st.divider()

        for worker in st.session_state.workers:
            c1, c2, c3, c4, c5 = st.columns([0.24, 0.22, 0.24, 0.14, 0.16])
            with c1:
                st.markdown(f"### {worker['name']}")
            with c2:
                st.markdown(f"### {worker['role']}")
            with c3:
                st.write(project_name(worker["project_id"]))
                if st.button("+ Assign", key=f"assign_worker_{worker['id']}"):
                    open_panel(
                        "assign_worker", worker_id=worker["id"], project_id=worker["project_id"])
            with c4:
                st.html(status_pill(worker["status"]))
            with c5:
                if st.button("▣ View", key=f"view_worker_{worker['id']}", use_container_width=True):
                    open_detail("worker", worker["id"])
            st.divider()


def render_tasks() -> None:
    with st.container(border=True):
        h1, h2, h3 = st.columns([0.16, 0.64, 0.2])
        with h1:
            if st.button("‹ Back", use_container_width=True):
                set_page("Dashboard")
        with h2:
            title_block("All Tasks")
        with h3:
            st.write("")
            if st.button("+ Add Task", type="primary", use_container_width=True):
                open_panel("add_task")

        render_action_panel()
        st.divider()

        header = st.columns([0.24, 0.19, 0.16, 0.26, 0.15])
        for col, label in zip(header, ["Task", "Project", "Assignee", "Notes", "Status"]):
            col.markdown(f"**{label}**")
        st.divider()

        for task in st.session_state.tasks:
            c1, c2, c3, c4, c5 = st.columns([0.24, 0.19, 0.16, 0.26, 0.15])
            with c1:
                st.markdown(f"### {task['title']}")
            with c2:
                st.write(project_name(task["project_id"]))
            with c3:
                if task["assignee_id"]:
                    st.write(worker_name(task["assignee_id"]))
                else:
                    if st.button("+ Assign", key=f"task_assign_{task['id']}"):
                        open_panel("assign_worker",
                                   project_id=task["project_id"])
            with c4:
                st.write(task["notes"])
            with c5:
                new_status = st.selectbox(
                    "Status",
                    ["Not Started", "In Progress", "Completed"],
                    index=["Not Started", "In Progress",
                           "Completed"].index(task["status"]),
                    key=f"status_{task['id']}",
                    label_visibility="collapsed",
                )
                if new_status != task["status"]:
                    task["status"] = new_status
                    st.rerun()
            st.divider()


def render_issues() -> None:
    with st.container(border=True):
        h1, h2, h3 = st.columns([0.16, 0.64, 0.2])
        with h1:
            if st.button("‹ Back", use_container_width=True):
                set_page("Dashboard")
        with h2:
            title_block("Open Issues")
        with h3:
            st.write("")
            if st.button("+ Add Issue", type="primary", use_container_width=True):
                open_panel("add_issue")

        render_action_panel()
        st.divider()

        header = st.columns([0.28, 0.18, 0.15, 0.16, 0.11, 0.12])
        for col, label in zip(header, ["Issue", "Project", "Reported By", "Assigned To", "Priority", "Status"]):
            col.markdown(f"**{label}**")
        st.divider()

        for issue in st.session_state.issues:
            c1, c2, c3, c4, c5, c6 = st.columns(
                [0.28, 0.18, 0.15, 0.16, 0.11, 0.12])
            with c1:
                st.markdown(f"### {issue['title']}")
                st.caption(issue["notes"])
            with c2:
                st.write(project_name(issue["project_id"]))
            with c3:
                st.write(issue["reported_by"])
            with c4:
                worker_options = {"Assign": None}
                worker_options.update({w["name"]: w["id"]
                                      for w in st.session_state.workers})
                selected = st.selectbox(
                    "Assigned",
                    list(worker_options),
                    index=list(worker_options.values()).index(
                        issue["assigned_to"]) if issue["assigned_to"] in worker_options.values() else 0,
                    key=f"issue_assign_{issue['id']}",
                    label_visibility="collapsed",
                )
                issue["assigned_to"] = worker_options[selected]
            with c5:
                st.html(status_pill(issue["priority"]))
            with c6:
                new_status = st.selectbox(
                    "Issue status",
                    ["Open", "Closed"],
                    index=["Open", "Closed"].index(issue["status"]),
                    key=f"issue_status_{issue['id']}",
                    label_visibility="collapsed",
                )
                if new_status != issue["status"]:
                    issue["status"] = new_status
                    st.rerun()
            st.divider()


def render_project_detail() -> None:
    project = next((p for p in st.session_state.projects if p["id"] ==
                   st.session_state.selected_project), st.session_state.projects[0])
    project_workers = [
        w for w in st.session_state.workers if w["project_id"] == project["id"]]
    project_tasks = [
        t for t in st.session_state.tasks if t["project_id"] == project["id"]]
    project_issues = [
        i for i in st.session_state.issues if i["project_id"] == project["id"]]

    with st.container(border=True):
        h1, h2, h3 = st.columns([0.16, 0.58, 0.26])
        with h1:
            if st.button("‹ Back", use_container_width=True):
                set_page("Dashboard")
        with h2:
            title_block(project["name"], project["subtitle"])
        with h3:
            st.write("")
            st.html(status_pill(f"Active"))

        st.divider()
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            metric_card("👷", len(project_workers), "Workers",
                        f"<span class='green'>{sum(w['status'] == 'Working' for w in project_workers)} available</span>")
        with m2:
            metric_card("●", sum(
                t["status"] == "Completed" for t in project_tasks), "Completed", "", "metric-green")
        with m3:
            metric_card("●", sum(
                t["status"] == "In Progress" for t in project_tasks), "In Progress", "", "metric-orange")
        with m4:
            metric_card("⚠️", sum(
                i["status"] == "Open" for i in project_issues), "Issues", "", "metric-red")

        a, b, c = st.columns([0.18, 0.18, 0.64])
        with a:
            if st.button("+ Add Worker", type="primary", use_container_width=True):
                open_panel("add_worker", project_id=project["id"])
        with b:
            if st.button("Assign Worker", use_container_width=True):
                open_panel("assign_worker", project_id=project["id"])

        render_action_panel()
        render_detail_panel()

        st.html('<div class="section-title">Project Workers</div>')
        for worker in project_workers:
            c1, c2, c3, c4 = st.columns([0.3, 0.25, 0.25, 0.2])
            c1.markdown(f"### {worker['name']}")
            c2.write(worker["role"])
            c3.write(worker["station"] or "Not assigned")
            c4.html(status_pill(worker["status"]))
            st.divider()

        st.html('<div class="section-title">Project Tasks</div>')
        for task in project_tasks:
            c1, c2, c3 = st.columns([0.45, 0.25, 0.3])
            c1.write(task["title"])
            c2.write(worker_name(task["assignee_id"]))
            c3.html(status_pill(task["status"]))
            st.divider()


init_state()
top_nav()

if st.session_state.page == "Dashboard":
    render_dashboard()
elif st.session_state.page == "Workers":
    render_workers()
elif st.session_state.page == "Tasks":
    render_tasks()
elif st.session_state.page == "Issues":
    render_issues()
else:
    render_project_detail()
