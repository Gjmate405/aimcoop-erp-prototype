from core import *
from shell import page
from data import *
from screens_in import idl

ACC = MODULES["HR"]["color"]

def hr01():
    k = kpis(kpi("Total employees", "10", "No change", tone="flat"), kpi("Attendance rate (Nov)", "96.3%", "▲ 0.3 pt vs Oct"),
             kpi("Leave days used", "6", "Approved leaves in Nov", tone="flat"), kpi("Payroll expense", "₱242,849.43", "PR-2026-11 gross", tone="flat"))
    dept = card("Employees by department", hbars([("Administration", 3), ("Loans & Credit", 2), ("Finance & Accounting", 2),
                                                   ("Member Services", 2), ("Management", 1)], ACC, fmt=str, vmax=3), span=6)
    att = card("Attendance rate", line_chart(MONTHS, [("Attendance", TREND["attendance"], ACC)], fmt=lambda v: f"{v:.1f}%",
                                             ymin=95, ymax=97, ticks=4, label="all", tick_fmt=lambda v: f"{v:.1f}%"),
               sub="Sep–Nov 2026", span=6)
    pend = card("Pending requests", f'<ul class="list"><li>{person("Mark Anthony P. Rosales", "LV-2026-0044 · Vacation Leave · Dec 21–23, 2026")}'
                f'<span class="grow"></span>{badge("Pending")}<a class="btn secondary sm" href="{href("HR-05")}">Review</a></li></ul>', span=12)
    return page("HR-01", "HR Dashboard", k + grid(dept, att, pend), sub="People and payroll, November 2026.",
                actions=btn("Payroll PR-2026-11", "secondary", "file", "HR-06"))

def hr02():
    rows, attrs = [], []
    for e in EMPLOYEES:
        rows.append([idl(e[0]), person(e[1]), E(e[2]), E(e[3]), badge(e[6], "green" if e[6] == "Regular" else "amber"),
                     f'<span class="nowrap">{e[5]}</span>'])
        attrs.append(f'data-href="{href("HR-03")}"' if e[0] == "EMP-0004" else "")
    f = filters("Search name or employee ID…", ["Department: All", "Status: All"],
                btn("Export", "secondary", "download", attrs='data-toast="Employee list exported"'))
    body = card(None, f + table(["Employee ID", "Name", "Position", "Department", "Status", "Date hired"], rows, row_attrs=attrs) +
                pager("Showing 1–10 of 10"), span=12)
    return page("HR-02", "Employees", body, sub="All 10 AIMCOOP employees.",
                actions=btn("Add Employee", "primary", "plus", attrs='data-toast="New employee form opened"'))

def hr03():
    head = (f'<div class="profile"><span class="avatar lg">JC</span><div class="pinfo"><h2>Jocelyn A. Cañete</h2>'
            f'<div class="meta"><span class="id">EMP-0004</span><span>Bookkeeper</span><span>Finance &amp; Accounting</span>{badge("Regular", "green")}'
            f'<span>Hired Jan 06, 2014</span></div></div>{btn("View payslip", "primary", "file", "HR-07")}</div>')
    t = tabs(["Profile", "Attendance", "Leave", "Payroll", "Performance"], group="ep")
    prof = dl([("Employee ID", "EMP-0004"), ("Position", "Bookkeeper"), ("Department", "Finance & Accounting"),
               ("Employment status", "Regular"), ("Date hired", "Jan 06, 2014"), ("System role", "Finance user")])
    k = kpis(kpi("Monthly basic", "₱30,000.00"), kpi("Nov attendance", "19/19 days", "100.0%", tone="green"),
             kpi("Leave credits", "15", "0 used in Nov", tone="flat"), kpi("Performance", "4.5/5", "Very Satisfactory", tone="green"))
    ot = card("Overtime, November", f'<ul class="list"><li><span class="grow"><b>Nov 27, 2026 · 3 hrs</b><span class="cap">OT-2026-0018 · Month-end closing</span></span>{badge("Approved")}</li></ul>', span=6)
    pay = card("Payroll, PR-2026-11", '<div class="sumrow"><span class="muted">Gross pay</span><span class="v">₱30,639.23</span></div>'
               '<div class="sumrow"><span class="muted">Deductions</span><span class="v">−₱3,425.93</span></div>'
               '<div class="sumrow total"><span>Net pay</span><span class="v">₱27,213.30</span></div>', span=6,
               actions=f'<a class="btn ghost sm" href="{href("HR-07")}">Payslip</a>')
    att = table(["Present", "Leave", "Absent", "Late", "Rate"], [["19", "0", "0", "0", "100.0%"]], num=(0, 1, 2, 3, 4))
    lv = '<p class="muted">15 leave credits for 2026. No leave filed in November.</p>'
    perf = '<div class="sumrow big"><span>Rating</span><span class="v">4.5 / 5</span></div><p class="muted">Very Satisfactory</p>'
    body = card(None, head + t + panel("ep", 0, prof) + panel("ep", 1, att) + panel("ep", 2, lv) + panel("ep", 3, pay.replace("span-6", "span-12")) + panel("ep", 4, perf), span=12)
    return page("HR-03", "Employee Profile", body + k + grid(ot, pay),
                crumbs=[("HR & Payroll", "HR-01"), ("Employees", "HR-02"), ("EMP-0004", "HR-03")])

def hr04():
    rows = []
    for p in PAYROLL:
        tone = "green" if p[6] >= 95 else ("amber" if p[6] >= 90 else "red")
        rows.append([person(p[1], p[0]), str(p[2]), str(p[3]), str(p[4]), str(p[5]),
                     f'<span class="prog-cell">{p[6]:.1f}%{progress(p[6], tone)}</span>'])
    t = PAYROLL_TOTAL
    body = card(None, table(["Employee", "Present", "Leave", "Absent", "Late", "Attendance rate"], rows, num=(1, 2, 3, 4, 5),
                            foot=["All employees", str(t["present"]), str(t["leave"]), str(t["absent"]), str(t["late"]), "96.3%"]), span=12)
    k = kpis(kpi("Working days", "19", "Nov 2 and Nov 30 are holidays", tone="flat"), kpi("Attendance rate", "96.3%", "▲ 0.3 pt vs Oct"),
             kpi("Absences", "1", "EMP-0007", tone="flat"), kpi("Lates", "7", "4 employees", tone="flat"))
    return page("HR-04", "Attendance – November 2026", k + body, sub="Days present ÷ (19 workdays × 10 employees).",
                actions=btn("Close month (INT-08)", "primary", "send", attrs='data-toast="Attendance summary sent to BI"'))

def hr05():
    lrows = []
    for l in LEAVES:
        act = (f'<span class="row-actions">{btn("Approve", "primary", "check", size="sm", attrs="data-toast=\"LV-2026-0044 approved\"")}'
               f'{btn("Reject", "danger-o", "x", size="sm", attrs="data-toast=\"LV-2026-0044 rejected\"")}</span>') if l[7] == "Pending" else f'<span class="cap">{E(l[8])}</span>'
        lrows.append([f'<span class="id">{l[0]}</span>', person(l[2], l[1]), E(l[3]), f'<span class="nowrap">{l[4]} – {l[5]}</span>', l[6], badge(l[7]), act])
    orows = [[f'<span class="id">{o[0]}</span>', person(o[2], o[1]), f'<span class="nowrap">{o[3]}</span>', o[4], E(o[5]), badge(o[6]), f'<span class="cap">{E(o[7])}</span>'] for o in OVERTIME]
    t = tabs(["Leave", "Overtime"], group="lo", counts=[4, 3])
    body = card(None, t + panel("lo", 0, table(["Request ID", "Employee", "Type", "Dates", "Days", "Status", "Action / approved by"], lrows)) +
                panel("lo", 1, table(["Request ID", "Employee", "Date", "Hours", "Reason", "Status", "Approved by"], orows)), span=12)
    return page("HR-05", "Leave & Overtime Requests", body, sub="Leave credits: 15 days per employee per year. 9 overtime hours approved in Nov.",
                actions=btn("File request", "primary", "plus", attrs='data-toast="Request form opened"'))

def hr06():
    st = stepper(["Attendance", "Computation", "Approval", "Posted to Finance"], 4, done={0, 1, 2, 3})
    head = (f'<div class="row between"><div class="row">{badge("Approved & Posted")}<span class="muted">Approved by Rosario T. Villacorta, Nov 27, 2026</span></div>'
            f'<div class="row">{btn("Payslips", "secondary", "file", "HR-07")}{btn("Export", "secondary", "download", attrs="data-toast=\"Payroll register exported\"")}</div></div>')
    rows = [[person(p[1], p[0]), peso(p[7]), peso(p[9]), peso(p[10]), peso(p[11]), peso(p[12]), peso(p[13]), peso(p[14]), peso(p[15]),
             f'<b>{peso(p[17])}</b>'] for p in PAYROLL]
    T = PAYROLL_TOTAL
    foot = ["Totals", peso(T["basic"]), peso(T["ot_pay"]), peso(T["abs_ded"]), peso(T["gross"]), peso(T["sss"]), peso(T["ph"]), peso(T["pagibig"]), peso(T["tax"]), peso(T["net"])]
    body = card(None, st, span=12) + card("Payroll register", head + table(["Employee", "Basic", "OT pay", "Absence ded.", "Gross", "SSS", "PhilHealth", "Pag-IBIG", "Tax", "Net pay"],
                                                                rows, num=tuple(range(1, 10)), foot=foot, cls="compact"),
                                          sub="Paid half on Nov 15 (TXN-2026-1014) and half on Nov 30 (TXN-2026-1023)", span=12)
    return page("HR-06", "Payroll – PR-2026-11 (Nov 1–30, 2026)", body, sub="Gross ₱242,849.43 equals account 5010 Salaries and Wages in Finance.")

def hr07():
    slip = (f'<div class="payslip stack-v"><div class="ps-head"><img src="assets/aimcoop-logo.png" alt="AIMCOOP logo" width="56" height="56">'
            f'<div class="t"><h2>Minglanilla AIMCOOP</h2><p class="cap">Poblacion Ward II, Minglanilla, Cebu</p></div>'
            f'<div style="text-align:right"><b>PAYSLIP</b><p class="cap">PR-2026-11 · Nov 1–30, 2026</p></div></div>'
            + dl([("Employee", "Jocelyn A. Cañete"), ("Employee ID", "EMP-0004"), ("Position", "Bookkeeper"), ("Department", "Finance & Accounting")], cols=2) +
            f'<div class="ps-cols"><div><p class="form-section">Earnings</p>'
            f'<div class="sumrow"><span>Basic pay</span><span class="v">₱30,000.00</span></div>'
            f'<div class="sumrow"><span>Overtime (3 hrs)</span><span class="v">₱639.23</span></div>'
            f'<div class="sumrow total"><span>Gross pay</span><span class="v">₱30,639.23</span></div></div>'
            f'<div><p class="form-section">Deductions</p>'
            f'<div class="sumrow"><span>SSS</span><span class="v">₱1,350.00</span></div>'
            f'<div class="sumrow"><span>PhilHealth</span><span class="v">₱750.00</span></div>'
            f'<div class="sumrow"><span>Pag-IBIG</span><span class="v">₱200.00</span></div>'
            f'<div class="sumrow"><span>Withholding tax</span><span class="v">₱1,125.93</span></div>'
            f'<div class="sumrow total"><span>Total deductions</span><span class="v">₱3,425.93</span></div></div></div>'
            f'<div class="netpay"><span>Net pay<br><small style="opacity:.8">Paid half on Nov 15 and half on Nov 30</small></span><b>₱27,213.30</b></div></div>')
    body = card(None, slip, span=12)
    return page("HR-07", "Payslip", body, sub="EMP-0004 Jocelyn A. Cañete · Nov 1–30, 2026",
                actions=btn("Print", "secondary", "printer", attrs='data-toast="Sent to printer"') + btn("Download PDF", "primary", "download", attrs='data-toast="Payslip downloaded"'),
                crumbs=[("HR & Payroll", "HR-01"), ("Payroll", "HR-06"), ("Payslip EMP-0004", "HR-07")])

def hr08():
    reps = [("att", "calendar", "Attendance summary", "96.3%", "November 2026, 10 employees"),
            ("leave", "clock", "Leave utilization", "6 days", "3 approved leave requests"),
            ("reg", "file", "Payroll register", "PR-2026-11", "Gross ₱242,849.43 · net ₱218,282.03"),
            ("gov", "shield", "Government remittances", "₱18,940.00", "SSS, PhilHealth, Pag-IBIG")]
    cards = "".join(
        f'<article class="report{" on" if i == 0 else ""}" id="r-{rid}"><span class="r-ic">{ic(icn, 20)}</span><h3>{E(t)}</h3>'
        f'<p class="r-fig">{E(fig)}</p><p class="cap">{E(d)}</p><div class="r-acts">'
        f'{btn("Preview", "secondary", "eye", size="sm", attrs=f"data-preview={rid}")}'
        f'{btn("Export PDF", "ghost", "download", size="sm", attrs="data-toast=\"PDF exported\"")}</div></article>'
        for i, (rid, icn, t, fig, d) in enumerate(reps))
    att = hbars([(p[1], p[6]) for p in PAYROLL], ACC, fmt=lambda v: f"{v:.1f}%", vmax=100)
    leave = table(["Employee", "Type", "Days"], [["Liza M. Ygot", "Sick Leave", "2"], ["Grace L. Pepito", "Vacation Leave", "3"], ["Nonito C. Alcantara", "Sick Leave", "1"]], num=(2,), foot=["Total", "", "6"])
    reg = table(["", "Amount"], [["Gross pay", peso(242849.43)], ["Total deductions", peso(24567.40)], ["Net pay", peso(218282.03)]], num=(1,))
    gov = table(["Agency", "Employee share"], [["SSS", peso(10890)], ["PhilHealth", peso(6050)], ["Pag-IBIG", peso(2000)]], num=(1,), foot=["Total", peso(18940)])
    pv = (f'<div data-pv="att">{att}</div><div data-pv="leave" hidden>{leave}</div><div data-pv="reg" hidden>{reg}</div>'
          f'<div data-pv="gov" hidden>{gov}<p class="cap">Withholding tax of ₱5,627.40 is remitted to BIR separately.</p></div>')
    body = f'<section class="reports">{cards}</section>' + card("Preview", pv, sub="November 2026", span=12,
                                                                 actions=btn("Export PDF", "secondary", "download", attrs='data-toast="PDF exported"'))
    return page("HR-08", "HR Reports", body, sub="Ready-made HR reports for Nov 2026.")

SCREEN_FUNCS = [hr01, hr02, hr03, hr04, hr05, hr06, hr07, hr08]
