from core import *
from shell import page
from data import *
from screens_in import idl

ACC = MODULES["MM"]["color"]

def member_rows(ms):
    rows, attrs = [], []
    for m in ms:
        acts = (f'<span class="row-actions"><a class="icon-btn sm" href="{href("MM-03")}" aria-label="View">{ic("eye", 16)}</a>'
                f'<button type="button" class="icon-btn sm" aria-label="More">{ic("more", 16)}</button></span>')
        rows.append([idl(m[0]), person(m[1]), badge(m[6]), badge(m[7]), E(m[4]), f'<span class="nowrap">{m[8]}</span>', peso(m[9]), acts])
        attrs.append(f'data-href="{href("MM-03")}"' if m[0] == "MEM-2026-0003" else "")
    return rows, attrs

def mm01():
    k = kpis(kpi("Total members", "1,248", "▲ 3.1% vs Oct"), kpi("Active members", "1,176", "▲ 31 vs Oct"),
             kpi("New this month", "38", "▲ 7 vs Oct"), kpi("Pending applications", "6", "Awaiting verification", tone="flat"))
    growth = card("Membership growth", line_chart(MONTHS, [("Total members", TREND["total_members"], ACC)],
                  fmt=lambda v: f"{v:,.0f}", ymin=1160, ymax=1260, ticks=5, label="all"),
                  sub="Total members, Sep–Nov 2026", span=8)
    regular = sum(1 for m in MEMBERS if m[6] == "Regular" and m[7] != "Pending")
    assoc = sum(1 for m in MEMBERS if m[6] == "Associate")
    bytype = card("By type", donut([("Regular", regular, "#1D5FBF"), ("Associate", assoc, ACC)], f"{regular+assoc}", "sample records"),
                  sub="From the 19 approved sample member records", span=4)
    apps = [[idl(a_[0]), person(a_[2], a_[1]), f'<span class="nowrap">{a_[3]}</span>', badge(a_[8])] for a_ in APPS]
    recent = card("Recent applications", table(["Application", "Applicant", "Applied", "Status"], apps),
                  actions=f'<a class="btn ghost sm" href="{href("MM-05")}">View all</a>', span=8)
    share = card("Total share capital", f'<p class="kpi-value">₱18,450,000.00</p>'
                 f'<p class="cap">Paid-up share capital of all members as of Nov 30, 2026</p>'
                 f'<div class="divider"></div><div class="sumrow"><span class="muted">Nov contributions (sample)</span><span class="v strong">₱14,500.00</span></div>'
                 f'<a class="btn secondary sm" href="{href("MM-06")}">Open share capital</a>', span=4)
    return page("MM-01", "Members Dashboard", k + grid(growth, bytype, recent, share),
                sub="Membership as of Nov 30, 2026.", actions=btn("New Member", "primary", "plus", "MM-04"))

def mm02():
    rows, attrs = member_rows(MEMBERS[:10])
    f = filters("Search name or member ID…", ["Type: All", "Status: All", "Barangay: All"],
                btn("Export", "secondary", "download", attrs='data-toast="Member list exported"'))
    body = card(None, f + table(["Member ID", "Name", "Type", "Status", "Barangay", "Date joined", "Share capital", ""], rows, num=(6,), row_attrs=attrs)
                + pager("Showing 1–10 of 1,248"), span=12)
    return page("MM-02", "Members", body, sub="1,248 members · 1,176 active · 72 inactive",
                actions=btn("New Member", "primary", "plus", "MM-04"))

def mm03():
    m = MEMBERS[2]
    head = (f'<div class="profile"><span class="avatar lg">AB</span><div class="pinfo"><h2>{E(m[1])}</h2>'
            f'<div class="meta"><span class="id">{m[0]}</span>{badge("Regular")}{badge("Active")}<span>Joined May 14, 2018</span></div></div>'
            f'<div class="row">{btn("Record contribution", "secondary", "plus", "MM-06")}{btn("New loan", "primary", "banknote", "LN-03")}</div></div>')
    t = tabs(["Profile", "Share Capital", "Loans", "Documents", "History"], group="mp")
    details = dl([("Sex", "Female"), ("Birthdate", "Jan 25, 1990"), ("Address", "Calajoan, Minglanilla, Cebu"),
                  ("Contact no.", "0927 334 5403"), ("Occupation", "Nurse"), ("Membership type", "Regular"),
                  ("Member ID", m[0]), ("Date joined", "May 14, 2018")], cols=2)
    sc = (f'<div class="sumrow"><span class="muted">Paid-up share capital</span><span class="v">₱30,000.00</span></div>'
          f'<div class="sumrow"><span class="muted">Added Nov 6, 2026 · <a href="{href("FA-02")}">TXN-2026-1004</a></span><span class="v" style="color:var(--green)">+₱2,000.00</span></div>'
          f'<div class="sumrow total big"><span>Total</span><span class="v">₱32,000.00</span></div>'
          f'<div class="note green">{ic("check", 18)}<span>Loan eligibility up to 3× share capital = <b>₱96,000.00</b></span></div>')
    loan = (f'<div class="row between"><a class="strong" href="{href("LN-02")}">LN-2026-0004</a>{badge("Active")}</div>'
            f'<p class="muted">Educational Loan · ₱30,000.00 · 10 mos</p>'
            f'<div class="sumrow"><span class="muted">Balance</span><span class="v strong">₱15,000.00</span></div>'
            f'<div class="sumrow"><span class="muted">Amortization</span><span class="v">₱3,300.00</span></div>'
            f'<div class="sumrow"><span class="muted">Next due</span><span class="v">Dec 05, 2026</span></div>'
            f'{progress(50, "green")} <span class="cap">5 of 10 installments paid</span>')
    hist = table(["Date", "Event", "Reference", "Amount"], [
        ['<span class="nowrap">Nov 06, 2026</span>', "Additional share capital", f'<a href="{href("FA-02")}">TXN-2026-1004</a>', peso(2000)],
        ['<span class="nowrap">Nov 05, 2026</span>', "Loan payment, installment 5", f'<a href="{href("LN-06")}">PAY-2026-0001</a>', peso(3300)]], num=(3,))
    left = card(None, head + t + panel("mp", 0, '<h3>Personal details</h3>' + details) +
                panel("mp", 1, sc) + panel("mp", 2, loan) +
                panel("mp", 3, checklist([("Valid ID", True), ("1x1 photo", True), ("Barangay clearance", True)])) +
                panel("mp", 4, hist), span=8)
    side = f'<div class="span-4 stack-v">{card("Share capital", sc, span=12)}{card("Loans", loan, span=12)}</div>'
    return page("MM-03", "Member Profile", grid(left, side),
                crumbs=[("Member Management", "MM-01"), ("Members", "MM-02"), ("MEM-2026-0003", "MM-03")])

def mm04():
    st = stepper(["Personal info", "Membership & share capital", "Documents", "Review"], 0)
    form = (f'<form class="stack-v">{st}<p class="form-section">Personal information</p><div class="form-grid cols-3">'
            f'{field("First name", "Arnel")}{field("Middle initial", "K.")}{field("Last name", "Saberon")}'
            f'{field("Sex", "Male", select=True)}{field("Birthdate", "Mar 04, 1989", icon="calendar")}{field("Barangay", "Linao", select=True)}'
            f'{field("Contact number", "0945 191 2420")}{field("Occupation", "Fisherman")}</div>'
            f'<p class="form-section">Membership</p><div class="form-grid cols-3">'
            f'{field("Membership type", "Regular", select=True)}'
            f'{field("Initial share capital", "₱5,000.00", helper="Minimum ₱5,000.00")}'
            f'{field("Membership fee", "₱500.00", helper="Fixed fee, posted to Finance")}</div>'
            f'<div class="form-actions"><a class="btn ghost left" href="{href("MM-02")}">Cancel</a>'
            f'{btn("Save draft", "secondary", "save", attrs="data-toast=\"Draft saved\"")}'
            f'{btn("Next", "primary", "arrow-r", attrs=f"data-toast=\"Saved. Continue to membership and share capital.\"")}</div></form>')
    side = card("What happens next", checklist([("Application is saved as APP-2026-0033", True),
                                                 ("Membership clerk verifies documents", None),
                                                 ("General Manager approves", None),
                                                 ("Fee and share capital post to Finance (INT-01)", None)]), span=4)
    return page("MM-04", "New Member Application", grid(card(None, form, span=8), side),
                sub="Step 1 of 4 · Personal info", crumbs=[("Member Management", "MM-01"), ("Members", "MM-02"), ("New application", "MM-04")])

def mm05():
    rows = [[idl(a_[0]), person(a_[2], a_[1]), f'<span class="nowrap">{a_[3]}</span>', badge(a_[8])] for a_ in APPS]
    attrs = ["", "", 'class="sel"']
    lst = card("Applications", table(["Application", "Applicant", "Applied", "Status"], rows, row_attrs=attrs),
               sub="Nov 2026 · fee ₱500.00 · minimum share capital ₱5,000.00", span=7)
    det = (f'<div class="row between"><div><h3>APP-2026-0033</h3><p class="muted">Arnel K. Saberon · MEM-2026-0020</p></div>{badge("For Verification")}</div>'
           + stepper(["Application", "Verification", "Approval", "Active"], 1) +
           dl([("Applied", "Nov 26, 2026"), ("Membership type", "Regular"), ("Barangay", "Linao"), ("Occupation", "Fisherman"),
               ("Verifier", "EMP-0007 Kenneth D. Labra"), ("Contact no.", "0945 191 2420")]) +
           '<p class="form-section">Documents</p>' +
           checklist([("Valid ID", True), ("1x1 photo", True), ("Barangay clearance <span class='cap'>pending</span>", None)]) +
           f'<div class="note amber">{ic("info", 18)}<span>Loan applications for MEM-2026-0020 are blocked until approval '
           f'(<a href="{href("IN-03")}">LOG-0007</a>).</span></div>'
           f'<div class="row">{btn("Mark as verified", "primary", "check", attrs="data-toast=\"APP-2026-0033 marked as verified. Sent for approval.\"")}'
           f'{btn("Reject", "danger-o", "x", attrs="data-toast=\"Rejection needs a reason\"")}</div>')
    return page("MM-05", "Applications", grid(lst, card(None, det, span=5)),
                sub="Verify documents, then send to the General Manager for approval.")

def mm06():
    contrib = [("TXN-2026-1004", "Nov 06, 2026", "MEM-2026-0003", "Ana Liza C. Belarmino", 2000, "Additional"),
               ("TXN-2026-1005", "Nov 09, 2026", "MEM-2026-0018", "Christian Paul E. Rubio", 5000, "Initial"),
               ("TXN-2026-1012", "Nov 13, 2026", "MEM-2026-0009", "Marites B. Pacaña", 1500, "Additional"),
               ("TXN-2026-1016", "Nov 16, 2026", "MEM-2026-0019", "Shiela Marie N. Dakay", 5000, "Initial"),
               ("TXN-2026-1019", "Nov 20, 2026", "MEM-2026-0017", "Lorna D. Villaflor", 1000, "Additional")]
    rows = [[f'<a class="id" href="{href("FA-02")}">{t}</a>', f'<span class="nowrap">{d}</span>', idl(mid), E(n),
             badge(k_, "blue" if k_ == "Initial" else "gray"), peso(v)] for t, d, mid, n, v, k_ in contrib]
    total = sum(c[4] for c in contrib)
    k = kpis(kpi("Total share capital", "₱18,450,000.00", "All members, Nov 30, 2026", tone="flat"),
             kpi("Contributions this month", peso(total), "5 sample receipts", tone="flat"),
             kpi("Initial contributions", "2", "New members, Nov 2026", tone="flat"), cols=3)
    tbl = card("November contributions", table(["Txn ID", "Date", "Member ID", "Member", "Kind", "Amount"], rows, num=(5,),
                                                 foot=["Total", "", "", "", "", peso(total)]),
               sub="Each receipt posts to Finance as a Share Capital credit (INT-02)", span=12)
    return page("MM-06", "Share Capital & Contributions", k + tbl, sub="Paid-up share capital and receipts for Nov 2026.",
                actions=btn("Record contribution", "primary", "plus", attrs='data-toast="Contribution form opened"'))

def mm07():
    reps = [("masterlist", "file", "Masterlist of members", "1,248", "All members with status and share capital"),
            ("new", "users", "New members", "38", "Approved Nov 1–30, 2026"),
            ("brgy", "pin", "Members by barangay", "Chart", "Bar chart of sample records"),
            ("inactive", "alert", "Inactive members", "72", "Status = Inactive")]
    cards = "".join(
        f'<article class="report{" on" if i == 0 else ""}" id="r-{rid}"><span class="r-ic">{ic(icn, 20)}</span><h3>{E(t)}</h3>'
        f'<p class="r-fig">{E(fig)}</p><p class="cap">{E(d)}</p><div class="r-acts">'
        f'{btn("Preview", "secondary", "eye", size="sm", attrs=f"data-preview={rid}")}'
        f'{btn("Export PDF", "ghost", "download", size="sm", attrs="data-toast=\"PDF exported\"")}</div></article>'
        for i, (rid, icn, t, fig, d) in enumerate(reps))
    regular = sum(1 for m in MEMBERS if m[6] == "Regular")
    assoc = sum(1 for m in MEMBERS if m[6] == "Associate")
    brg = {}
    for m in MEMBERS:
        brg[m[4]] = brg.get(m[4], 0) + 1
    brg_rows = sorted(brg.items(), key=lambda x: (-x[1], x[0]))
    pv_type = bar_chart(["Regular", "Associate"], [("Members", [regular, assoc], ACC)], fmt=lambda v: f"{v:,.0f}", ymax=20, ticks=4)
    pv = (f'<div data-pv="masterlist">{pv_type}<p class="cap">Members by membership type, 20 sample records (incl. 1 pending)</p></div>'
          f'<div data-pv="new" hidden>{bar_chart(MONTHS, [("New members", TREND["new_members"], ACC)], fmt=lambda v: f"{v:,.0f}", ymax=40, ticks=4)}</div>'
          f'<div data-pv="brgy" hidden>{hbars(brg_rows, ACC, fmt=lambda v: str(v))}<p class="cap">Sample records only (20 members)</p></div>'
          f'<div data-pv="inactive" hidden>{table(["Member ID", "Name", "Barangay", "Joined"], [[idl("MEM-2026-0014"), "Eduardo F. Canoy", "Poblacion Ward II", "Jan 17, 2011"]])}'
          f'<p class="cap">1 of the 72 inactive members appears in the sample records</p></div>')
    body = f'<section class="reports">{cards}</section>' + card("Preview", pv, sub="November 2026", span=12,
                                                                 actions=btn("Export PDF", "secondary", "download", attrs='data-toast="PDF exported"'))
    return page("MM-07", "Member Reports", body, sub="Ready-made member reports for Nov 2026.")

SCREEN_FUNCS = [mm01, mm02, mm03, mm04, mm05, mm06, mm07]
