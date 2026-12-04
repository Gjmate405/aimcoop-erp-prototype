from core import *
from shell import page
from data import *
from screens_in import idl

ACC = MODULES["BI"]["color"]
GRAY = "#5B6475"

def month_filter():
    return ('<div class="seg" role="group" aria-label="Month"><button type="button">Sep 2026</button>'
            '<button type="button">Oct 2026</button><button type="button" class="on">Nov 2026</button></div>')

def bi01():
    k1 = kpis(kpi("Total members", "1,248", "▲ 3.1% vs Oct"), kpi("Active loans", "412", "▲ 7 vs Oct"),
              kpi("Outstanding balance", "₱21,640,000.00", "▲ 1.2% vs Oct"), kpi("Collection rate", "90.0%", "Target 95%", tone="red"))
    k2 = kpis(kpi("Revenue", "₱291,580.00", "▲ 2.3% vs Oct"), kpi("Net income", "₱18,181.57", "▲ 22.8% vs Oct"),
              kpi("Attendance rate", "96.3%", "▲ 0.3 pt vs Oct"), kpi("Delinquency rate", "8.5%", "Target ≤ 5%", tone="red", value_cls="red"))
    chart = card("Revenue vs expenses", line_chart(MONTHS, [("Revenue", TREND["revenue"], ACC), ("Expenses", TREND["expenses"], GRAY)],
                                                   fmt=lambda v: f"₱{v/1000:.1f}K", ymin=260000, ymax=300000, ticks=4,
                                                   tick_fmt=lambda v: f"₱{v/1000:.0f}K", label="all"),
                 sub="The gap widened each month: net income ₱10,700.00 → ₱14,800.00 → ₱18,181.57", span=8)
    watch = card("What to watch", f'<ul class="list">'
                 f'<li><span class="a-ic" style="color:var(--red)">{ic("alert", 18)}</span><span class="grow"><b>37 overdue loans worth ₱1,840,000.00</b>'
                 f'<span class="cap">Delinquency 8.5% vs 5% target</span></span><a href="{href("BI-03")}" aria-label="Open loan portfolio">{ic("chev-r", 18)}</a></li>'
                 f'<li><span class="a-ic" style="color:var(--amber-ink)">{ic("alert", 18)}</span><span class="grow"><b>Net profit margin only 6.2%</b>'
                 f'<span class="cap">Payroll is 88.8% of expenses</span></span><a href="{href("BI-04")}" aria-label="Open financial performance">{ic("chev-r", 18)}</a></li>'
                 f'<li><span class="a-ic" style="color:var(--amber-ink)">{ic("alert", 18)}</span><span class="grow"><b>Collection rate 90.0%, below 95% target</b>'
                 f'<span class="cap">₱218,000.00 of Nov dues not collected</span></span><a href="{href("LN-07")}" aria-label="Open collections">{ic("chev-r", 18)}</a></li></ul>', span=4)
    return page("BI-01", "Executive Overview – November 2026", k1 + k2 + grid(chart, watch),
                sub="One view of members, loans, finance and people. Figures from the Org Totals sheet.", actions=month_filter())

def bi02():
    k = kpis(kpi("Pending applications", "6", "Includes APP-2026-0033", tone="flat"), kpi("Inactive members", "72", "5.8% of members", tone="flat"),
             kpi("Total share capital", "₱18,450,000.00", "Paid-up, Nov 30, 2026", tone="flat"), cols=3)
    tot = card("Total members", line_chart(MONTHS, [("Total members", TREND["total_members"], ACC)], fmt=lambda v: f"{v:,.0f}",
                                           ymin=1160, ymax=1260, ticks=5, label="all"), sub="Sep–Nov 2026 · ▲ 3.1% in Nov", span=6)
    new = card("New members", bar_chart(MONTHS, [("New members", TREND["new_members"], ACC)], fmt=lambda v: f"{v:,.0f}", ymax=40, ticks=4),
               sub="38 in Nov, the highest in 3 months", span=6)
    return page("BI-02", "Membership Analytics", k + grid(tot, new), sub="Source: Member Management (INT-01, INT-02).", actions=month_filter())

def bi03():
    k = kpis(kpi("Outstanding balance", "₱21,640,000.00", "▲ 1.2% vs Oct"), kpi("Collection rate", "90.0%", "▲ 1.0 pt vs Oct"),
             kpi("Overdue loans", "37", "▲ 2 vs Oct", tone="red", value_cls="red"), kpi("Delinquency rate", "8.5%", "Target ≤ 5%", tone="red", value_cls="red"))
    rel = card("Loans released", bar_chart(MONTHS, [("Released", TREND["released"], ACC)], ymax=2500000, ticks=5,
                                           tick_fmt=lambda v: f"₱{v/1e6:.1f}M"), span=6)
    out = card("Outstanding balance", line_chart(MONTHS, [("Outstanding", TREND["outstanding"], ACC)], fmt=lambda v: f"₱{v/1e6:.2f}M",
                                                 ymin=21000000, ymax=21800000, ticks=4, label="all", tick_fmt=lambda v: f"₱{v/1e6:.1f}M"), span=6)
    coll = card("Collection rate", line_chart(MONTHS, [("Collection rate", TREND["coll_rate"], ACC)], fmt=lambda v: f"{v:.1f}%",
                                              ymin=85, ymax=95, ticks=5, label="all", tick_fmt=lambda v: f"{v:.0f}%"), span=6)
    od = card("Overdue loans", bar_chart(MONTHS, [("Overdue loans", TREND["overdue"], "#D32F2F")], fmt=lambda v: f"{v:,.0f}", ymax=40, ticks=4), span=6)
    top = card("Top overdue accounts", table(["Loan ID", "Member", "Balance"],
                                             [[idl("LN-2026-0003"), "Roberto S. Ybañez", peso(72000)], [idl("LN-2026-0007"), "Marites B. Pacaña", peso(12000)]], num=(2,)),
               actions=f'<a class="btn ghost sm" href="{href("LN-07")}">Open in Loans</a>', span=12)
    return page("BI-03", "Loan Portfolio", k + grid(rel, out, coll, od, top), sub="Source: Loans & Credit (INT-04, INT-05, INT-06).", actions=month_filter())

def bi04():
    k = kpis(kpi("Revenue", "₱291,580.00", "▲ 2.3% vs Oct"), kpi("Expenses", "₱273,398.43", "▲ 1.2% vs Oct", tone="red"),
             kpi("Net income", "₱18,181.57", "▲ 22.8% vs Oct"), kpi("Cash balance", "₱3,184,500.00", "▼ 6.6% vs Oct"))
    rve = card("Revenue vs expenses", bar_chart(MONTHS, [("Revenue", TREND["revenue"], ACC), ("Expenses", TREND["expenses"], GRAY)],
                                                ymax=300000, ticks=3, tick_fmt=lambda v: f"₱{v/1000:.0f}K"), span=8)
    mix = card("Revenue mix, November", donut([("Interest", 216400, "#1D5FBF"), ("Processing fees", 47000, "#4FA3E0"),
                                                ("Membership fees", 19000, "#2E9E5B"), ("Penalties", 9180, ACC)],
                                               "₱291.6K", "revenue", fmt=peso, size=152), span=4)
    net = card("Net income", bar_chart(MONTHS, [("Net income", TREND["net"], ACC)], ymax=20000, ticks=4, tick_fmt=lambda v: f"₱{v/1000:.0f}K",
                                       fmt=lambda v: peso(v)), span=6)
    cash = card("Cash balance", line_chart(MONTHS, [("Cash balance", TREND["cash_bal"], ACC)], fmt=lambda v: f"₱{v/1e6:.2f}M",
                                           ymin=3000000, ymax=3600000, ticks=3, label="all", tick_fmt=lambda v: f"₱{v/1e6:.1f}M"),
                sub="Falling as loan releases exceed collections", span=6)
    return page("BI-04", "Financial Performance", k + grid(rve, mix, net, cash), sub="Source: Finance & Accounting month-end closing (INT-09).", actions=month_filter())

def bi05():
    k = kpis(kpi("Employees", "10"), kpi("Attendance", "96.3%", "▲ 0.3 pt vs Oct"), kpi("Leave days", "6"),
             kpi("Overtime", "9 hrs"), kpi("Payroll", "₱242,849.43", "88.8% of expenses", tone="red"), cols=5)
    att = card("Attendance by employee", hbars([(p[1], p[6]) for p in PAYROLL], ACC, fmt=lambda v: f"{v:.1f}%", vmax=100),
               sub="November 2026, from HR-04", span=12)
    return page("BI-05", "Workforce", k + att, sub="Source: HR & Payroll (INT-07, INT-08).", actions=month_filter())

def bi06():
    al = [("high", "High", "alert", "LN-2026-0003 has two missed payments", "₱9,920.00 past due · Roberto S. Ybañez", "LN-05", "Loans & Credit"),
          ("high", "High", "alert", "Delinquency rate is 8.5%", "Target is 5% or lower · 37 overdue loans", "BI-03", "Loans & Credit"),
          ("medium", "Medium", "trend", "Collection rate is 90.0%", "Target is 95% · ₱1,962,000.00 of ₱2,180,000.00 collected", "LN-07", "Loans & Credit"),
          ("medium", "Medium", "briefcase", "Payroll is 88.8% of monthly expenses", "₱242,849.43 of ₱273,398.43", "HR-06", "HR & Payroll"),
          ("info", "Info", "users", "38 new members in November", "Highest in 3 months", "BI-02", "Member Management"),
          ("info", "Info", "file", "6 pending applications awaiting verification", "Includes APP-2026-0033", "MM-05", "Member Management")]
    li = "".join(
        f'<li class="alert {cls}"><span class="a-ic">{ic(icn, 18)}</span><span class="a-body"><span class="row">{badge(sev)}'
        f'<span class="a-title">{E(t)}</span></span><span class="cap">{E(d)}</span></span>'
        f'<span class="a-go row">{mod_chip(m)}<a class="btn secondary sm" href="{href(code)}">Open</a></span></li>'
        for cls, sev, icn, t, d, code, m in al)
    k = kpis(kpi("High", "2", tone="red", value_cls="red"), kpi("Medium", "2"), kpi("Info", "2"), kpi("Source modules", "3"))
    body = k + card(None, f'<ul class="alerts">{li}</ul>', span=12, cls="flush")
    return page("BI-06", "Alerts & Insights", body, sub="Raised automatically from module data as of Nov 30, 2026.")

SCREEN_FUNCS = [bi01, bi02, bi03, bi04, bi05, bi06]
