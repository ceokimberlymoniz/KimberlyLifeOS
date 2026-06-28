import pandas as pd
import os
from datetime import datetime

DATABASE_DIR = "database"
REPORTS_DIR  = "reports"

BUSINESSES_CSV = os.path.join(DATABASE_DIR, "businesses.csv")
PROJECTS_CSV   = os.path.join(DATABASE_DIR, "projects.csv")
TASKS_CSV      = os.path.join(DATABASE_DIR, "tasks.csv")

DOMAINS = ["Heavenly Secrets", "Kimberly Moniz"]

BUSINESS_STATUSES = ["Current", "Future", "Past"]
BUSINESS_STAGES   = [
    "Planning", "Launched", "Monetised",
    "Scale Up Phase 1", "Scale Up Phase 2", "Scale Up Phase 3",
]

PROJECT_STATUSES = [
    "Not Started", "In Progress", "Closed",
    "Paused", "Waiting", "Blocked",
    "Deprioritized for Today",
]
PROJECT_STATUSES_WITH_REASON = ["Paused", "Waiting", "Blocked"]


def init_storage():
    os.makedirs(DATABASE_DIR, exist_ok=True)
    os.makedirs(REPORTS_DIR, exist_ok=True)

    if not os.path.exists(BUSINESSES_CSV):
        pd.DataFrame(columns=[
            "id", "domain", "name", "status", "stage", "notes", "created_at",
        ]).to_csv(BUSINESSES_CSV, index=False)

    if not os.path.exists(PROJECTS_CSV):
        pd.DataFrame(columns=[
            "id", "business_id", "name", "status", "reason",
            "start_date", "deadline", "notes", "created_at",
        ]).to_csv(PROJECTS_CSV, index=False)

    if not os.path.exists(TASKS_CSV):
        pd.DataFrame(columns=[
            "id", "project_id", "business_id", "name",
            "completed", "time_minutes", "notes", "created_at",
        ]).to_csv(TASKS_CSV, index=False)

    # Migrate: add domain column if missing
    biz = pd.read_csv(BUSINESSES_CSV, dtype=str).fillna("")
    if "domain" not in biz.columns:
        biz.insert(1, "domain", "")
        biz.to_csv(BUSINESSES_CSV, index=False)


def _next_id(df):
    return int(df["id"].max()) + 1 if len(df) and not df["id"].isna().all() else 1

def _now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ── Businesses ────────────────────────────────────────────────────────────
def load_businesses():
    return pd.read_csv(BUSINESSES_CSV, dtype=str).fillna("")

def save_business(name, status, stage, domain="", notes=""):
    df = load_businesses()
    new = pd.DataFrame([{
        "id": str(_next_id(df)),
        "domain": domain, "name": name,
        "status": status, "stage": stage,
        "notes": notes, "created_at": _now(),
    }])
    pd.concat([df, new], ignore_index=True).to_csv(BUSINESSES_CSV, index=False)

def update_business(bid, **kwargs):
    df = load_businesses()
    for k, v in kwargs.items():
        df.loc[df["id"] == str(bid), k] = v
    df.to_csv(BUSINESSES_CSV, index=False)

def delete_business(bid):
    df = load_businesses()
    df = df[df["id"] != str(bid)]
    df.to_csv(BUSINESSES_CSV, index=False)
    pf = load_projects()
    pids = pf[pf["business_id"] == str(bid)]["id"].tolist()
    pf = pf[pf["business_id"] != str(bid)]
    pf.to_csv(PROJECTS_CSV, index=False)
    tf = load_tasks()
    tf = tf[~tf["project_id"].isin([str(p) for p in pids])]
    tf.to_csv(TASKS_CSV, index=False)


# ── Projects ──────────────────────────────────────────────────────────────
def load_projects():
    return pd.read_csv(PROJECTS_CSV, dtype=str).fillna("")

def load_projects_for_business(bid):
    df = load_projects()
    return df[df["business_id"] == str(bid)]

def save_project(business_id, name, status, reason="", start_date="", deadline="", notes=""):
    df = load_projects()
    new = pd.DataFrame([{
        "id": str(_next_id(df)),
        "business_id": str(business_id),
        "name": name, "status": status, "reason": reason,
        "start_date": start_date, "deadline": deadline,
        "notes": notes, "created_at": _now(),
    }])
    pd.concat([df, new], ignore_index=True).to_csv(PROJECTS_CSV, index=False)

def update_project(pid, **kwargs):
    df = load_projects()
    for k, v in kwargs.items():
        df.loc[df["id"] == str(pid), k] = v
    df.to_csv(PROJECTS_CSV, index=False)

def delete_project(pid):
    df = load_projects()
    df = df[df["id"] != str(pid)]
    df.to_csv(PROJECTS_CSV, index=False)
    tf = load_tasks()
    tf = tf[tf["project_id"] != str(pid)]
    tf.to_csv(TASKS_CSV, index=False)


# ── Tasks ─────────────────────────────────────────────────────────────────
def load_tasks():
    return pd.read_csv(TASKS_CSV, dtype=str).fillna("")

def load_tasks_for_project(pid):
    df = load_tasks()
    return df[df["project_id"] == str(pid)]

def save_task(project_id, business_id, name, time_minutes=0, notes=""):
    df = load_tasks()
    new = pd.DataFrame([{
        "id": str(_next_id(df)),
        "project_id": str(project_id),
        "business_id": str(business_id),
        "name": name, "completed": "False",
        "time_minutes": str(time_minutes),
        "notes": notes, "created_at": _now(),
    }])
    pd.concat([df, new], ignore_index=True).to_csv(TASKS_CSV, index=False)

def update_task(tid, **kwargs):
    df = load_tasks()
    for k, v in kwargs.items():
        df.loc[df["id"] == str(tid), k] = str(v)
    df.to_csv(TASKS_CSV, index=False)

def delete_task(tid):
    df = load_tasks()
    df = df[df["id"] != str(tid)]
    df.to_csv(TASKS_CSV, index=False)


# ── Dashboard stats ───────────────────────────────────────────────────────
def get_dashboard_stats(domain_filter="All"):
    businesses = load_businesses()
    if domain_filter != "All":
        businesses = businesses[businesses["domain"] == domain_filter]
    biz_ids = set(businesses["id"].tolist())

    projects = load_projects()
    projects = projects[projects["business_id"].isin(biz_ids)]

    tasks = load_tasks()
    tasks = tasks[tasks["business_id"].isin(biz_ids)]

    total_time = 0
    if len(tasks):
        tasks["time_minutes"] = pd.to_numeric(tasks["time_minutes"], errors="coerce").fillna(0)
        total_time = int(tasks["time_minutes"].sum())
        completed_tasks = tasks[tasks["completed"] == "True"]
        open_tasks      = tasks[tasks["completed"] != "True"]
    else:
        completed_tasks = tasks
        open_tasks      = tasks

    return {
        "total_businesses":  len(businesses),
        "current_businesses": len(businesses[businesses["status"] == "Current"]) if len(businesses) else 0,
        "total_projects":    len(projects),
        "active_projects":   len(projects[projects["status"] == "In Progress"]) if len(projects) else 0,
        "total_tasks":       len(tasks),
        "completed_tasks":   len(completed_tasks),
        "open_tasks":        len(open_tasks),
        "total_time_minutes": total_time,
    }
