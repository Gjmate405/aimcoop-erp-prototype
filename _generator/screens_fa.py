from core import *
from shell import page
from data import *
from screens_in import idl

ACC = MODULES["FA"]["color"]
GRAY = "#5B6475"

def txn_rows(txns):
    rows = []
    for t in txns:
        tone = {"Receipt": "green", "Disbursement": "red", "Transfer": "gray"}[t[2]]
        amt = peso(t[5])
        rows.append([f'<span class="id">{t[0]}</span>', f'<span class="nowrap">{t[1]}</span>', badge(t[2], tone),
                     f'<span class="wrap">{E(t[3])}</span>', mod_chip(t[4]), amt])
    return rows

def fa01():
    k = kpis(kpi("Revenue (Nov)", "₱291,580.00", "▲ 2.3% vs Oct"), kpi("Expenses (Nov)", "₱273,398.43", "▲ 1.2% vs Oct", tone="red"),
             kpi("Net income", "₱18,181.57", "▲ 22.8% vs Oct"), kpi("Cash balance", "₱3,184,500.00", "▼ 6.6% vs Oct"))
    rve = card("Revenue vs expenses", bar_chart(MONTHS, [("Revenue", TREND["revenue"], ACC), ("Expenses", TREND["expenses"], GRAY)],
                                                ymax=300000, ticks=3, tick_fmt=lambda v: f"₱{v/1000:.0f}K"),
               sub="Sep–Nov 2026", span=6)
    cash = card("Cash in vs cash out", line_chart(MONTHS, [("Cash in", TREND["cash_in"], ACC), ("Cash out", TREND["cash_out"], GRAY)],
                                                  fmt=lambda v: f"₱{v/1e6:.2f}M", ymin=2300000, ymax=2800000, ticks=5,
                                                  tick_fmt=lambda v: f"₱{v/1e6:.1f}M", label="all"),
                sub="Net cash flow Nov: −₱226,600.00", span=6)
    rec = card("Recent transactions", table(["Txn ID", "Date", "Type", "Description", "Source module", "Amount"],
                                             txn_rows(TXNS[-5:][::-1]), num=(5,)),
               actions=f'<a class="btn ghost sm" href="{href("FA-02")}">View all</a>', span=12)
    return page("FA-01", "Finance Dashboard", k + grid(rve, cash, rec), sub="November 2026, books closed Nov 30.",
                actions=btn("Financial reports", "secondary", "file", "FA-07"))

def fa02():
    f = filters("Search Txn ID or description…", ["Type: All", "Source module: All", "Nov 1–30, 2026"],
                btn("Export", "secondary", "download", attrs='data-toast="Transactions exported"'))
    body = card(None, f + table(["Txn ID", "Date", "Type", "Description", "Source module", "Amount"], txn_rows(TXNS[:12]), num=(5,))
                + pager("Showing 1–12 of 23"), span=12)
    return page("FA-02", "Transactions", body, sub="Receipts and disbursements, including entries sent by other modules.",
                actions=btn("Receipt", "secondary", "plus", attrs='data-toast="New receipt form opened"') +
                        btn("Disbursement", "primary", "plus", attrs='data-toast="New disbursement form opened"'))

def fa03():
    def blk(typ):
        accts = [c for c in COA if c[2] == typ]
        rows = [[f'<span class="id">{c[0]}</span>', E(c[1]), E(c[3]),
                 f'<a class="btn ghost sm" href="{href("FA-04")}">Ledger</a>' if c[0] == "1100" else ""] for c in accts]
        return card(f"{typ} accounts", table(["Code", "Account name", "Normal balance", ""], rows),
                    sub=f"{len(accts)} account{'s' if len(accts) != 1 else ''}", span=12)
    left = f'<div class="span-6 stack-v" style="gap:24px">{blk("Asset")}{blk("Income")}</div>'
    right = f'<div class="span-6 stack-v" style="gap:24px">{blk("Liability")}{blk("Equity")}{blk("Expense")}</div>'
    return page("FA-03", "Chart of Accounts", f'<div class="grid" style="align-items:start">{left}{right}</div>', sub="19 accounts. Use these exact codes and names.",
                actions=btn("Add account", "primary", "plus", attrs='data-toast="New account form opened"'))

def fa04():
    ent = [("Nov 05, 2026", "TXN-2026-1003", "Loan payment, LN-2026-0004", 0, 3000),
           ("Nov 10, 2026", "TXN-2026-1007", "Loan payment, LN-2026-0002", 0, 5000),
           ("Nov 10, 2026", "TXN-2026-1008", "Loan payment, LN-2026-0005", 0, 4000),
           ("Nov 10, 2026", "TXN-2026-1009", "Loan payment, LN-2026-0008", 0, 3000),
           ("Nov 12, 2026", "TXN-2026-1011", "Loan release, LN-2026-0010", 48000, 0),
           ("Nov 15, 2026", "TXN-2026-1015", "Loan payment, LN-2026-0001", 0, 5000),
           ("Nov 20, 2026", "TXN-2026-1018", "Loan payment, LN-2026-0009", 0, 3000),
           ("Nov 25, 2026", "TXN-2026-1021", "Loan payment, LN-2026-0006", 0, 6000)]
    bal, rows = 0, []
    for d, t, desc, dr, cr in ent:
        bal += dr - cr
        rows.append([f'<span class="nowrap">{d}</span>', f'<span class="id">{t}</span>', E(desc),
                     peso(dr) if dr else "", peso(cr) if cr else "", peso(bal)])
    tdr, tcr = sum(e[3] for e in ent), sum(e[4] for e in ent)
    ctl = (f'<div class="filters">{select_chip("1100 Loans Receivable", "acct")}{select_chip("Nov 1–30, 2026", "per")}<span class="spacer"></span>'
           f'{btn("Export", "secondary", "download", attrs="data-toast=\"Ledger exported\"")}</div>')
    body = card(None, ctl + table(["Date", "Txn ID", "Description", "Debit", "Credit", "Running net change"], rows, num=(3, 4, 5),
                                  foot=["Totals", "", "", peso(tdr), peso(tcr), peso(tdr - tcr)]) +
                '<p class="cap">Running net change shows the movement for Nov 1–30 from the sample ledger. The opening balance is not in the shared dataset.</p>', span=12)
    return page("FA-04", "General Ledger", body, sub="1100 Loans Receivable · Nov 1–30, 2026")

def fa05():
    ap = [[f'<span class="id">AP-2026-0051</span>', "Visayan Electric Co.", "Electricity bill, Nov 2026", '<span class="nowrap">Dec 10, 2026</span>', badge("Unpaid"), peso(7120)],
          [f'<span class="id">AP-2026-0052</span>', "Minglanilla Office Depot", "Printer toner (2 pcs)", '<span class="nowrap">Dec 15, 2026</span>', badge("Unpaid"), peso(2600)]]
    p0 = (table(["AP ID", "Supplier", "Description", "Due date", "Status", "Amount"], ap, num=(5,), foot=["Total open payables", "", "", "", "", peso(9720)]))
    aging = [("Current", 289000), ("1–30 days", 12000), ("31–60 days", 72000)]
    p1 = (f'<div class="row" style="gap:32px;align-items:flex-start;flex-wrap:wrap"><div style="flex:1 1 260px">'
          f'<p class="kpi-label">Loans receivable (from Loans & Credit)</p><p class="kpi-value">₱21,640,000.00</p>'
          f'<p class="cap">Outstanding principal of all active and overdue loans, Nov 30, 2026</p></div>'
          f'<div style="flex:2 1 360px"><h3 style="margin-bottom:12px">Aging of sample loans</h3>{hbars(aging, ACC, fmt=short_peso)}'
          f'<p class="cap" style="margin-top:8px">12 sample loans: LN-2026-0007 is 1–30 days past due, LN-2026-0003 is 31–60 days.</p></div></div>')
    t = tabs(["Payable", "Receivable"], group="ar", counts=[2, None])
    body = card(None, t + panel("ar", 0, p0) + panel("ar", 1, p1), span=12)
    return page("FA-05", "Payables & Receivables", body, sub="Open bills and money owed to AIMCOOP, as of Nov 30, 2026.",
                actions=btn("Record bill", "primary", "plus", attrs='data-toast="New bill form opened"'))

def fa06():
    rows = []
    for code, name, typ, b, a_ in BUDGET:
        var = a_ - b
        pct = a_ / b * 100
        good = (var >= 0) if typ == "Income" else (var <= 0)
        tone = "green" if good else "red"
        rows.append([f'<span class="id">{code}</span>', E(name), badge(typ, "blue" if typ == "Income" else "gray"), peso(b), peso(a_),
                     f'<span style="color:var(--{tone})">{peso(var, sign=True)}</span>',
                     f'<span class="prog-cell">{pct:.1f}%{progress(pct, tone)}</span>'])
    body = card(None, table(["Account", "Name", "Type", "Budget", "Actual", "Variance", "% of budget"], rows, num=(3, 4, 5, 6)) +
                '<p class="cap">Green is favorable: income above budget, or expense below budget.</p>', span=12)
    k = kpis(kpi("Income vs budget", "₱291,580.00", "▲ ₱18,580.00 over ₱273,000.00 budget", tone="green"),
             kpi("Expenses vs budget", "₱273,398.43", "▼ ₱9,101.57 under ₱282,500.00 budget", tone="green"),
             kpi("Expense lines over budget", "2", "Utilities, office supplies", tone="red"), cols=3)
    return page("FA-06", "Budget vs Actual – November 2026", k + body, sub="Variance = actual − budget.",
                actions=btn("Export", "secondary", "download", attrs='data-toast="Budget report exported"'))

def fa07():
    rev = "".join(f'<div class="sumrow"><span>{E(n)}</span><span class="v">{peso(v)}</span></div>' for _, n, v in INCOME)
    exp = "".join(f'<div class="sumrow"><span>{E(n)}</span><span class="v">{peso(v)}</span></div>' for _, n, v in EXPENSE)
    stmt = (f'<div class="statement"><div class="st-head"><img src="assets/aimcoop-logo.png" alt="" width="48" height="48"><div>'
            f'<h3>Minglanilla AIMCOOP</h3><p class="muted">Income Statement · for the month ended November 30, 2026</p></div></div>'
            f'<p class="form-section">Revenue</p>{rev}<div class="sumrow total"><span>Total revenue</span><span class="v">₱291,580.00</span></div>'
            f'<p class="form-section" style="margin-top:16px">Expenses</p>{exp}<div class="sumrow total"><span>Total expenses</span><span class="v">₱273,398.43</span></div>'
            f'<div class="netpay" style="margin-top:16px"><span>Net income</span><b>₱18,181.57</b></div></div>')
    cfs = (f'<div class="statement"><p class="form-section">Cash flow summary · November 2026</p>'
           f'<div class="sumrow"><span>Cash balance, Oct 31</span><span class="v">₱3,411,100.00</span></div>'
           f'<div class="sumrow"><span>Cash in (all receipts)</span><span class="v">₱2,486,300.00</span></div>'
           f'<div class="sumrow"><span>Cash out (incl. loan releases)</span><span class="v">−₱2,712,900.00</span></div>'
           f'<div class="sumrow total"><span>Net cash flow</span><span class="v">−₱226,600.00</span></div>'
           f'<div class="netpay" style="margin-top:16px"><span>Cash balance, Nov 30</span><b>₱3,184,500.00</b></div></div>')
    t = tabs(["Income Statement", "Cash Flow Summary"], group="fr")
    body = card(None, t + panel("fr", 0, stmt) + panel("fr", 1, cfs) +
                f'<div class="row" style="justify-content:flex-end">{select_chip("November 2026", "rp")}'
                f'{btn("Print", "secondary", "printer", attrs="data-toast=\"Sent to printer\"")}'
                f'{btn("Export PDF", "primary", "download", attrs="data-toast=\"PDF exported\"")}</div>', span=12, cls="report-card")
    return page("FA-07", "Financial Reports", body, sub="Statements for November 2026. Salaries equal PR-2026-11 gross pay.")

SCREEN_FUNCS = [fa01, fa02, fa03, fa04, fa05, fa06, fa07]
