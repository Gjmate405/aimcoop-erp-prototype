"""Shared building blocks for the AIMCOOP ERP prototype generator."""
import html as _h
import math

E = _h.escape

# ---------------------------------------------------------------- modules
MODULES = {
    "HOME": dict(name="Home", short="Home", color="#1D5FBF", icon="home"),
    "MM": dict(name="Member Management", short="Members", color="#4FA3E0", icon="users"),
    "LN": dict(name="Loans & Credit", short="Loans", color="#2E9E5B", icon="banknote"),
    "FA": dict(name="Finance & Accounting", short="Finance", color="#1D5FBF", icon="landmark"),
    "HR": dict(name="HR & Payroll", short="HR", color="#E08A00", icon="briefcase"),
    "BI": dict(name="Business Intelligence", short="BI", color="#6A4FC4", icon="chart"),
    "IN": dict(name="Integration Hub", short="Hub", color="#D32F2F", icon="plug"),
}
NAV_ORDER = ["HOME", "MM", "LN", "FA", "HR", "BI", "IN"]

USERS = {
    "MM": ("Grace L. Pepito", "Member Services Officer", "GP"),
    "LN": ("Ramon B. Abellana", "Loans Officer", "RA"),
    "FA": ("Jocelyn A. Cañete", "Bookkeeper", "JC"),
    "HR": ("Maricel S. Ouano", "HR & Admin Officer", "MO"),
    "BI": ("Rosario T. Villacorta", "General Manager", "RV"),
    "IN": ("Jerome R. Baguio", "IT Staff / System Administrator", "JB"),
    "HOME": ("Jerome R. Baguio", "IT Staff / System Administrator", "JB"),
}

# code -> (file, nav label, module)
SCREENS = {}
def reg(code, slug, label, mod):
    SCREENS[code] = dict(file=f"{code.lower()}-{slug}.html", label=label, mod=mod)

reg("IN-00", "login", "Login", "IN")
reg("IN-01", "erp-home", "ERP Home", "HOME")
reg("IN-02", "data-flow-monitor", "Data Flow Monitor", "IN")
reg("IN-03", "integration-log", "Integration Log", "IN")
reg("IN-04", "master-data-registry", "Master Data Registry", "IN")
reg("IN-05", "users-and-roles", "Users & Roles", "IN")
reg("IN-06", "audit-trail", "Audit Trail", "IN")
reg("MM-01", "members-dashboard", "Dashboard", "MM")
reg("MM-02", "member-list", "Members", "MM")
reg("MM-03", "member-profile", "Member Profile", "MM")
reg("MM-04", "new-member-application", "New Application", "MM")
reg("MM-05", "application-approval", "Applications", "MM")
reg("MM-06", "share-capital", "Share Capital", "MM")
reg("MM-07", "member-reports", "Reports", "MM")
reg("LN-01", "loans-dashboard", "Dashboard", "LN")
reg("LN-02", "loan-applications", "Loans", "LN")
reg("LN-03", "new-loan-application", "New Application", "LN")
reg("LN-04", "evaluation-approval", "Evaluation & Approval", "LN")
reg("LN-05", "loan-details", "Loan Details", "LN")
reg("LN-06", "payment-recording", "Payments", "LN")
reg("LN-07", "collections", "Collections", "LN")
reg("LN-08", "loan-reports", "Reports", "LN")
reg("FA-01", "finance-dashboard", "Dashboard", "FA")
reg("FA-02", "transactions", "Transactions", "FA")
reg("FA-03", "chart-of-accounts", "Chart of Accounts", "FA")
reg("FA-04", "general-ledger", "General Ledger", "FA")
reg("FA-05", "payables-receivables", "Payables & Receivables", "FA")
reg("FA-06", "budget-vs-actual", "Budget vs Actual", "FA")
reg("FA-07", "financial-reports", "Financial Reports", "FA")
reg("HR-01", "hr-dashboard", "Dashboard", "HR")
reg("HR-02", "employee-list", "Employees", "HR")
reg("HR-03", "employee-profile", "Employee Profile", "HR")
reg("HR-04", "attendance", "Attendance", "HR")
reg("HR-05", "leave-overtime", "Leave & Overtime", "HR")
reg("HR-06", "payroll-processing", "Payroll", "HR")
reg("HR-07", "payslip", "Payslip", "HR")
reg("HR-08", "hr-reports", "Reports", "HR")
reg("BI-01", "executive-overview", "Executive Overview", "BI")
reg("BI-02", "membership-analytics", "Membership", "BI")
reg("BI-03", "loan-portfolio", "Loan Portfolio", "BI")
reg("BI-04", "financial-performance", "Financial Performance", "BI")
reg("BI-05", "workforce-analytics", "Workforce", "BI")
reg("BI-06", "alerts-insights", "Alerts & Insights", "BI")

MOD_HOME = {"HOME": "IN-01", "MM": "MM-01", "LN": "LN-01", "FA": "FA-01",
            "HR": "HR-01", "BI": "BI-01", "IN": "IN-02"}

def href(code):
    return SCREENS[code]["file"]

def a(code, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a href="{href(code)}"{c}>{text}</a>'

# ---------------------------------------------------------------- icons (Lucide, 24 grid)
ICONS = {
    "home": '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "banknote": '<rect width="20" height="12" x="2" y="6" rx="2"/><circle cx="12" cy="12" r="2"/><path d="M6 12h.01M18 12h.01"/>',
    "landmark": '<path d="M3 22h18"/><path d="M6 18v-7"/><path d="M10 18v-7"/><path d="M14 18v-7"/><path d="M18 18v-7"/><path d="M12 2 20 7H4z"/>',
    "briefcase": '<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
    "plug": '<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/>',
    "settings": '<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/>',
    "logout": '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="m16 17 5-5-5-5"/><path d="M21 12H9"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
    "menu": '<path d="M4 12h16"/><path d="M4 6h16"/><path d="M4 18h16"/>',
    "plus": '<path d="M5 12h14"/><path d="M12 5v14"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "alert": '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
    "printer": '<path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect width="12" height="8" x="6" y="14"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M16 13H8"/><path d="M16 17H8"/><path d="M10 9H8"/>',
    "calendar": '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
    "chev-r": '<path d="m9 18 6-6-6-6"/>',
    "chev-d": '<path d="m6 9 6 6 6-6"/>',
    "chev-l": '<path d="m15 18-6-6 6-6"/>',
    "arrow-r": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "eye": '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
    "refresh": '<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>',
    "upload": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m17 8-5-5-5 5"/><path d="M12 3v12"/>',
    "filter": '<path d="M22 3H2l8 9.46V19l4 2v-8.54z"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "lock": '<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/>',
    "activity": '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
    "grid": '<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>',
    "more": '<circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/><circle cx="5" cy="12" r="1"/>',
    "trend": '<path d="m22 7-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>',
    "save": '<path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><path d="M17 21v-8H7v8"/><path d="M7 3v5h8"/>',
    "send": '<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>',
    "undo": '<path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>',
    "id": '<rect width="20" height="16" x="2" y="4" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M15 9h3"/><path d="M15 13h3"/><path d="M6 17c.5-1.5 1.7-2 3-2s2.5.5 3 2"/>',
}

def ic(name, size=20, cls="ic"):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{ICONS[name]}</svg>')

# ---------------------------------------------------------------- formatting
def peso(v, sign=False):
    neg = v < 0
    s = f"₱{abs(v):,.2f}"
    if neg:
        return "−" + s
    return ("+" + s) if sign and v > 0 else s

def short_peso(v):
    if v == 0:
        return "₱0"
    if abs(v) >= 1_000_000:
        return f"₱{v/1_000_000:.2f}M"
    if abs(v) >= 1_000:
        return f"₱{v/1_000:.0f}K"
    return f"₱{v:,.0f}"

STATUS_TONE = {
    "active": "green", "paid": "green", "success": "green", "approved & posted": "green",
    "fully paid": "gray", "regular": "blue", "connected": "green", "verified": "green",
    "pending": "amber", "for verification": "amber", "pending evaluation": "amber",
    "unpaid": "amber", "upcoming": "gray", "medium": "amber", "probationary": "amber",
    "overdue": "red", "rejected": "red", "missed": "red", "high": "red",
    "approved": "blue", "info": "blue", "inactive": "gray", "associate": "gray",
}

def badge(text, tone=None):
    t = tone or STATUS_TONE.get(text.lower(), None)
    if t is None:
        t = "red" if text.lower().startswith("failed") else "gray"
    return f'<span class="badge {t}">{E(text)}</span>'

def initials(name):
    parts = [p for p in name.replace(".", "").split() if len(p) > 1]
    return (parts[0][0] + parts[-1][0]).upper()

def person(name, sub=None, ini=None):
    s = f'<small>{E(sub)}</small>' if sub else ""
    return (f'<span class="person"><span class="avatar sm">{ini or initials(name)}</span>'
            f'<span class="pname"><b>{E(name)}</b>{s}</span></span>')

# ---------------------------------------------------------------- components
def btn(text, kind="primary", icon=None, href_code=None, attrs="", size=""):
    i = ic(icon, 16) if icon else ""
    cls = f"btn {kind} {size}".strip()
    if href_code:
        return f'<a class="{cls}" href="{href(href_code)}" {attrs}>{i}<span>{text}</span></a>'
    return f'<button type="button" class="{cls}" {attrs}>{i}<span>{text}</span></button>'

def kpi(label, value, delta=None, tone="", note=None, value_cls=""):
    d = ""
    if delta:
        up = delta.startswith("▲")
        dcls = "up" if up else ("down" if delta.startswith("▼") else "flat")
        if tone:
            dcls = tone
        d = f'<p class="delta {dcls}">{E(delta)}</p>'
    if note:
        d += f'<p class="kpi-note">{E(note)}</p>'
    wide = " wide" if len(value) >= 12 else ""
    return (f'<div class="kpi{wide}"><p class="kpi-label">{E(label)}</p>'
            f'<p class="kpi-value {value_cls}">{E(value)}</p>{d}</div>')

def kpis(*items, cols=4):
    return f'<section class="kpis cols-{cols}">{"".join(items)}</section>'

def card(title=None, body="", actions="", span=12, cls="", sub=None):
    head = ""
    if title or actions:
        s = f'<p class="card-sub">{E(sub)}</p>' if sub else ""
        head = (f'<div class="card-head"><div><h2>{E(title or "")}</h2>{s}</div>'
                f'<div class="card-actions">{actions}</div></div>')
    return f'<section class="card span-{span} {cls}">{head}{body}</section>'

def grid(*cards):
    return f'<div class="grid">{"".join(cards)}</div>'

def table(headers, rows, num=(), cls="", foot=None, row_attrs=None, wrap=True):
    """headers: list of str; rows: list of lists of html; num: indexes right-aligned."""
    th = "".join(f'<th class="{"num" if i in num else ""}">{E(h)}</th>' for i, h in enumerate(headers))
    body = []
    for r_i, r in enumerate(rows):
        ra = row_attrs[r_i] if row_attrs else ""
        tds = "".join(
            f'<td data-l="{E(headers[i])}" class="{"num" if i in num else ""}">{c}</td>'
            for i, c in enumerate(r))
        body.append(f"<tr {ra}>{tds}</tr>")
    tf = ""
    if foot:
        tf = "<tfoot><tr>" + "".join(
            f'<td data-l="{E(headers[i])}" class="{"num" if i in num else ""}">{c}</td>'
            for i, c in enumerate(foot)) + "</tr></tfoot>"
    t = f'<table class="data stack {cls}"><thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody>{tf}</table>'
    return f'<div class="table-wrap">{t}</div>' if wrap else t

def field(label, value="", typ="text", icon=None, ph="", helper=None, cls="", fid=None, select=False, err=False):
    fid = fid or ("f-" + "".join(ch for ch in label.lower() if ch.isalnum())[:24])
    i = f'<span class="field-ic">{ic(icon, 18)}</span>' if icon else ""
    h = f'<small class="helper{" err" if err else ""}">{E(helper)}</small>' if helper else ""
    if select:
        ctl = (f'<span class="select"><select id="{fid}"><option>{E(value)}</option></select>'
               f'{ic("chev-d", 18, "ic sel-ic")}</span>')
    else:
        ctl = (f'<span class="input{" has-ic" if icon else ""}{" err" if err else ""}">'
               f'<input id="{fid}" type="{typ}" value="{E(value)}" placeholder="{E(ph)}">{i}</span>')
    return f'<label class="field {cls}" for="{fid}"><span class="flabel">{E(label)}</span>{ctl}{h}</label>'

def search_box(ph, fid):
    return (f'<label class="input has-ic left search-f" for="{fid}">{ic("search", 18)}'
            f'<input id="{fid}" type="search" placeholder="{E(ph)}" aria-label="{E(ph)}"></label>')

def select_chip(label, fid):
    return (f'<span class="select"><select id="{fid}" aria-label="{E(label)}"><option>{E(label)}</option></select>'
            f'{ic("chev-d", 18, "ic sel-ic")}</span>')

def filters(search_ph, selects, extra=""):
    s = search_box(search_ph, "flt-search")
    sel = "".join(select_chip(x, f"flt-{i}") for i, x in enumerate(selects))
    return f'<div class="filters">{s}{sel}<span class="spacer"></span>{extra}</div>'

def tabs(items, active=0, group="t", counts=None):
    out = []
    for i, it in enumerate(items):
        c = f' <span class="count">{counts[i]}</span>' if counts and counts[i] is not None else ""
        out.append(f'<button type="button" class="tab{" on" if i == active else ""}" data-tab="{group}-{i}" '
                   f'role="tab" aria-selected="{"true" if i == active else "false"}">{E(it)}{c}</button>')
    return f'<div class="tabs" role="tablist" data-group="{group}">{"".join(out)}</div>'

def panel(group, i, body, active=0):
    hid = "" if i == active else " hidden"
    return f'<div class="tab-panel" data-panel="{group}-{i}"{hid}>{body}</div>'

def stepper(steps, current, done=None, failed=None, vertical=False):
    done = done if done is not None else set(range(current))
    out = []
    for i, s in enumerate(steps):
        if failed is not None and i == failed:
            st, mark = "failed", ic("x", 14)
        elif i in done:
            st, mark = "done", ic("check", 14)
        elif i == current:
            st, mark = "current", str(i + 1)
        else:
            st, mark = "todo", str(i + 1)
        out.append(f'<li class="step {st}"><span class="dot">{mark}</span><span class="slabel">{E(s)}</span></li>')
    return f'<ol class="stepper{" vertical" if vertical else ""}">{"".join(out)}</ol>'

def dl(pairs, cols=2):
    items = "".join(f'<div><dt>{E(k)}</dt><dd>{v}</dd></div>' for k, v in pairs)
    return f'<dl class="dl cols-{cols}">{items}</dl>'

def mod_chip(mod_name):
    key = next((k for k, m in MODULES.items() if m["name"] == mod_name or
                (k == "IN" and mod_name.startswith("Integration"))), None)
    col = MODULES[key]["color"] if key else "#5B6475"
    return f'<span class="mchip" style="--mc:{col}"><i></i>{E(mod_name)}</span>'

def checklist(items):
    out = []
    for text, ok in items:
        if ok is True:
            cls, i = "ok", ic("check", 16)
        elif ok is False:
            cls, i = "bad", ic("x", 16)
        else:
            cls, i = "wait", ic("clock", 16)
        out.append(f'<li class="{cls}"><span class="ci">{i}</span><span>{text}</span></li>')
    return f'<ul class="checks">{"".join(out)}</ul>'

def pager(text):
    return (f'<div class="pager"><span>{E(text)}</span><span class="pg">'
            f'<button type="button" class="icon-btn sm" aria-label="Previous page">{ic("chev-l", 16)}</button>'
            f'<button type="button" class="pgn on">1</button><button type="button" class="pgn">2</button>'
            f'<button type="button" class="icon-btn sm" aria-label="Next page">{ic("chev-r", 16)}</button></span></div>')

# ---------------------------------------------------------------- charts (HTML + SVG, no canvas)
def nice_max(v):
    if v <= 0:
        return 1
    exp = 10 ** math.floor(math.log10(v))
    for m in (1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10):
        if m * exp >= v:
            return m * exp
    return 10 * exp

def legend(items):
    return '<ul class="legend">' + "".join(
        f'<li><i style="background:{c}"></i>{E(l)}</li>' for l, c in items) + "</ul>"

def bar_chart(cats, series, fmt=short_peso, ymax=None, ticks=4, height=220, label_all=True, tick_fmt=None):
    """series: list of (name, values, color). Grouped vertical bars, baseline zero."""
    top = max(max(v) for _, v, _ in series)
    ymax = ymax or nice_max(top * 1.08)
    tick_fmt = tick_fmt or fmt
    ylab = "".join(f'<span style="bottom:{i/ticks*100:.2f}%">{E(tick_fmt(ymax*i/ticks))}</span>' for i in range(ticks + 1))
    gl = "".join(f'<i style="bottom:{i/ticks*100:.2f}%"></i>' for i in range(ticks + 1))
    groups = []
    for ci, c in enumerate(cats):
        bars = []
        for name, vals, col in series:
            v = vals[ci]
            h = v / ymax * 100
            lab = f'<span class="bv">{E(fmt(v))}</span>' if label_all or ci == len(cats) - 1 else ""
            bars.append(f'<div class="bar" style="height:{h:.2f}%;--c:{col}" title="{E(name)}, {E(c)}: {E(fmt(v))}">{lab}</div>')
        groups.append(f'<div class="bgroup"><div class="bars">{"".join(bars)}</div><span class="xl">{E(c)}</span></div>')
    leg = legend([(n, c) for n, _, c in series]) if len(series) > 1 else ""
    multi = " multi" if len(series) > 1 else ""
    return (f'<div class="chart barchart{multi}" style="--h:{height}px"><div class="yaxis">{ylab}</div>'
            f'<div class="plot"><div class="gl">{gl}</div><div class="groups">{"".join(groups)}</div></div></div>{leg}')

def line_chart(cats, series, fmt, ymin, ymax, ticks=4, height=220, tick_fmt=None, label="last"):
    """series: list of (name, values, color). Points labelled directly."""
    tick_fmt = tick_fmt or fmt
    n = len(cats)
    ylab = "".join(f'<span style="bottom:{i/ticks*100:.2f}%">{E(tick_fmt(ymin+(ymax-ymin)*i/ticks))}</span>' for i in range(ticks + 1))
    gl = "".join(f'<i style="bottom:{i/ticks*100:.2f}%"></i>' for i in range(ticks + 1))
    svgs, dots = [], []
    for si, (name, vals, col) in enumerate(series):
        pts = []
        for i, v in enumerate(vals):
            x = (i + 0.5) / n * 100
            y = 100 - (v - ymin) / (ymax - ymin) * 100
            pts.append(f"{x:.2f},{y:.2f}")
            show = label == "all" or (label == "last" and i == n - 1)
            lab = f'<span class="pv">{E(fmt(v))}</span>' if show else ""
            pos = "below" if (si == 1 and len(series) > 1 and vals[i] < series[0][1][i]) else ""
            dots.append(f'<span class="pt {pos}" style="left:{x:.2f}%;top:{y:.2f}%;--c:{col}" '
                        f'title="{E(name)}, {E(cats[i])}: {E(fmt(v))}">{lab}</span>')
        svgs.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2" '
                    f'vector-effect="non-scaling-stroke" stroke-linejoin="round" stroke-linecap="round"/>')
    xl = "".join(f'<span style="left:{(i+0.5)/n*100:.2f}%">{E(c)}</span>' for i, c in enumerate(cats))
    leg = legend([(nm, c) for nm, _, c in series]) if len(series) > 1 else ""
    return (f'<div class="chart linechart" style="--h:{height}px"><div class="yaxis">{ylab}</div>'
            f'<div class="plot"><div class="gl">{gl}</div>'
            f'<svg class="lines" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{"".join(svgs)}</svg>'
            f'{"".join(dots)}<div class="xaxis">{xl}</div></div></div>{leg}')

def donut(parts, center_value, center_label, size=168, fmt=None):
    total = sum(v for _, v, _ in parts)
    r = 15.915
    off = 25.0
    segs = []
    gap = 0.8 if len(parts) > 1 else 0
    for name, v, col in parts:
        pct = v / total * 100
        segs.append(f'<circle cx="21" cy="21" r="{r}" fill="none" stroke="{col}" stroke-width="5.2" '
                    f'stroke-dasharray="{max(pct-gap,0.1):.3f} {100-max(pct-gap,0.1):.3f}" stroke-dashoffset="{off:.3f}">'
                    f'<title>{E(name)}: {E(fmt(v) if fmt else str(v))}</title></circle>')
        off -= pct
    svg = (f'<svg width="{size}" height="{size}" viewBox="0 0 42 42" role="img" aria-label="{E(center_label)}">'
           f'<circle cx="21" cy="21" r="{r}" fill="none" stroke="#F1F4F9" stroke-width="5.2"/>{"".join(segs)}</svg>')
    leg = "".join(
        f'<li><i style="background:{c}"></i><span class="ln">{E(n)}</span>'
        f'<span class="lv">{E(fmt(v) if fmt else f"{v:,}")}</span><span class="lp">{v/total*100:.1f}%</span></li>'
        for n, v, c in parts)
    return (f'<div class="donut"><div class="donut-ring" style="width:{size}px;height:{size}px">{svg}'
            f'<div class="donut-c"><b>{E(center_value)}</b><small>{E(center_label)}</small></div></div>'
            f'<ul class="dlegend">{leg}</ul></div>')

def hbars(rows, color, fmt=str, vmax=None):
    vmax = vmax or max(v for _, v in rows)
    out = []
    for label, v in rows:
        w = v / vmax * 100
        out.append(f'<li><span class="hl">{E(label)}</span><span class="htrack"><i style="width:{w:.2f}%;background:{color}"></i></span>'
                   f'<span class="hv">{E(fmt(v))}</span></li>')
    return f'<ul class="hbars">{"".join(out)}</ul>'

def progress(pct, tone="blue"):
    w = min(pct, 100)
    return f'<span class="prog {tone}"><i style="width:{w:.1f}%"></i></span>'
