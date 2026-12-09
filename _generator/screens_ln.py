from core import *
from shell import page
from data import *
from screens_in import idl

ACC = MODULES["LN"]["color"]
LBY = {l[0]: l for l in LOANS}

def ln01():
    k = kpis(kpi("Active loans", "412", "▲ 7 vs Oct"), kpi("Outstanding balance", "₱21,640,000.00", "▲ 1.2% vs Oct"),
             kpi("Collection rate", "90.0%", "▲ 1.0 pt vs Oct · target 95%"),
             kpi("Overdue loans", "37", "▲ 2 vs Oct", tone="red", value_cls="red"))
    rel = card("Loans released", bar_chart(MONTHS, [("Released", TREND["released"], ACC)], ymax=2500000, ticks=5,
                                           tick_fmt=lambda v: f"₱{v/1e6:.1f}M"), sub="Sep–Nov 2026", span=6)
    coll = card("Collection rate", line_chart(MONTHS, [("Collection rate", TREND["coll_rate"], ACC)], fmt=lambda v: f"{v:.1f}%",
                                              ymin=85, ymax=95, ticks=5, label="all", tick_fmt=lambda v: f"{v:.0f}%"),
                sub="Collected ÷ due · target 95%", span=6)
    od = [[idl("LN-2026-0003"), person("Roberto S. Ybañez", "MEM-2026-0004"), '<span class="badge red">2 missed</span>', peso(72000),
           btn("Open", "ghost", None, "LN-05", size="sm")],
          [idl("LN-2026-0007"), person("Marites B. Pacaña", "MEM-2026-0009"), '<span class="badge red">1 missed</span>', peso(12000),
           btn("Open", "ghost", None, "LN-07", size="sm")]]
    odc = card("Overdue accounts", table(["Loan ID", "Member", "Missed", "Balance", ""], od, num=(3,)),
               sub="Sample of the 37 overdue loans (₱1,840,000.00 overdue balance)",
               actions=f'<a class="btn ghost sm" href="{href("LN-07")}">Collections</a>', span=12)
    return page("LN-01", "Loans Dashboard", k + grid(rel, coll, odc), sub="Loan portfolio as of Nov 30, 2026.",
                actions=btn("New Loan Application", "primary", "plus", "LN-03"))

def ln02():
    rows, attrs = [], []
    for l in LOANS:
        st = l[13]
        rows.append([idl(l[0]), person(l[2], l[1]), E(l[3]), peso(l[4]), f'{l[5]} mos', peso(l[8]), peso(l[16]), badge(st)])
        link = {"LN-2026-0003": "LN-05", "LN-2026-0011": "LN-04", "LN-2026-0012": "LN-04"}.get(l[0])
        key = st.lower().replace(" ", "-")
        attrs.append(f'data-status="{key}"' + (f' data-href="{href(link)}"' if link else ""))
    groups = [("All", "all"), ("Pending", "pending-evaluation"), ("Active", "active"), ("Overdue", "overdue"),
              ("Fully Paid", "fully-paid"), ("Rejected", "rejected")]
    counts = [12, 1, 7, 2, 1, 1]
    tb = '<div class="tabs" role="tablist" data-group="lt">' + "".join(
        f'<button type="button" class="tab{" on" if i == 0 else ""}" data-tab="lt-{i}" data-filter="{k_}" role="tab">{E(n)} <span class="count">{c}</span></button>'
        for i, ((n, k_), c) in enumerate(zip(groups, counts))) + "</div>"
    f = filters("Search loan ID or member…", ["Type: All", "Status: All", "Date applied: Any"],
                btn("Export", "secondary", "download", attrs='data-toast="Loan list exported"'))
    body = card(None, tb + f + table(["Loan ID", "Member", "Type", "Principal", "Term", "Amortization", "Balance", "Status"],
                                     rows, num=(3, 4, 5, 6), row_attrs=attrs) + pager("Showing 1–12 of 12 sample loans"), span=12)
    return page("LN-02", "Loans", body, sub="12 sample loans. Balances are outstanding principal as of Nov 30, 2026.",
                actions=btn("New Loan Application", "primary", "plus", "LN-03"))

def ln03():
    member = (f'<p class="form-section">Member</p>'
              f'<div class="row between" style="padding:14px 16px;border:1px solid var(--line);border-radius:8px">'
              f'{person("Antonio V. Cabahug", "MEM-2026-0012 · Regular")}{badge("Active")}'
              f'<span class="cap">Share capital <b class="tnum" style="color:var(--ink)">₱25,000.00</b></span>'
              f'<span class="cap">Max loanable <b class="tnum" style="color:var(--ink)">₱75,000.00</b></span>'
              f'<span class="badge green">{ic("check", 14)}&nbsp;Eligible</span></div>')
    details = (f'<p class="form-section">Loan details</p><div class="form-grid">'
               f'{field("Loan type", "Emergency Loan", select=True, helper="Up to 6 months · medical, calamity or urgent needs")}'
               f'{field("Amount", "₱12,000.00", helper="Within the ₱75,000.00 limit")}'
               f'{field("Term", "6 months", select=True)}{field("Purpose", "Medical expenses")}</div>')
    form = (f'<form class="stack-v">{member}{details}<div class="form-actions"><a class="btn ghost left" href="{href("LN-02")}">Cancel</a>'
            f'{btn("Submit for evaluation", "primary", "send", attrs=f"data-toast=\"LN-2026-0011 submitted for evaluation\" data-go=\"{href("LN-04")}\"")}</div></form>')
    comp = ('<div class="sumrow"><span class="muted">Principal</span><span class="v">₱12,000.00</span></div>'
            '<div class="sumrow"><span class="muted">Interest 1%/month × 6</span><span class="v">₱720.00</span></div>'
            '<div class="sumrow total"><span>Total payable</span><span class="v">₱12,720.00</span></div>'
            '<div class="sumrow"><span class="muted">Monthly amortization</span><span class="v strong">₱2,120.00</span></div>'
            '<div class="divider"></div>'
            '<div class="sumrow"><span class="muted">Processing fee 2%</span><span class="v">−₱240.00</span></div>'
            '<div class="sumrow total big"><span>Net proceeds</span><span class="v">₱11,760.00</span></div>'
            f'<p class="cap">Eligibility checked with Member Management (INT-03).</p>')
    return page("LN-03", "New Loan Application", grid(card(None, form, span=8), card("Computation", comp, span=4)),
                sub="Loan application for Active members only.", crumbs=[("Loans & Credit", "LN-01"), ("Loans", "LN-02"), ("New application", "LN-03")])

def ln04():
    # Shown as the General Manager (manuscript 3.1, 3.2, 4.1 steps 3-4, Table 4.1). Same records as LN-02 and LN-03.
    gm = ("Rosario T. Villacorta", "General Manager", "RV")
    qid = lambda x, pane: f'<a class="id" href="#{x}" data-pane-go="{pane}">{E(x)}</a>'
    q = [[qid("LN-2026-0011", "p-0011"), '<span class="pname"><b>Antonio V. Cabahug</b><small>Emergency Loan</small></span>', peso(12000), badge("Pending Evaluation")],
         [qid("LN-2026-0012", "p-0012"), '<span class="pname"><b>Jennifer A. Lumapas</b><small>Salary Loan</small></span>', peso(40000), badge("Rejected")]]
    queue = card("Queue", table(["Loan ID", "Member", "Amount", "Status"], q, num=(2,),
                                row_attrs=['class="sel" data-pane-row="p-0011"', 'data-pane-row="p-0012"']), span=6)
    p11 = (f'<div class="stack-v" data-pane="p-0011"><div class="row between"><div><h3>LN-2026-0011</h3><p class="muted">Antonio V. Cabahug · MEM-2026-0012 · Emergency Loan</p></div>{badge("Pending Evaluation")}</div>'
           + stepper(["Application", "Evaluation", "Approval"], 1) +
           dl([("Amount", "₱12,000.00"), ("Term", "6 months"), ("Amortization", "₱2,120.00"), ("Purpose", "Medical expenses")], cols=2) +
           '<p class="form-section">Eligibility checklist</p>' +
           checklist([("Member active", True), ("No overdue loans", True),
                      ("Amount ≤ 3× share capital <span class='cap'>(share capital ₱25,000.00, max ₱75,000.00)</span>", True)]) +
           f'<div class="note green">{ic("check", 18)}<span>Checked by Credit Investigator EMP-0003 Liza M. Ygot. Waiting for the General Manager\'s decision.</span></div>'
           f'{field("Remarks", "", ph="Add a remark for this decision", fid="f-remarks-0011")}'
           f'<div class="row">{btn("Approve", "primary", "check", attrs="data-toast=\"LN-2026-0011 approved by the General Manager\"")}'
           f'{btn("Reject", "danger-o", "x", attrs="data-toast=\"LN-2026-0011 rejected with remark\"")}'
           f'{btn("Return to Loans Officer", "secondary", "undo", attrs="data-toast=\"LN-2026-0011 returned to the Loans Officer with remark\"")}</div></div>')
    p12 = (f'<div class="stack-v" data-pane="p-0012" hidden><div class="row between"><div><h3>LN-2026-0012</h3><p class="muted">Jennifer A. Lumapas · MEM-2026-0007 · Salary Loan</p></div>{badge("Rejected")}</div>'
           + stepper(["Application", "Evaluation", "Approval"], 2, done={0, 1}, failed=2) +
           dl([("Amount", "₱40,000.00"), ("Term", "12 months"), ("Amortization", "₱3,733.33"), ("Applied", "Nov 20, 2026")], cols=2) +
           '<p class="form-section">Eligibility checklist</p>' +
           checklist([("Member active", True), ("No overdue loans", True),
                      ("Amount ≤ 3× share capital <span class='cap'>(share capital ₱10,000.00, max ₱30,000.00)</span>", False)]) +
           f'<div class="note red">{ic("alert", 18)}<span>Rejected Nov 24, 2026: amount exceeds 3x share capital.</span></div></div>')
    det = p11 + p12
    return page("LN-04", "Evaluation & Approval", grid(queue, card(None, det, span=6)),
                sub="Applications waiting for evaluation or a decision.", user=gm)

def ln05():
    l = LBY["LN-2026-0003"]
    head = (f'<div class="profile"><div class="pinfo"><h2>LN-2026-0003</h2><div class="meta">'
            f'{person("Roberto S. Ybañez", "MEM-2026-0004")}<span>Business Loan</span>{badge("Overdue")}</div></div>'
            f'{btn("Record payment", "primary", "plus", "LN-06")}</div>')
    k = kpis(kpi("Principal", "₱96,000.00"), kpi("Term", "24 months"), kpi("Interest", "₱23,040.00"),
             kpi("Monthly amortization", "₱4,960.00"), kpi("Outstanding principal", "₱72,000.00"),
             kpi("Penalty due", "₱198.40", tone="red", value_cls="red"), cols=3)
    sched = [("1", "Apr 20, 2026", "Paid"), ("2", "May 20, 2026", "Paid"), ("3", "Jun 20, 2026", "Paid"), ("4", "Jul 20, 2026", "Paid"),
             ("5", "Aug 20, 2026", "Paid"), ("6", "Sep 20, 2026", "Paid"), ("7", "Oct 20, 2026", "Missed"),
             ("8", "Nov 20, 2026", "Missed"), ("9", "Dec 20, 2026", "Upcoming")]
    rows = [[n, f'<span class="nowrap">{d}</span>', peso(4000), peso(960), peso(4960), badge(s)] for n, d, s in sched]
    attrs = ['class="miss"' if s == "Missed" else "" for _, _, s in sched]
    tbl = card("Amortization schedule", table(["Installment", "Due date", "Principal", "Interest", "Amortization", "Status"], rows,
                                               num=(2, 3, 4), row_attrs=attrs) + '<p class="cap">Showing installments 1–9 of 24</p>', span=8)
    side = card("Account", dl([("Released", "Mar 20, 2026"), ("Net proceeds", "₱94,080.00"), ("Installments paid", "6 of 24"),
                               ("Missed", "2 (Oct 20, Nov 20)"), ("Outstanding total", "₱89,280.00"), ("Loan officer", "EMP-0002 Ramon B. Abellana")], cols=1) +
                f'<div class="note red">{ic("alert", 18)}<span>Collector visit scheduled Dec 3, 2026.</span></div>', span=4)
    return page("LN-05", "Loan Details", card(None, head, span=12) + k + grid(tbl, side),
                crumbs=[("Loans & Credit", "LN-01"), ("Loans", "LN-02"), ("LN-2026-0003", "LN-05")])

def ln06():
    form = (f'<form class="stack-v"><div class="form-grid cols-1" style="grid-template-columns:1fr">'
            f'{field("Loan ID", "LN-2026-0006", icon="search")}{field("Member", "Rogelio T. Montecillo (MEM-2026-0008)")}'
            f'{field("Amount", "₱6,720.00", helper="Installment 5 · principal ₱6,000.00 + interest ₱720.00")}'
            f'{field("OR no.", "OR-000107")}{field("Date", "2026-11-25", typ="date")}'
            f'{field("Received by", "EMP-0005 Mark Anthony P. Rosales", select=True)}</div>'
            f'{btn("Save payment", "primary", "check", attrs="data-toast=\"Payment posted and sent to Finance\"")}</form>')
    rows = [[f'<span class="id">{p[0]}</span>', f'<span class="nowrap">{p[1]}</span>', idl(p[2]), E(p[4]), f'<span class="nowrap">{p[5]}</span>', peso(p[7])] for p in PAYMENTS]
    total = sum(p[7] for p in PAYMENTS)
    tbl = card("Payments posted in Nov 2026", table(["Payment ID", "OR no.", "Loan ID", "Member", "Date", "Amount"], rows, num=(5,),
                                                     foot=["Total", "", "", "", "", peso(total)]),
               sub="Each payment creates a Finance receipt (INT-05)", span=8)
    # Shown as the Cashier (manuscript 3.1, 3.2, 4.1 step 6, Table 4.1).
    return page("LN-06", "Payments", grid(card("Record payment", form, span=4), tbl),
                sub="Record over-the-counter loan payments.", user=("Mark Anthony P. Rosales", "Cashier", "MR"))

def ln07():
    k = kpis(kpi("Amount due (Nov)", "₱2,180,000.00"), kpi("Collected", "₱1,962,000.00"),
             kpi("Collection rate", "90.0%", "Target 95%", tone="red"), kpi("Delinquency rate", "8.5%", "Target ≤ 5%", tone="red", value_cls="red"))
    acts = lambda: (f'<span class="row-actions v">{btn("Send reminder", "secondary", "message", size="sm", attrs="data-toast=\"Reminder SMS queued\"")}'
                    f'{btn("Log visit", "ghost", "pin", size="sm", attrs="data-toast=\"Visit logged\"")}</span>')
    rows = [[idl("LN-2026-0003"), f'<span class="pname"><b>Roberto S. Ybañez</b><small>Lipata · <span class="nowrap">0995 445 6404</span></small></span>', '<span class="nowrap">Oct 20 &amp; Nov 20</span>', peso(9920), peso(198.40),
             "Liza M. Ygot", '<span class="wrap">Visit scheduled Dec 3, 2026</span>', acts()],
            [idl("LN-2026-0007"), f'<span class="pname"><b>Marites B. Pacaña</b><small>Pakigne · <span class="nowrap">0917 990 1409</span></small></span>', "Nov 5", peso(3180), peso(63.60),
             "Liza M. Ygot", '<span class="wrap">Reminder SMS sent Nov 12, 2026</span>', acts()]]
    tbl = card("Overdue accounts", table(["Loan ID", "Member", "Missed", "Past due", "Penalty", "Collector", "Last action", ""], rows, num=(3, 4)),
               sub="Sample of the 37 overdue loans", span=12)
    return page("LN-07", "Collections", k + tbl, sub="Overdue and collection monitoring, Nov 2026.")

def ln08():
    reps = [("rel", "banknote", "Loan releases", "₱2,350,000.00", "31 loans released in Nov 2026"),
            ("aging", "clock", "Aging of receivables", "3 buckets", "Current, 1–30 and 31–60 days"),
            ("coll", "trend", "Collection report", "90.0%", "₱1,962,000.00 of ₱2,180,000.00"),
            ("type", "chart", "Loans by type", "4 types", "Salary, Emergency, Business, Educational")]
    cards = "".join(
        f'<article class="report{" on" if i == 0 else ""}" id="r-{rid}"><span class="r-ic">{ic(icn, 20)}</span><h3>{E(t)}</h3>'
        f'<p class="r-fig">{E(fig)}</p><p class="cap">{E(d)}</p><div class="r-acts">'
        f'{btn("Preview", "secondary", "eye", size="sm", attrs=f"data-preview={rid}")}'
        f'{btn("Export PDF", "ghost", "download", size="sm", attrs="data-toast=\"PDF exported\"")}</div></article>'
        for i, (rid, icn, t, fig, d) in enumerate(reps))
    types = {}
    for l in LOANS:
        types[l[3]] = types.get(l[3], 0) + 1
    order = ["Salary Loan", "Emergency Loan", "Business Loan", "Educational Loan"]
    pal = ["#1D5FBF", "#4FA3E0", ACC, "#6A4FC4"]
    aging = [("Current", 289000), ("1–30 days (LN-2026-0007)", 12000), ("31–60 days (LN-2026-0003)", 72000)]
    pv = (f'<div data-pv="rel">{bar_chart(MONTHS, [("Released", TREND["released"], ACC)], ymax=2500000, ticks=5, tick_fmt=lambda v: f"₱{v/1e6:.1f}M")}</div>'
          f'<div data-pv="aging" hidden>{hbars(aging, ACC, fmt=short_peso)}<p class="cap">Outstanding principal of the 12 sample loans</p></div>'
          f'<div data-pv="coll" hidden>{bar_chart(MONTHS, [("Due", TREND["due"], "#5B6475"), ("Collected", TREND["collected"], ACC)], ymax=2500000, ticks=5, tick_fmt=lambda v: f"₱{v/1e6:.1f}M")}</div>'
          f'<div data-pv="type" hidden>{donut([(t.replace(" Loan", ""), types[t], c) for t, c in zip(order, pal)], "12", "sample loans")}</div>')
    body = f'<section class="reports">{cards}</section>' + card("Preview", pv, sub="November 2026", span=12,
                                                                 actions=btn("Export PDF", "secondary", "download", attrs='data-toast="PDF exported"'))
    return page("LN-08", "Loan Reports", body, sub="Ready-made loan reports for Nov 2026.")

SCREEN_FUNCS = [ln01, ln02, ln03, ln04, ln05, ln06, ln07, ln08]
