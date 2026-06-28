import streamlit as st
import pandas as pd
from data_manager import (
    init_storage, get_dashboard_stats,
    load_businesses, save_business, update_business, delete_business,
    load_projects, load_projects_for_business, save_project, update_project, delete_project,
    load_tasks, load_tasks_for_project, save_task, update_task, delete_task,
    BUSINESS_STATUSES, BUSINESS_STAGES, PROJECT_STATUSES, PROJECT_STATUSES_WITH_REASON,
    DOMAINS,
)

st.set_page_config(
    page_title="Second Brain · Life OS",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_storage()

# ── Pink / Cream Theme ────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --bg:       #fdf6f0;
    --surface:  #fff8f5;
    --surface2: #ffeee8;
    --border:   #f0d4cb;
    --accent:   #d4517a;
    --accent2:  #e8829e;
    --accent3:  #f0a8bc;
    --accent-bg:#fce8ef;
    --text:     #1a1015;
    --text2:    #3d2530;
    --muted:    #8a6070;
    --danger:   #c0392b;
    --success:  #2e7d5e;
    --warn:     #b05e1a;
}

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif;
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background-color: #fff0ec !important;
    border-right: 2px solid var(--border) !important;
}
section[data-testid="stSidebar"] * {
    color: var(--text) !important;
}
section[data-testid="stSidebar"] .stRadio > div {
    gap: 4px;
}
section[data-testid="stSidebar"] .stRadio label {
    background: transparent;
    border-radius: 8px;
    padding: 6px 10px;
    font-size: .9rem;
    font-weight: 500;
    cursor: pointer;
}
section[data-testid="stSidebar"] .stRadio label:hover {
    background: var(--accent-bg);
    color: var(--accent) !important;
}

/* ── Stat cards ── */
.stat-card {
    background: var(--surface);
    border: 1.5px solid var(--border);
    border-radius: 16px;
    padding: 22px 20px;
    text-align: center;
    box-shadow: 0 2px 12px #d4517a0d;
}
.stat-card .val {
    font-family: 'Playfair Display', serif;
    font-size: 2.6rem;
    font-weight: 700;
    color: var(--accent);
    line-height: 1;
}
.stat-card .lbl {
    font-size: .75rem;
    color: var(--muted);
    margin-top: 7px;
    text-transform: uppercase;
    letter-spacing: .09em;
    font-weight: 600;
}
.stat-card .sub {
    margin-top: 6px;
    font-size: .8rem;
    color: var(--muted);
}

/* ── Item rows ── */
.item-row {
    background: var(--surface);
    border: 1.5px solid var(--border);
    border-radius: 12px;
    padding: 13px 16px;
    margin-bottom: 8px;
    transition: border-color .18s, box-shadow .18s;
}
.item-row:hover {
    border-color: var(--accent2);
    box-shadow: 0 2px 12px #d4517a12;
}

/* ── Badges ── */
.badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: .7rem;
    font-weight: 700;
    letter-spacing: .05em;
    text-transform: uppercase;
}
.badge-current { background:#fce8ef; color:#b83060; border:1.5px solid #f0b8cc; }
.badge-future  { background:#eef4ff; color:#2d5fa0; border:1.5px solid #bdd1f4; }
.badge-past    { background:#f5f0ee; color:#7a5a52; border:1.5px solid #d4b8b0; }
.badge-active  { background:#e8f7ef; color:#1f6e48; border:1.5px solid #a8d8be; }
.badge-blocked { background:#fdecea; color:#c0392b; border:1.5px solid #f0b0a8; }
.badge-paused  { background:#fef6e8; color:#a05a10; border:1.5px solid #f0d098; }
.badge-default { background:#f5eef0; color:#8a6070; border:1.5px solid #dcc8cc; }

/* ── Section headers ── */
.section-header {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--accent);
    letter-spacing: .02em;
    margin: 26px 0 14px;
    padding-bottom: 8px;
    border-bottom: 1.5px solid var(--border);
}

/* ── Page title ── */
.page-title {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    font-weight: 700;
    color: var(--text);
    margin-bottom: 2px;
}
.page-sub {
    font-size: .88rem;
    color: var(--muted);
    margin-bottom: 28px;
}

/* ── Domain pill ── */
.domain-pill {
    display: inline-block;
    background: var(--accent-bg);
    border: 1.5px solid var(--accent3);
    color: var(--accent);
    border-radius: 20px;
    padding: 2px 12px;
    font-size: .73rem;
    font-weight: 700;
    letter-spacing: .04em;
    text-transform: uppercase;
}

/* ── Time pill ── */
.time-pill {
    display: inline-block;
    background: var(--accent-bg);
    border: 1.5px solid var(--accent3);
    color: var(--accent);
    border-radius: 20px;
    padding: 2px 10px;
    font-size: .74rem;
    font-weight: 600;
}

/* ── Notes block ── */
.notes-block {
    background: var(--surface2);
    border-left: 3px solid var(--accent3);
    border-radius: 0 10px 10px 0;
    padding: 10px 14px;
    font-size: .85rem;
    color: var(--text2);
    margin-top: 6px;
    white-space: pre-wrap;
}

/* ── Divider ── */
.soft-divider {
    border: none;
    border-top: 1.5px solid var(--border);
    margin: 6px 0;
}

/* ── Streamlit widget overrides ── */
.stButton > button {
    background: var(--surface);
    border: 1.5px solid var(--border);
    color: var(--text2);
    border-radius: 8px;
    font-size: .83rem;
    font-weight: 500;
    transition: all .15s;
}
.stButton > button:hover {
    border-color: var(--accent);
    color: var(--accent);
    background: var(--accent-bg);
}
div[data-testid="stExpander"] {
    background: var(--surface) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 12px !important;
}
div[data-testid="stExpander"] summary {
    color: var(--text) !important;
    font-weight: 600;
}
.stSelectbox > div > div,
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stNumberInput > div > div > input {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
}
.stSelectbox label, .stTextInput label,
.stTextArea label, .stNumberInput label,
.stDateInput label, .stCheckbox label,
.stRadio label {
    color: var(--text2) !important;
    font-weight: 500;
}
.stAlert {
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)


# ── Sidebar ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        "<div style='font-family:Playfair Display,serif;font-size:1.3rem;"
        "font-weight:700;color:#d4517a;padding:8px 0 4px'>🌸 Second Brain</div>",
        unsafe_allow_html=True,
    )
    st.markdown("<div style='font-size:.78rem;color:#8a6070;margin-bottom:16px'>Life OS</div>", unsafe_allow_html=True)

    # Domain filter — persisted in session state
    if "domain_filter" not in st.session_state:
        st.session_state.domain_filter = "All"

    st.markdown("<div style='font-size:.75rem;font-weight:700;color:#8a6070;text-transform:uppercase;letter-spacing:.08em;margin-bottom:4px'>Domain</div>", unsafe_allow_html=True)
    st.session_state.domain_filter = st.selectbox(
        "domain",
        ["All"] + DOMAINS,
        index=(["All"] + DOMAINS).index(st.session_state.domain_filter),
        label_visibility="collapsed",
        key="domain_select",
    )

    st.markdown("<br>", unsafe_allow_html=True)
    page = st.radio(
        "Navigate",
        ["Dashboard", "Business View", "Manage Businesses", "Manage Projects", "Manage Tasks"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown("<span style='color:#c0a0aa;font-size:.76rem;'>Life OS v1.0</span>", unsafe_allow_html=True)


# ── Helpers ───────────────────────────────────────────────────────────────
DOMAIN_FILTER = st.session_state.domain_filter

def status_badge(status):
    mapping = {
        "Current":     "badge-current",
        "Future":      "badge-future",
        "Past":        "badge-past",
        "In Progress": "badge-active",
        "Blocked":     "badge-blocked",
        "Paused":      "badge-paused",
        "Waiting":     "badge-paused",
    }
    cls = mapping.get(status, "badge-default")
    return f'<span class="badge {cls}">{status}</span>'

def domain_pill(domain):
    if not domain:
        return ""
    return f'<span class="domain-pill">{domain}</span>'

def fmt_time(minutes):
    try:
        m = int(float(minutes))
    except Exception:
        return "0 min"
    if m >= 60:
        return f"{m//60}h {m%60}m"
    return f"{m} min"

def filtered_businesses():
    biz = load_businesses()
    if DOMAIN_FILTER != "All":
        biz = biz[biz["domain"] == DOMAIN_FILTER]
    return biz


# ═══════════════════════════════════════════════════════════════════════════
# PAGE: DASHBOARD
# ═══════════════════════════════════════════════════════════════════════════
if page == "Dashboard":
    title_suffix = f" — {DOMAIN_FILTER}" if DOMAIN_FILTER != "All" else ""
    st.markdown(f'<div class="page-title">🌸 Life OS Dashboard{title_suffix}</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Your second brain at a glance</div>', unsafe_allow_html=True)

    stats = get_dashboard_stats(DOMAIN_FILTER)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""
        <div class="stat-card">
          <div class="val">{stats['total_businesses']}</div>
          <div class="lbl">Businesses</div>
          <div class="sub">{stats['current_businesses']} current</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="stat-card">
          <div class="val">{stats['total_projects']}</div>
          <div class="lbl">Projects</div>
          <div class="sub">{stats['active_projects']} in progress</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        pct = round(stats['completed_tasks'] / stats['total_tasks'] * 100) if stats['total_tasks'] else 0
        st.markdown(f"""
        <div class="stat-card">
          <div class="val">{stats['total_tasks']}</div>
          <div class="lbl">Tasks</div>
          <div class="sub">{stats['completed_tasks']} done &middot; {pct}%</div>
        </div>""", unsafe_allow_html=True)
    with c4:
        h, m = divmod(stats['total_time_minutes'], 60)
        st.markdown(f"""
        <div class="stat-card">
          <div class="val">{h}h</div>
          <div class="lbl">Planned Time</div>
          <div class="sub">{m} min extra</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="section-header">Businesses</div>', unsafe_allow_html=True)
        biz = filtered_businesses()
        if len(biz):
            for _, b in biz.iterrows():
                proj_count = len(load_projects_for_business(b["id"]))
                st.markdown(f"""
                <div class="item-row">
                  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px">
                    <span style="font-weight:600;color:#1a1015">{b['name']}</span>
                    <div style="display:flex;gap:6px;align-items:center">
                      {domain_pill(b.get('domain',''))}
                      {status_badge(b['status'])}
                    </div>
                  </div>
                  <div style="margin-top:6px;font-size:.8rem;color:#8a6070">
                    {b['stage']} &middot; {proj_count} project(s)
                  </div>
                </div>""", unsafe_allow_html=True)
        else:
            st.info("No businesses yet. Add one from Manage Businesses.")

    with col2:
        st.markdown('<div class="section-header">Active Projects</div>', unsafe_allow_html=True)
        all_biz = filtered_businesses()
        biz_ids = set(all_biz["id"].tolist())
        proj = load_projects()
        proj = proj[proj["business_id"].isin(biz_ids)]
        if len(proj):
            active = proj[proj["status"].isin(["In Progress", "Not Started"])]
            if len(active):
                biz_map = {b["id"]: b["name"] for _, b in all_biz.iterrows()}
                for _, p in active.iterrows():
                    tasks_p = load_tasks_for_project(p["id"])
                    total_t = 0
                    if len(tasks_p):
                        tasks_p["time_minutes"] = pd.to_numeric(tasks_p["time_minutes"], errors="coerce").fillna(0)
                        total_t = int(tasks_p["time_minutes"].sum())
                    bname = biz_map.get(p["business_id"], "—")
                    st.markdown(f"""
                    <div class="item-row">
                      <div style="display:flex;justify-content:space-between;align-items:center">
                        <span style="font-weight:600;color:#1a1015">{p['name']}</span>
                        {status_badge(p['status'])}
                      </div>
                      <div style="margin-top:6px;font-size:.8rem;color:#8a6070;display:flex;gap:12px;align-items:center">
                        <span>📁 {bname}</span>
                        <span class="time-pill">⏱ {fmt_time(total_t)}</span>
                      </div>
                    </div>""", unsafe_allow_html=True)
            else:
                st.info("No active projects.")
        else:
            st.info("No projects yet.")

    st.markdown('<div class="section-header">Open Tasks</div>', unsafe_allow_html=True)
    biz_ids2 = set(filtered_businesses()["id"].tolist())
    tasks = load_tasks()
    tasks = tasks[tasks["business_id"].isin(biz_ids2)]
    if len(tasks):
        open_t = tasks[tasks["completed"] != "True"]
        if len(open_t):
            proj_map = {p["id"]: p["name"] for _, p in load_projects().iterrows()}
            for _, t in open_t.iterrows():
                pname = proj_map.get(t["project_id"], "—")
                st.markdown(f"""
                <div class="item-row" style="display:flex;justify-content:space-between;align-items:center">
                  <span style="color:#1a1015">&#9744; {t['name']}</span>
                  <span style="font-size:.8rem;color:#8a6070">
                    {pname} &nbsp;<span class="time-pill">⏱ {fmt_time(t['time_minutes'])}</span>
                  </span>
                </div>""", unsafe_allow_html=True)
        else:
            st.success("All tasks completed! 🎉")
    else:
        st.info("No tasks yet.")


# ═══════════════════════════════════════════════════════════════════════════
# PAGE: BUSINESS VIEW
# ═══════════════════════════════════════════════════════════════════════════
elif page == "Business View":
    st.markdown('<div class="page-title">📊 Business View</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Drill into any business → projects → tasks</div>', unsafe_allow_html=True)

    businesses = filtered_businesses()
    if not len(businesses):
        st.info("No businesses found. Add one from Manage Businesses.")
        st.stop()

    if "bv_biz"  not in st.session_state: st.session_state.bv_biz  = None
    if "bv_proj" not in st.session_state: st.session_state.bv_proj = None

    st.markdown('<div class="section-header">All Businesses</div>', unsafe_allow_html=True)
    for _, b in businesses.iterrows():
        cols = st.columns([5, 2, 2, 1.2])
        with cols[0]:
            st.markdown(
                f"<span style='font-weight:600;color:#1a1015'>{b['name']}</span>&nbsp;&nbsp;"
                f"{domain_pill(b.get('domain',''))}&nbsp;{status_badge(b['status'])}",
                unsafe_allow_html=True,
            )
        with cols[1]:
            st.markdown(f"<span style='font-size:.82rem;color:#8a6070'>{b['stage']}</span>", unsafe_allow_html=True)
        with cols[2]:
            if b["notes"]:
                st.markdown("<span style='font-size:.78rem;color:#c090a8'>📝 notes</span>", unsafe_allow_html=True)
        with cols[3]:
            if st.button("Open →", key=f"bv_open_{b['id']}"):
                st.session_state.bv_biz  = b["id"]
                st.session_state.bv_proj = None
                st.rerun()
        st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)

    if st.session_state.bv_biz:
        biz_df  = load_businesses()
        biz_row = biz_df[biz_df["id"] == st.session_state.bv_biz]
        if not len(biz_row):
            st.session_state.bv_biz = None
            st.rerun()
        biz_row = biz_row.iloc[0]

        st.markdown(f'<div class="section-header">📁 {biz_row["name"]} — Projects</div>', unsafe_allow_html=True)
        if biz_row["notes"]:
            st.markdown(f'<div class="notes-block">{biz_row["notes"]}</div>', unsafe_allow_html=True)

        projects = load_projects_for_business(st.session_state.bv_biz)
        if not len(projects):
            st.info("No projects for this business.")
        else:
            for _, p in projects.iterrows():
                tasks_p = load_tasks_for_project(p["id"])
                total_t = done_t = 0
                if len(tasks_p):
                    tasks_p["time_minutes"] = pd.to_numeric(tasks_p["time_minutes"], errors="coerce").fillna(0)
                    total_t = int(tasks_p["time_minutes"].sum())
                    done_t  = int(tasks_p[tasks_p["completed"] == "True"]["time_minutes"].sum())

                pcols = st.columns([5, 2, 2, 1.2])
                with pcols[0]:
                    extra = f"&nbsp;<span style='font-size:.78rem;color:#c0392b'>({p['reason']})</span>" if p.get("reason") else ""
                    st.markdown(f"<span style='font-weight:600;color:#1a1015'>{p['name']}</span>&nbsp;{status_badge(p['status'])}{extra}", unsafe_allow_html=True)
                with pcols[1]:
                    st.markdown(f"<span class='time-pill'>⏱ {fmt_time(total_t)}</span>", unsafe_allow_html=True)
                with pcols[2]:
                    if p["deadline"]:
                        st.markdown(f"<span style='font-size:.78rem;color:#8a6070'>📅 {p['deadline']}</span>", unsafe_allow_html=True)
                with pcols[3]:
                    if st.button("Tasks →", key=f"bv_proj_{p['id']}"):
                        st.session_state.bv_proj = p["id"]
                        st.rerun()

                if st.session_state.bv_proj == p["id"]:
                    tasks_p2 = load_tasks_for_project(p["id"])
                    if not len(tasks_p2):
                        st.markdown("<span style='color:#8a6070;font-size:.85rem;padding-left:20px'>No tasks yet.</span>", unsafe_allow_html=True)
                    else:
                        tasks_p2["time_minutes"] = pd.to_numeric(tasks_p2["time_minutes"], errors="coerce").fillna(0)
                        for _, t in tasks_p2.iterrows():
                            done  = t["completed"] == "True"
                            icon  = "✅" if done else "&#9744;"
                            style = "text-decoration:line-through;color:#b09098;" if done else "color:#1a1015;"
                            tc1, tc2, tc3 = st.columns([5, 1.2, 1])
                            with tc1:
                                st.markdown(
                                    f"<div class='item-row' style='padding:8px 14px;{style}'>{icon} {t['name']}</div>",
                                    unsafe_allow_html=True,
                                )
                            with tc2:
                                st.markdown(f"<span class='time-pill'>⏱ {fmt_time(t['time_minutes'])}</span>", unsafe_allow_html=True)
                            with tc3:
                                new_done = st.checkbox("Done", value=done, key=f"bv_chk_{t['id']}", label_visibility="collapsed")
                                if new_done != done:
                                    update_task(t["id"], completed=new_done)
                                    st.rerun()

                        total_all = int(tasks_p2["time_minutes"].sum())
                        done_all  = int(tasks_p2[tasks_p2["completed"] == "True"]["time_minutes"].sum())
                        st.markdown(
                            f"<div style='text-align:right;font-size:.82rem;color:#8a6070;margin-top:2px'>"
                            f"Total: <b style='color:#d4517a'>{fmt_time(total_all)}</b> &middot; "
                            f"Done: <b style='color:#2e7d5e'>{fmt_time(done_all)}</b></div>",
                            unsafe_allow_html=True,
                        )

                st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════
# PAGE: MANAGE BUSINESSES
# ═══════════════════════════════════════════════════════════════════════════
elif page == "Manage Businesses":
    st.markdown('<div class="page-title">🏢 Manage Businesses</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Add, edit, or remove your businesses</div>', unsafe_allow_html=True)

    with st.expander("➕ Add New Business", expanded=False):
        with st.form("add_biz"):
            c1, c2 = st.columns(2)
            name    = c1.text_input("Business Name *")
            domain  = c2.selectbox("Domain", DOMAINS)
            c3, c4  = st.columns(2)
            status  = c3.selectbox("Status", BUSINESS_STATUSES)
            stage   = c4.selectbox("Stage", BUSINESS_STAGES)
            notes   = st.text_area("Notes", height=90, placeholder="Add any notes, links, ideas…")
            if st.form_submit_button("Add Business"):
                if name.strip():
                    save_business(name.strip(), status, stage, domain, notes)
                    st.success(f"'{name}' added!")
                    st.rerun()
                else:
                    st.error("Business name is required.")

    st.markdown('<div class="section-header">All Businesses</div>', unsafe_allow_html=True)

    # Filter
    show_domain = st.selectbox("Filter by domain", ["All"] + DOMAINS, key="mgmt_biz_filter",
                               index=(["All"] + DOMAINS).index(DOMAIN_FILTER) if DOMAIN_FILTER in ["All"] + DOMAINS else 0)
    businesses = load_businesses()
    if show_domain != "All":
        businesses = businesses[businesses["domain"] == show_domain]

    if not len(businesses):
        st.info("No businesses yet.")
    else:
        for _, b in businesses.iterrows():
            icon = "🌸" if b["status"] == "Current" else "🔮" if b["status"] == "Future" else "🕊️"
            with st.expander(f"{icon} {b['name']}  —  {b.get('domain','')}  ·  {b['status']} · {b['stage']}"):
                with st.form(f"edit_biz_{b['id']}"):
                    c1, c2 = st.columns(2)
                    new_name   = c1.text_input("Name",   value=b["name"])
                    new_domain = c2.selectbox("Domain",  DOMAINS,
                                              index=DOMAINS.index(b["domain"]) if b["domain"] in DOMAINS else 0)
                    c3, c4 = st.columns(2)
                    new_status = c3.selectbox("Status", BUSINESS_STATUSES,
                                              index=BUSINESS_STATUSES.index(b["status"]) if b["status"] in BUSINESS_STATUSES else 0)
                    new_stage  = c4.selectbox("Stage",  BUSINESS_STAGES,
                                              index=BUSINESS_STAGES.index(b["stage"]) if b["stage"] in BUSINESS_STAGES else 0)
                    new_notes  = st.text_area("Notes", value=b["notes"], height=100)

                    bc1, bc2 = st.columns([1, 4])
                    if bc1.form_submit_button("💾 Save"):
                        update_business(b["id"], name=new_name, domain=new_domain,
                                        status=new_status, stage=new_stage, notes=new_notes)
                        st.success("Saved!")
                        st.rerun()
                    if bc2.form_submit_button("🗑 Delete Business + All Data"):
                        delete_business(b["id"])
                        st.rerun()

                if b["notes"]:
                    st.markdown(f'<div class="notes-block">{b["notes"]}</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════
# PAGE: MANAGE PROJECTS
# ═══════════════════════════════════════════════════════════════════════════
elif page == "Manage Projects":
    st.markdown('<div class="page-title">📂 Manage Projects</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Track everything you are building</div>', unsafe_allow_html=True)

    all_biz = load_businesses()
    if not len(all_biz):
        st.warning("Add at least one business first.")
        st.stop()

    biz_options = {f"{b['name']} ({b.get('domain','')})": b["id"] for _, b in all_biz.iterrows()}
    biz_id_to_name = {b["id"]: b["name"] for _, b in all_biz.iterrows()}

    with st.expander("➕ Add New Project", expanded=False):
        with st.form("add_proj"):
            c1, c2 = st.columns(2)
            pname   = c1.text_input("Project Name *")
            biz_sel = c2.selectbox("Business", list(biz_options.keys()))
            c3, c4  = st.columns(2)
            pstatus = c3.selectbox("Status", PROJECT_STATUSES)
            preason = ""
            if pstatus in PROJECT_STATUSES_WITH_REASON:
                preason = c4.text_input(f"Reason for {pstatus}")
            c5, c6  = st.columns(2)
            pstart    = c5.date_input("Start Date", value=None)
            pdeadline = c6.date_input("Deadline",   value=None)
            pnotes    = st.text_area("Notes", height=80)
            if st.form_submit_button("Add Project"):
                if pname.strip():
                    save_project(
                        biz_options[biz_sel], pname.strip(), pstatus, preason,
                        str(pstart) if pstart else "", str(pdeadline) if pdeadline else "", pnotes,
                    )
                    st.success(f"'{pname}' added!")
                    st.rerun()
                else:
                    st.error("Project name required.")

    st.markdown('<div class="section-header">All Projects</div>', unsafe_allow_html=True)

    # Domain filter for projects
    dom_filter_p = st.selectbox("Filter by domain", ["All"] + DOMAINS, key="proj_domain_filter",
                                index=(["All"] + DOMAINS).index(DOMAIN_FILTER) if DOMAIN_FILTER in ["All"] + DOMAINS else 0)
    if dom_filter_p != "All":
        visible_biz_ids = set(all_biz[all_biz["domain"] == dom_filter_p]["id"].tolist())
    else:
        visible_biz_ids = set(all_biz["id"].tolist())

    biz_filter = st.selectbox("Filter by business", ["All"] + [b["name"] for _, b in all_biz.iterrows() if b["id"] in visible_biz_ids], key="proj_biz_filter")

    projects = load_projects()
    projects = projects[projects["business_id"].isin(visible_biz_ids)]
    if biz_filter != "All":
        fid = [bid for bid, bname in biz_id_to_name.items() if bname == biz_filter]
        if fid:
            projects = projects[projects["business_id"] == fid[0]]

    if not len(projects):
        st.info("No projects found.")
    else:
        for _, p in projects.iterrows():
            tasks_p = load_tasks_for_project(p["id"])
            total_t = 0
            if len(tasks_p):
                tasks_p["time_minutes"] = pd.to_numeric(tasks_p["time_minutes"], errors="coerce").fillna(0)
                total_t = int(tasks_p["time_minutes"].sum())

            bname = biz_id_to_name.get(p["business_id"], "?")
            label = f"{p['name']}  ·  {bname}  ·  {p['status']}"
            if p.get("reason"):
                label += f"  ({p['reason']})"

            with st.expander(label):
                with st.form(f"edit_proj_{p['id']}"):
                    c1, c2 = st.columns(2)
                    np_name   = c1.text_input("Name",   value=p["name"])
                    np_status = c2.selectbox("Status",  PROJECT_STATUSES,
                                             index=PROJECT_STATUSES.index(p["status"]) if p["status"] in PROJECT_STATUSES else 0)
                    np_reason = ""
                    if np_status in PROJECT_STATUSES_WITH_REASON:
                        np_reason = st.text_input("Reason", value=p.get("reason", ""))
                    c3, c4 = st.columns(2)
                    np_start    = c3.text_input("Start Date", value=p.get("start_date", ""))
                    np_deadline = c4.text_input("Deadline",   value=p.get("deadline", ""))
                    np_notes    = st.text_area("Notes", value=p.get("notes", ""), height=80)

                    pc1, pc2 = st.columns([1, 4])
                    if pc1.form_submit_button("💾 Save"):
                        update_project(p["id"], name=np_name, status=np_status, reason=np_reason,
                                       start_date=np_start, deadline=np_deadline, notes=np_notes)
                        st.success("Saved!")
                        st.rerun()
                    if pc2.form_submit_button("🗑 Delete Project + Tasks"):
                        delete_project(p["id"])
                        st.rerun()

                st.markdown(
                    f"<span class='time-pill'>⏱ Total: {fmt_time(total_t)}</span>&nbsp;&nbsp;"
                    f"<span style='font-size:.8rem;color:#8a6070'>{len(tasks_p)} task(s)</span>",
                    unsafe_allow_html=True,
                )


# ═══════════════════════════════════════════════════════════════════════════
# PAGE: MANAGE TASKS
# ═══════════════════════════════════════════════════════════════════════════
elif page == "Manage Tasks":
    st.markdown('<div class="page-title">✅ Manage Tasks</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Check off what you have done</div>', unsafe_allow_html=True)

    all_biz  = load_businesses()
    projects = load_projects()

    if not len(all_biz) or not len(projects):
        st.warning("Add a business and project first.")
        st.stop()

    biz_map  = {b["id"]: b["name"] for _, b in all_biz.iterrows()}
    proj_map = {p["id"]: f"{p['name']} ({biz_map.get(p['business_id'], '?')})" for _, p in projects.iterrows()}

    with st.expander("➕ Add New Task", expanded=False):
        with st.form("add_task"):
            c1, c2 = st.columns(2)
            tname    = c1.text_input("Task Name *")
            proj_sel = c2.selectbox("Project", list(proj_map.values()))
            c3, c4   = st.columns(2)
            ttime    = c3.number_input("Time (minutes)", min_value=0, value=0, step=5)
            tnotes   = c4.text_input("Notes (optional)")
            if st.form_submit_button("Add Task"):
                if tname.strip():
                    proj_id = [k for k, v in proj_map.items() if v == proj_sel][0]
                    biz_id  = projects[projects["id"] == proj_id]["business_id"].values[0]
                    save_task(proj_id, biz_id, tname.strip(), ttime, tnotes)
                    st.success(f"'{tname}' added!")
                    st.rerun()
                else:
                    st.error("Task name required.")

    # Filters
    fc1, fc2 = st.columns([2, 2])
    with fc1:
        filter_proj = st.selectbox("Filter by project", ["All"] + list(proj_map.values()), key="task_filter")
    with fc2:
        show_done = st.checkbox("Show completed tasks", value=True)

    tasks = load_tasks()

    # Apply domain filter
    if DOMAIN_FILTER != "All":
        dom_biz_ids = set(all_biz[all_biz["domain"] == DOMAIN_FILTER]["id"].tolist())
        tasks = tasks[tasks["business_id"].isin(dom_biz_ids)]

    if filter_proj != "All":
        pid_f = [k for k, v in proj_map.items() if v == filter_proj][0]
        tasks = tasks[tasks["project_id"] == pid_f]
    if not show_done:
        tasks = tasks[tasks["completed"] != "True"]

    if not len(tasks):
        st.info("No tasks found.")
    else:
        tasks["time_minutes"] = pd.to_numeric(tasks["time_minutes"], errors="coerce").fillna(0)
        for pid, grp in tasks.groupby("project_id"):
            pname   = proj_map.get(pid, "Unknown Project")
            total_t = int(grp["time_minutes"].sum())
            done_t  = int(grp[grp["completed"] == "True"]["time_minutes"].sum())

            st.markdown(
                f'<div class="section-header">{pname} '
                f'<span class="time-pill" style="margin-left:8px">⏱ {fmt_time(total_t)}</span>'
                f'<span style="font-size:.74rem;color:#2e7d5e;margin-left:8px;font-weight:600">✅ {fmt_time(done_t)} done</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

            for _, t in grp.iterrows():
                done = t["completed"] == "True"
                col1, col2, col3, col4, col5 = st.columns([.5, 5, 1.5, 1.5, .8])
                with col1:
                    new_done = st.checkbox("", value=done, key=f"chk_{t['id']}")
                    if new_done != done:
                        update_task(t["id"], completed=new_done)
                        st.rerun()
                with col2:
                    style = "text-decoration:line-through;color:#b09098;" if done else "color:#1a1015;"
                    st.markdown(f"<span style='{style}'>{t['name']}</span>", unsafe_allow_html=True)
                    if t["notes"]:
                        st.markdown(f"<span style='font-size:.75rem;color:#8a6070'>📝 {t['notes']}</span>", unsafe_allow_html=True)
                with col3:
                    new_time = st.number_input("min", min_value=0, value=int(t["time_minutes"]),
                                               step=5, key=f"time_{t['id']}", label_visibility="collapsed")
                    if new_time != int(t["time_minutes"]):
                        update_task(t["id"], time_minutes=new_time)
                        st.rerun()
                with col4:
                    st.markdown(f"<span class='time-pill'>⏱ {fmt_time(t['time_minutes'])}</span>", unsafe_allow_html=True)
                with col5:
                    if st.button("🗑", key=f"del_task_{t['id']}"):
                        delete_task(t["id"])
                        st.rerun()
