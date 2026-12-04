from core import *
from shell import page, head
from data import *

LINKED = {"MEM-2026-0003": "MM-03", "LN-2026-0003": "LN-05", "EMP-0004": "HR-03",
          "APP-2026-0033": "MM-05", "LN-2026-0011": "LN-04", "LN-2026-0012": "LN-04",
          "PR-2026-11": "HR-06", "MEM-2026-0020": "MM-05", "LN-2026-0010": "LN-02"}

def idl(x):
    code = LINKED.get(x)
    return f'<a class="id" href="{href(code)}">{E(x)}</a>' if code else f'<span class="id">{E(x)}</span>'

MOD_BY_NAME = {"Member Management": "MM", "Loans & Credit": "LN", "Finance & Accounting": "FA",
               "HR & Payroll": "HR", "Business Intelligence": "BI", "Integration": "IN"}

# ---------------------------------------------------------------- IN-00 Login
def in00():
    return (head("IN-00 Login · AIMCOOP ERP") +
            f'<body class="login-page" data-screen="IN-00"><main class="login-bg">'
            f'<form class="login-card" action="{href("IN-01")}">'
            f'<div class="lc-head"><img src="assets/aimcoop-logo.png" alt="AIMCOOP logo" width="88" height="88">'
            f'<h1>AIMCOOP ERP</h1><p class="muted">The Choice of the Filipino, Since 1967</p></div>'
            f'{field("Employee ID", "EMP-0009", icon="id", fid="emp")}'
            f'{field("Password", "aimcoop2026", typ="password", icon="lock", fid="pw")}'
            f'<div class="login-row"><label class="checkbox"><input type="checkbox" checked> Remember me</label>'
            f'<a href="#">Forgot password?</a></div>'
            f'<a class="btn primary block" href="{href("IN-01")}">Log in</a>'
            f'</form><p class="login-foot">Minglanilla AIMCOOP · Poblacion Ward II, Minglanilla, Cebu</p></main>'
            f'<script src="app.js"></script></body></html>')

# ---------------------------------------------------------------- IN-01 Home
def in01():
    k = kpis(kpi("Total members", "1,248", "▲ 3.1% vs Oct"),
             kpi("Active loans", "412", "▲ 7 vs Oct"),
             kpi("Net income (Nov)", "₱18,181.57", "▲ ₱3,381.57 vs Oct"),
             kpi("Employees", "10", "No change", tone="flat"))
    desc = {
        "MM": ("MM-01", "Members, applications and share capital"),
        "LN": ("LN-01", "Loan applications, releases and collections"),
        "FA": ("FA-01", "Receipts, ledger, budget and statements"),
        "HR": ("HR-01", "Employees, attendance, leave and payroll"),
        "BI": ("BI-01", "Executive dashboards and alerts"),
        "IN": ("IN-02", "Data flows, logs, users and audit trail"),
    }
    tiles = []
    for key in ["MM", "LN", "FA", "HR", "BI", "IN"]:
        m = MODULES[key]
        code, d = desc[key]
        tiles.append(f'<a class="tile" href="{href(code)}" style="--mc:{m["color"]}">'
                     f'<span class="tile-ic">{ic(m["icon"], 22)}</span><h3>{E(m["name"])}</h3><p>{E(d)}</p>'
                     f'<span class="open">Open {ic("arrow-r", 16)}</span></a>')
    recent = [("Nov 16, 2026 11:20 AM", "INT-01", "MEM-2026-0019", "Success"),
              ("Nov 21, 2026 08:00 AM", "INT-06", "LN-2026-0003", "Success"),
              ("Nov 26, 2026 03:48 PM", "INT-03", "MEM-2026-0020", "Failed: member status is Pending"),
              ("Nov 30, 2026 05:00 PM", "INT-09", "Nov 2026 closing", "Success")]
    li = "".join(
        f'<li><span class="grow"><span class="row"><span class="tag">{e}</span>{idl(r)}</span>'
        f'<span class="cap">{d}</span></span>{badge("Failed" if s.startswith("Failed") else s)}</li>'
        + (f'<li class="note red" style="border:0;padding:10px 12px;margin-top:-4px">{ic("alert", 16)}<span class="cap" style="color:var(--ink)">{E(s)}</span></li>' if s.startswith("Failed") else "")
        for d, e, r, s in recent)
    act = card("Recent integration activity", f'<ul class="list">{li}</ul>',
               actions=f'<a href="{href("IN-03")}" class="btn ghost sm">View log</a>', span=4)
    body = k + grid(f'<section class="span-8"><div class="tiles">{"".join(tiles)}</div></section>', act)
    return page("IN-01", "Good afternoon, Jerome", body, sub="Here is AIMCOOP today, Nov 30, 2026.",
                actions=btn("Data flow monitor", "secondary", "activity", "IN-02"))

# ---------------------------------------------------------------- IN-02 Data flow
def in02():
    def node(key, cls):
        m = MODULES[key]
        name = m["name"] if key != "IN" else "Integration"
        return (f'<div class="node {cls}" style="--mc:{m["color"]}"><div class="n-head"><span class="n-ic">{ic(m["icon"], 18)}</span>{E(name)}</div>'
                f'<div class="row">{badge("Connected")}</div><span class="n-sync">Last sync Nov 30, 2026 5:00 PM</span></div>')
    flow = (f'<div class="flow">{node("MM","top")}{node("LN","top")}{node("FA","top")}{node("BI","top")}'
            f'<div class="layer">{ic("plug", 16)} Integration Layer</div>'
            f'<div class="bottom">{node("HR","")}</div></div>')
    routes = ("Member Management", "Loans & Credit"), ("Loans & Credit", "Finance & Accounting"), \
             ("Finance & Accounting", "Business Intelligence"), ("HR & Payroll", "Finance & Accounting"), \
             ("HR & Payroll", "Business Intelligence")
    arrows = "".join(f'<span><b>{E(a_)}</b>{ic("arrow-r", 14)}<b>{E(b_)}</b></span>' for a_, b_ in routes)
    diag = card("Module connections", flow + f'<div class="flow-arrows">{arrows}</div>',
                sub="Every arrow passes through the Integration Layer", span=12)
    rows = [[f'<span class="id">{e}</span>', E(t), mod_chip(s), f'<span class="wrap">{E(tg)}</span>', f'<span class="wrap cap">{E(d)}</span>']
            for e, t, s, tg, d in FLOWS]
    tbl = card("Integration events", table(["Event", "Trigger", "Source", "Target module(s)", "Data passed"], rows, cls="wrapcells"),
               actions=f'<a class="btn ghost sm" href="{href("IN-03")}">Open log</a>', span=12)
    return page("IN-02", "Data Flow Monitor", grid(diag, tbl),
                sub="Member → Loans → Finance → BI, with HR → Finance and BI. All 6 modules connected.",
                actions=btn("Refresh", "secondary", "refresh", attrs='data-toast="All modules synced Nov 30, 2026 5:00 PM"'))

# ---------------------------------------------------------------- IN-03 Log
def in03():
    rows = []
    for lid, dt, ev, ref, src, tgt, st in LOGS:
        failed = st.startswith("Failed")
        act = btn("Retry", "secondary", "refresh", size="sm", attrs='data-toast="LOG-0007 queued. Still blocked until MEM-2026-0020 is approved."') if failed else ""
        rows.append([f'<span class="id">{lid}</span>', f'<span class="nowrap">{dt}</span>', f'<span class="tag">{ev}</span>', idl(ref),
                     mod_chip(src), mod_chip(tgt), badge(st) if not failed else f'{badge(st)}', act])
    f = filters("Search log ID or reference…", ["Event: All", "Source module: All", "Status: All", "Nov 1–30, 2026"],
                btn("Export", "secondary", "download", attrs='data-toast="Integration log exported (8 rows)"'))
    body = kpis(kpi("Events logged (Nov)", "8"), kpi("Successful", "7", "87.5% success", tone="green"),
                kpi("Failed", "1", "LOG-0007 needs approval first", tone="red", value_cls="red"),
                kpi("Last event", "Nov 30, 5:00 PM", "INT-09 Month-end closing", tone="flat")) + \
        card(None, f + table(["Log ID", "Date & time", "Event", "Reference", "Source", "Target", "Status", ""], rows) +
             pager("Showing 1–8 of 8"), span=12, cls="")
    return page("IN-03", "Integration Log", body, sub="Every record passed between modules, Nov 1–30, 2026.")

# ---------------------------------------------------------------- IN-04 Master data
def in04():
    mrows = [[idl(m[0]), person(m[1]), badge(m[6]), badge(m[7]), E(m[4]), f'<span class="nowrap">{m[8]}</span>', peso(m[9])]
             for m in MEMBERS[:10]]
    p0 = table(["Member ID", "Name", "Type", "Status", "Barangay", "Joined", "Share capital"], mrows, num=(6,)) + pager("Showing 1–10 of 20")
    lrows = [[idl(l[0]), E(l[2]), E(l[3]), peso(l[4]), badge(l[13])] for l in LOANS]
    p1 = table(["Loan ID", "Member", "Type", "Principal", "Status"], lrows, num=(3,))
    erows = [[idl(e[0]), E(e[1]), E(e[2]), E(e[3]), badge(e[6])] for e in EMPLOYEES]
    p2 = table(["Employee ID", "Name", "Position", "Department", "Status"], erows)
    arows = [[f'<span class="id">{c[0]}</span>', E(c[1]), E(c[2]), E(c[3])] for c in COA]
    p3 = table(["Code", "Account", "Type", "Normal balance"], arows)
    t = tabs(["Members", "Loans", "Employees", "Accounts"], group="md", counts=[20, 12, 10, 19])
    body = card(None, t + panel("md", 0, p0) + panel("md", 1, p1) + panel("md", 2, p2) + panel("md", 3, p3), span=12)
    return page("IN-04", "Master Data Registry", body,
                sub="One shared record for each member, loan, employee and account. Every module reads from here.",
                actions=btn("Export", "secondary", "download", attrs='data-toast="Master data exported"'))

# ---------------------------------------------------------------- IN-05 Users & roles
def in05():
    rows = [[idl(u[0]), f'<span class="pname"><b>{E(u[1])}</b><small>{E(u[2])}</small></span>', badge(u[3], "blue" if u[3] != "Approver" else "green"), E(u[4]), badge("Active")]
            for u in ROLE_USERS]
    users = card("System users", table(["Employee ID", "Name / position", "Role", "Modules allowed", "Status"], rows),
                 sub="9 of 10 employees have system access. EMP-0010 has none.", span=12)
    mods = ["MM", "LN", "FA", "HR", "BI", "IN"]
    roles = [("Approver", set(mods)), ("Loans user", {"LN"}), ("Finance user", {"FA"}), ("Member Mgmt user", {"MM"}),
             ("HR user", {"HR"}), ("System Admin", {"IN"})]
    th = "".join(f'<th class="c" title="{E(MODULES[m]["name"])}">{m}</th>' for m in mods)
    tr = "".join(
        "<tr><td>" + E(r) + "</td>" + "".join(
            f'<td class="c">{"<span class=yes>" + ic("check", 16) + "</span>" if m in s else "<span class=no>–</span>"}</td>' for m in mods) + "</tr>"
        for r, s in roles)
    mat = (f'<div class="table-wrap"><table class="matrix"><thead><tr><th>Role</th>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
           f'<p class="cap">MM Members · LN Loans · FA Finance · HR HR &amp; Payroll · BI Business Intelligence · IN Integration</p>')
    perm = card("Role permissions", f'<div style="max-width:720px">{mat}</div>', sub="What each role can open", span=12)
    return page("IN-05", "Users & Roles", grid(users, perm), sub="Who can sign in and which modules each role opens.",
                actions=btn("Add user", "primary", "plus", attrs='data-toast="New user form opened"'))

# ---------------------------------------------------------------- IN-06 Audit trail
def in06():
    ev = [("Nov 30, 2026 5:00 PM", "EMP-0004", "Jocelyn A. Cañete", "Finance & Accounting", "Closed Nov 2026 books", "Nov 2026 closing"),
          ("Nov 27, 2026 3:10 PM", "EMP-0001", "Rosario T. Villacorta", "HR & Payroll", "Approved payroll", "PR-2026-11"),
          ("Nov 24, 2026 10:05 AM", "EMP-0002", "Ramon B. Abellana", "Loans & Credit", "Rejected loan application", "LN-2026-0012"),
          ("Nov 16, 2026 11:20 AM", "EMP-0001", "Rosario T. Villacorta", "Member Management", "Approved member application", "MEM-2026-0019"),
          ("Nov 12, 2026 2:30 PM", "EMP-0001", "Rosario T. Villacorta", "Loans & Credit", "Approved release", "LN-2026-0010")]
    rows = [[f'<span class="nowrap">{d}</span>', person(n, eid), mod_chip(m), E(a_), idl(r), '<span class="muted">—</span>'] for d, eid, n, m, a_, r in ev]
    f = filters("Search user, action or record…", ["Module: All", "User: All", "Nov 1–30, 2026"],
                btn("Export", "secondary", "download", attrs='data-toast="Audit trail exported"'))
    body = card(None, f + table(["Date & time", "User", "Module", "Action", "Record ID", "IP address"], rows) +
                '<p class="cap">IP addresses are not in the shared dataset yet, so the column is blank.</p>', span=12)
    return page("IN-06", "Audit Trail", body, sub="Approvals, rejections and closings across all modules, newest first.")

SCREEN_FUNCS = [in00, in01, in02, in03, in04, in05, in06]
