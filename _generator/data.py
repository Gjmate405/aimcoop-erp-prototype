"""Values copied from AIMCOOP-ERP-Shared-Dataset.xlsx (v1.0, Dec 2, 2026). Do not add values that are not in the dataset."""

MONTHS = ["Sep", "Oct", "Nov"]
TREND = dict(
    total_members=[1186, 1210, 1248], active_members=[1120, 1145, 1176], new_members=[29, 31, 38],
    active_loans=[398, 405, 412], released=[2120000, 2240000, 2350000],
    outstanding=[21150000, 21390000, 21640000], due=[2105000, 2142000, 2180000],
    collected=[1915550, 1906380, 1962000], coll_rate=[91.0, 89.0, 90.0], overdue=[33, 35, 37],
    revenue=[279400, 284950, 291580], expenses=[268700, 270150, 273398.43], net=[10700, 14800, 18181.57],
    cash_in=[2391200, 2427800, 2486300], cash_out=[2502600, 2539200, 2712900],
    cash_bal=[3522500, 3411100, 3184500], attendance=[95.8, 96.0, 96.3],
)

MEMBERS = [
    # id, name, sex, birth, barangay, contact, type, status, joined, share, occupation, loan
    ("MEM-2026-0001", "Juan Carlo D. Rebosura", "M", "Apr 12, 1985", "Tunghaan", "0917 512 3401", "Regular", "Active", "Feb 10, 2015", 50000, "Public school teacher", "LN-2026-0001"),
    ("MEM-2026-0002", "Maria Theresa L. Gabuya", "F", "Sep 03, 1979", "Poblacion Ward II", "0918 223 4402", "Regular", "Active", "Jul 21, 2012", 45000, "Sari-sari store owner", "LN-2026-0002"),
    ("MEM-2026-0003", "Ana Liza C. Belarmino", "F", "Jan 25, 1990", "Calajoan", "0927 334 5403", "Regular", "Active", "May 14, 2018", 30000, "Nurse", "LN-2026-0004"),
    ("MEM-2026-0004", "Roberto S. Ybañez", "M", "Nov 08, 1972", "Lipata", "0995 445 6404", "Regular", "Active", "Mar 02, 2010", 40000, "Jeepney operator", "LN-2026-0003"),
    ("MEM-2026-0005", "Cristina M. Alfafara", "F", "Jun 17, 1988", "Tulay", "0906 556 7405", "Regular", "Active", "Oct 07, 2019", 25000, "Online seller", "LN-2026-0009"),
    ("MEM-2026-0006", "Dennis P. Navarro", "M", "Feb 28, 1983", "Tubod", "0915 667 8406", "Regular", "Active", "Jan 19, 2016", 35000, "Welder", "None"),
    ("MEM-2026-0007", "Jennifer A. Lumapas", "F", "Aug 09, 1993", "Cadulawan", "0926 778 9407", "Associate", "Active", "Apr 04, 2022", 10000, "Call center agent", "None"),
    ("MEM-2026-0008", "Rogelio T. Montecillo", "M", "Dec 01, 1968", "Linao", "0939 889 0408", "Regular", "Active", "Sep 15, 2008", 50000, "Retired government employee", "LN-2026-0006"),
    ("MEM-2026-0009", "Marites B. Pacaña", "F", "Mar 22, 1981", "Pakigne", "0917 990 1409", "Regular", "Active", "Nov 20, 2017", 20000, "Market vendor", "LN-2026-0007"),
    ("MEM-2026-0010", "Leo Mark R. Tampus", "M", "May 30, 1995", "Vito", "0998 101 2410", "Associate", "Active", "Jun 12, 2023", 8000, "Delivery rider", "None"),
    ("MEM-2026-0011", "Josephine G. Lapitan", "F", "Jul 14, 1976", "Tungkop", "0919 212 3411", "Regular", "Active", "Aug 26, 2013", 30000, "Dressmaker", "LN-2026-0008"),
    ("MEM-2026-0012", "Antonio V. Cabahug", "M", "Oct 05, 1980", "Camp 7", "0927 323 4412", "Regular", "Active", "Apr 08, 2014", 25000, "Farmer", "LN-2026-0011"),
    ("MEM-2026-0013", "Rhea Mae O. Sungahid", "F", "Dec 19, 1997", "Cuanos", "0956 434 5413", "Associate", "Active", "Feb 05, 2024", 6000, "Office clerk", "None"),
    ("MEM-2026-0014", "Eduardo F. Canoy", "M", "Apr 02, 1970", "Poblacion Ward II", "0917 545 6414", "Regular", "Inactive", "Jan 17, 2011", 15000, "Carpenter", "None"),
    ("MEM-2026-0015", "Rowena J. Taboada", "F", "Sep 27, 1986", "Tunghaan", "0908 656 7415", "Regular", "Active", "Sep 09, 2020", 20000, "Bakery owner", "LN-2026-0010"),
    ("MEM-2026-0016", "Ferdinand Q. Bacalso", "M", "Jan 11, 1991", "Lipata", "0916 767 8416", "Regular", "Active", "Mar 22, 2021", 15000, "Tricycle driver", "None"),
    ("MEM-2026-0017", "Lorna D. Villaflor", "F", "Feb 16, 1984", "Calajoan", "0929 878 9417", "Regular", "Active", "Aug 18, 2025", 10000, "Beautician", "None"),
    ("MEM-2026-0018", "Christian Paul E. Rubio", "M", "Jul 07, 1998", "Tulay", "0961 989 0418", "Regular", "Active", "Nov 09, 2026", 5000, "Mechanic", "None"),
    ("MEM-2026-0019", "Shiela Marie N. Dakay", "F", "Oct 23, 1994", "Tubod", "0917 090 1419", "Associate", "Active", "Nov 16, 2026", 5000, "Teacher", "None"),
    ("MEM-2026-0020", "Arnel K. Saberon", "M", "Mar 04, 1989", "Linao", "0945 191 2420", "Regular", "Pending", "Nov 26, 2026", 0, "Fisherman", "None"),
]

APPS = [
    ("APP-2026-0031", "MEM-2026-0018", "Christian Paul E. Rubio", "Nov 03, 2026", "EMP-0007 Kenneth D. Labra", "Nov 05, 2026", "EMP-0001 Rosario T. Villacorta", "Nov 09, 2026", "Approved"),
    ("APP-2026-0032", "MEM-2026-0019", "Shiela Marie N. Dakay", "Nov 10, 2026", "EMP-0007 Kenneth D. Labra", "Nov 12, 2026", "EMP-0001 Rosario T. Villacorta", "Nov 16, 2026", "Approved"),
    ("APP-2026-0033", "MEM-2026-0020", "Arnel K. Saberon", "Nov 26, 2026", "EMP-0007 Kenneth D. Labra", "", "", "", "For Verification"),
]

LOANS = [
    # id, member id, name, type, principal, term, interest, payable, amort, fee, net, applied, released, status, paid, missed, out_principal, out_total, next_due, penalty, note
    ("LN-2026-0001", "MEM-2026-0001", "Juan Carlo D. Rebosura", "Salary Loan", 60000, 12, 7200, 67200, 5600, 1200, 58800, "Jan 05, 2026", "Jan 15, 2026", "Active", 10, 0, 10000, 11200, "Dec 15, 2026", 0, "Good standing."),
    ("LN-2026-0002", "MEM-2026-0002", "Maria Theresa L. Gabuya", "Business Loan", 120000, 24, 28800, 148800, 6200, 2400, 117600, "Feb 02, 2026", "Feb 10, 2026", "Active", 9, 0, 75000, 93000, "Dec 10, 2026", 0, "Good standing."),
    ("LN-2026-0003", "MEM-2026-0004", "Roberto S. Ybañez", "Business Loan", 96000, 24, 23040, 119040, 4960, 1920, 94080, "Mar 09, 2026", "Mar 20, 2026", "Overdue", 6, 2, 72000, 89280, "Oct 20, 2026", 198.4, "Missed Oct 20 and Nov 20 payments. Collector visit scheduled Dec 3, 2026."),
    ("LN-2026-0004", "MEM-2026-0003", "Ana Liza C. Belarmino", "Educational Loan", 30000, 10, 3000, 33000, 3300, 600, 29400, "May 25, 2026", "Jun 05, 2026", "Active", 5, 0, 15000, 16500, "Dec 05, 2026", 0, "Good standing."),
    ("LN-2026-0005", "MEM-2026-0006", "Dennis P. Navarro", "Salary Loan", 48000, 12, 5760, 53760, 4480, 960, 47040, "Nov 03, 2025", "Nov 10, 2025", "Fully Paid", 12, 0, 0, 0, "", 0, "Last payment posted Nov 10, 2026. Loan closed."),
    ("LN-2026-0006", "MEM-2026-0008", "Rogelio T. Montecillo", "Salary Loan", 72000, 12, 8640, 80640, 6720, 1440, 70560, "Jun 15, 2026", "Jun 25, 2026", "Active", 5, 0, 42000, 47040, "Dec 25, 2026", 0, "Good standing."),
    ("LN-2026-0007", "MEM-2026-0009", "Marites B. Pacaña", "Emergency Loan", 18000, 6, 1080, 19080, 3180, 360, 17640, "Aug 03, 2026", "Aug 05, 2026", "Overdue", 2, 1, 12000, 12720, "Nov 05, 2026", 63.6, "Missed Nov 5 payment. Reminder SMS sent Nov 12, 2026."),
    ("LN-2026-0008", "MEM-2026-0011", "Josephine G. Lapitan", "Business Loan", 72000, 24, 17280, 89280, 3720, 1440, 70560, "Sep 01, 2026", "Sep 10, 2026", "Active", 2, 0, 66000, 81840, "Dec 10, 2026", 0, "Good standing."),
    ("LN-2026-0009", "MEM-2026-0005", "Cristina M. Alfafara", "Salary Loan", 36000, 12, 4320, 40320, 3360, 720, 35280, "Oct 12, 2026", "Oct 20, 2026", "Active", 1, 0, 33000, 36960, "Dec 20, 2026", 0, "Good standing."),
    ("LN-2026-0010", "MEM-2026-0015", "Rowena J. Taboada", "Business Loan", 48000, 24, 11520, 59520, 2480, 960, 47040, "Nov 04, 2026", "Nov 12, 2026", "Active", 0, 0, 48000, 59520, "Dec 12, 2026", 0, "Released Nov 12, 2026. First due Dec 12, 2026."),
    ("LN-2026-0011", "MEM-2026-0012", "Antonio V. Cabahug", "Emergency Loan", 12000, 6, 720, 12720, 2120, 240, None, "Nov 18, 2026", "", "Pending Evaluation", 0, 0, 0, 0, "", 0, "Credit investigation by EMP-0003 in progress."),
    ("LN-2026-0012", "MEM-2026-0007", "Jennifer A. Lumapas", "Salary Loan", 40000, 12, 4800, 44800, 3733.33, 800, None, "Nov 20, 2026", "", "Rejected", 0, 0, 0, 0, "", 0, "Rejected Nov 24, 2026: amount exceeds 3x share capital (max ₱30,000.00)."),
]
# LN-02 shows "balance" as in the prompt pack (outstanding principal)

PAYMENTS = [
    ("PAY-2026-0001", "OR-000101", "LN-2026-0004", "MEM-2026-0003", "Ana Liza C. Belarmino", "Nov 05, 2026", 5, 3300, 3000, 300),
    ("PAY-2026-0002", "OR-000102", "LN-2026-0002", "MEM-2026-0002", "Maria Theresa L. Gabuya", "Nov 10, 2026", 9, 6200, 5000, 1200),
    ("PAY-2026-0003", "OR-000103", "LN-2026-0005", "MEM-2026-0006", "Dennis P. Navarro", "Nov 10, 2026", 12, 4480, 4000, 480),
    ("PAY-2026-0004", "OR-000104", "LN-2026-0008", "MEM-2026-0011", "Josephine G. Lapitan", "Nov 10, 2026", 2, 3720, 3000, 720),
    ("PAY-2026-0005", "OR-000105", "LN-2026-0001", "MEM-2026-0001", "Juan Carlo D. Rebosura", "Nov 15, 2026", 10, 5600, 5000, 600),
    ("PAY-2026-0006", "OR-000106", "LN-2026-0009", "MEM-2026-0005", "Cristina M. Alfafara", "Nov 20, 2026", 1, 3360, 3000, 360),
    ("PAY-2026-0007", "OR-000107", "LN-2026-0006", "MEM-2026-0008", "Rogelio T. Montecillo", "Nov 25, 2026", 5, 6720, 6000, 720),
]

EMPLOYEES = [
    ("EMP-0001", "Rosario T. Villacorta", "General Manager", "Management", 45000, "Jun 01, 2012", "Regular", "Approver (all modules)"),
    ("EMP-0002", "Ramon B. Abellana", "Loans Officer", "Loans & Credit", 28000, "Mar 14, 2016", "Regular", "Loans user"),
    ("EMP-0003", "Liza M. Ygot", "Credit Investigator / Collector", "Loans & Credit", 20000, "Aug 05, 2019", "Regular", "Loans user"),
    ("EMP-0004", "Jocelyn A. Cañete", "Bookkeeper", "Finance & Accounting", 30000, "Jan 06, 2014", "Regular", "Finance user"),
    ("EMP-0005", "Mark Anthony P. Rosales", "Cashier", "Finance & Accounting", 18000, "Feb 01, 2021", "Regular", "Finance user"),
    ("EMP-0006", "Grace L. Pepito", "Member Services Officer", "Member Services", 22000, "Sep 18, 2017", "Regular", "Member Mgmt user"),
    ("EMP-0007", "Kenneth D. Labra", "Membership Clerk", "Member Services", 16000, "Jul 01, 2024", "Probationary", "Member Mgmt user"),
    ("EMP-0008", "Maricel S. Ouano", "HR & Admin Officer", "Administration", 25000, "Apr 02, 2018", "Regular", "HR user"),
    ("EMP-0009", "Jerome R. Baguio", "IT Staff / System Administrator", "Administration", 24000, "Oct 03, 2022", "Regular", "System Admin (Integration)"),
    ("EMP-0010", "Nonito C. Alcantara", "Utility / Messenger", "Administration", 14000, "Nov 16, 2020", "Regular", "No system access"),
]

# id, name, present, leave, absent, late, rate, basic, ot_hrs, ot_pay, abs_ded, gross, sss, ph, pagibig, tax, total_ded, net
PAYROLL = [
    ("EMP-0001", "Rosario T. Villacorta", 19, 0, 0, 0, 100.0, 45000, 0, 0, 0, 45000, 2025, 1125, 200, 3122.55, 6472.55, 38527.45),
    ("EMP-0002", "Ramon B. Abellana", 19, 0, 0, 0, 100.0, 28000, 0, 0, 0, 28000, 1260, 700, 200, 751.05, 2911.05, 25088.95),
    ("EMP-0003", "Liza M. Ygot", 17, 2, 0, 1, 89.5, 20000, 0, 0, 0, 20000, 900, 500, 200, 0, 1600, 18400),
    ("EMP-0004", "Jocelyn A. Cañete", 19, 0, 0, 0, 100.0, 30000, 3, 639.23, 0, 30639.23, 1350, 750, 200, 1125.93, 3425.93, 27213.30),
    ("EMP-0005", "Mark Anthony P. Rosales", 19, 0, 0, 1, 100.0, 18000, 2, 255.67, 0, 18255.67, 810, 450, 200, 0, 1460, 16795.67),
    ("EMP-0006", "Grace L. Pepito", 16, 3, 0, 0, 84.2, 22000, 0, 0, 0, 22000, 990, 550, 200, 0, 1740, 20260),
    ("EMP-0007", "Kenneth D. Labra", 18, 0, 1, 3, 94.7, 16000, 0, 0, 727.27, 15272.73, 720, 400, 200, 0, 1320, 13952.73),
    ("EMP-0008", "Maricel S. Ouano", 19, 0, 0, 0, 100.0, 25000, 0, 0, 0, 25000, 1125, 625, 200, 332.55, 2282.55, 22717.45),
    ("EMP-0009", "Jerome R. Baguio", 19, 0, 0, 0, 100.0, 24000, 4, 681.80, 0, 24681.80, 1080, 600, 200, 295.32, 2175.32, 22506.48),
    ("EMP-0010", "Nonito C. Alcantara", 18, 1, 0, 2, 94.7, 14000, 0, 0, 0, 14000, 630, 350, 200, 0, 1180, 12820),
]
PAYROLL_TOTAL = dict(present=183, leave=6, absent=1, late=7, basic=242000, ot_hrs=9, ot_pay=1576.70, abs_ded=727.27,
                     gross=242849.43, sss=10890, ph=6050, pagibig=2000, tax=5627.40, ded=24567.40, net=218282.03)

LEAVES = [
    ("LV-2026-0041", "EMP-0003", "Liza M. Ygot", "Sick Leave", "Nov 12, 2026", "Nov 13, 2026", "2 day(s)", "Approved", "EMP-0008 Maricel S. Ouano"),
    ("LV-2026-0042", "EMP-0006", "Grace L. Pepito", "Vacation Leave", "Nov 23, 2026", "Nov 25, 2026", "3 day(s)", "Approved", "EMP-0001 Rosario T. Villacorta"),
    ("LV-2026-0043", "EMP-0010", "Nonito C. Alcantara", "Sick Leave", "Nov 06, 2026", "Nov 06, 2026", "1 day(s)", "Approved", "EMP-0008 Maricel S. Ouano"),
    ("LV-2026-0044", "EMP-0005", "Mark Anthony P. Rosales", "Vacation Leave", "Dec 21, 2026", "Dec 23, 2026", "3 day(s)", "Pending", ""),
]
OVERTIME = [
    ("OT-2026-0018", "EMP-0004", "Jocelyn A. Cañete", "Nov 27, 2026", "3 hrs", "Month-end closing", "Approved", "EMP-0001 Rosario T. Villacorta"),
    ("OT-2026-0019", "EMP-0005", "Mark Anthony P. Rosales", "Nov 27, 2026", "2 hrs", "Cash count and deposit", "Approved", "EMP-0001 Rosario T. Villacorta"),
    ("OT-2026-0020", "EMP-0009", "Jerome R. Baguio", "Nov 28, 2026", "4 hrs", "ERP data backup (Saturday)", "Approved", "EMP-0001 Rosario T. Villacorta"),
]

COA = [
    ("1010", "Cash on Hand", "Asset", "Debit"), ("1020", "Cash in Bank", "Asset", "Debit"),
    ("1100", "Loans Receivable", "Asset", "Debit"), ("1110", "Interest Receivable", "Asset", "Debit"),
    ("1200", "Office Equipment", "Asset", "Debit"), ("2010", "Accounts Payable", "Liability", "Credit"),
    ("2020", "SSS / PhilHealth / Pag-IBIG Payable", "Liability", "Credit"), ("2030", "Withholding Tax Payable", "Liability", "Credit"),
    ("3010", "Share Capital", "Equity", "Credit"), ("3020", "Retained Earnings / Undivided Net Surplus", "Equity", "Credit"),
    ("4010", "Interest Income on Loans", "Income", "Credit"), ("4020", "Loan Processing Fees", "Income", "Credit"),
    ("4030", "Penalty Income", "Income", "Credit"), ("4040", "Membership Fees", "Income", "Credit"),
    ("5010", "Salaries and Wages", "Expense", "Debit"), ("5020", "Utilities (Power, Water, Internet)", "Expense", "Debit"),
    ("5030", "Office Supplies", "Expense", "Debit"), ("5040", "Rent Expense", "Expense", "Debit"),
    ("5050", "Transportation and Collection", "Expense", "Debit"),
]

# Transaction headers (one line per transaction; amount = cash amount)
TXNS = [
    ("TXN-2026-1001", "Nov 03, 2026", "Receipt", "Penalty for late Oct payment, LN-2026-0002, Maria Theresa L. Gabuya", "Loans & Credit", 124),
    ("TXN-2026-1002", "Nov 05, 2026", "Disbursement", "Office rent, November 2026", "Finance & Accounting", 15000),
    ("TXN-2026-1003", "Nov 05, 2026", "Receipt", "Loan payment LN-2026-0004 installment 5, Ana Liza C. Belarmino", "Loans & Credit", 3300),
    ("TXN-2026-1004", "Nov 06, 2026", "Receipt", "Additional share capital, Ana Liza C. Belarmino", "Member Management", 2000),
    ("TXN-2026-1005", "Nov 09, 2026", "Receipt", "Membership fee and initial share capital, Christian Paul E. Rubio", "Member Management", 5500),
    ("TXN-2026-1006", "Nov 10, 2026", "Disbursement", "Electricity bill, Oct 2026 (VECO)", "Finance & Accounting", 6850),
    ("TXN-2026-1007", "Nov 10, 2026", "Receipt", "Loan payment LN-2026-0002 installment 9, Maria Theresa L. Gabuya", "Loans & Credit", 6200),
    ("TXN-2026-1008", "Nov 10, 2026", "Receipt", "Loan payment LN-2026-0005 installment 12, Dennis P. Navarro", "Loans & Credit", 4480),
    ("TXN-2026-1009", "Nov 10, 2026", "Receipt", "Loan payment LN-2026-0008 installment 2, Josephine G. Lapitan", "Loans & Credit", 3720),
    ("TXN-2026-1010", "Nov 12, 2026", "Disbursement", "Water bill, Oct 2026", "Finance & Accounting", 980),
    ("TXN-2026-1011", "Nov 12, 2026", "Disbursement", "Loan release LN-2026-0010 (Business Loan), Rowena J. Taboada", "Loans & Credit", 48000),
    ("TXN-2026-1012", "Nov 13, 2026", "Receipt", "Additional share capital, Marites B. Pacaña", "Member Management", 1500),
    ("TXN-2026-1013", "Nov 14, 2026", "Disbursement", "Internet subscription, November 2026", "Finance & Accounting", 2499),
    ("TXN-2026-1014", "Nov 15, 2026", "Disbursement", "Payroll, 1st half of Nov 2026 (PR-2026-11)", "HR & Payroll", 121424.71),
    ("TXN-2026-1015", "Nov 15, 2026", "Receipt", "Loan payment LN-2026-0001 installment 10, Juan Carlo D. Rebosura", "Loans & Credit", 5600),
    ("TXN-2026-1016", "Nov 16, 2026", "Receipt", "Membership fee and initial share capital, Shiela Marie N. Dakay", "Member Management", 5500),
    ("TXN-2026-1017", "Nov 18, 2026", "Disbursement", "Office supplies (bond paper, ink, folders)", "Finance & Accounting", 3420),
    ("TXN-2026-1018", "Nov 20, 2026", "Receipt", "Loan payment LN-2026-0009 installment 1, Cristina M. Alfafara", "Loans & Credit", 3360),
    ("TXN-2026-1019", "Nov 20, 2026", "Receipt", "Additional share capital, Lorna D. Villaflor", "Member Management", 1000),
    ("TXN-2026-1020", "Nov 25, 2026", "Disbursement", "Collection trips, gasoline (collector)", "Finance & Accounting", 1800),
    ("TXN-2026-1021", "Nov 25, 2026", "Receipt", "Loan payment LN-2026-0006 installment 5, Rogelio T. Montecillo", "Loans & Credit", 6720),
    ("TXN-2026-1022", "Nov 26, 2026", "Transfer", "Bank deposit of cash collections", "Finance & Accounting", 60000),
    ("TXN-2026-1023", "Nov 30, 2026", "Disbursement", "Payroll, 2nd half of Nov 2026 (PR-2026-11)", "HR & Payroll", 121424.72),
]

INCOME = [("4010", "Interest Income on Loans", 216400), ("4020", "Loan Processing Fees", 47000),
          ("4030", "Penalty Income", 9180), ("4040", "Membership Fees", 19000)]
EXPENSE = [("5010", "Salaries and Wages", 242849.43), ("5020", "Utilities (Power, Water, Internet)", 10329),
           ("5030", "Office Supplies", 3420), ("5040", "Rent Expense", 15000), ("5050", "Transportation and Collection", 1800)]
BUDGET = [("4010", "Interest Income on Loans", "Income", 210000, 216400),
          ("4020", "Loan Processing Fees", "Income", 40000, 47000),
          ("4030", "Penalty Income", "Income", 8000, 9180),
          ("4040", "Membership Fees", "Income", 15000, 19000),
          ("5010", "Salaries and Wages", "Expense", 252000, 242849.43),
          ("5020", "Utilities (Power, Water, Internet)", "Expense", 10000, 10329),
          ("5030", "Office Supplies", "Expense", 3000, 3420),
          ("5040", "Rent Expense", "Expense", 15000, 15000),
          ("5050", "Transportation and Collection", "Expense", 2500, 1800)]

FLOWS = [
    ("INT-01", "Member application approved", "Member Management", "Finance & Accounting; Business Intelligence", "Member ID, name, membership type, date approved, membership fee, initial share capital"),
    ("INT-02", "Share capital contribution received", "Member Management", "Finance & Accounting; Business Intelligence", "Member ID, amount, date, OR number"),
    ("INT-03", "Loan application submitted", "Loans & Credit", "Member Management (eligibility check)", "Member ID, membership status, share capital balance, existing loans"),
    ("INT-04", "Loan released", "Loans & Credit", "Finance & Accounting; Business Intelligence", "Loan ID, member ID, principal, processing fee, net proceeds, release date"),
    ("INT-05", "Loan payment posted", "Loans & Credit", "Finance & Accounting; Member Management (history); Business Intelligence", "Payment ID, OR number, loan ID, member ID, amount, principal, interest, penalty, date"),
    ("INT-06", "Loan becomes overdue", "Loans & Credit", "Business Intelligence (alert); Member Management (member standing)", "Loan ID, member ID, days overdue, missed amount, penalty"),
    ("INT-07", "Payroll approved", "HR & Payroll", "Finance & Accounting; Business Intelligence", "Payroll ID, period, total gross, total deductions, total net, approved by"),
    ("INT-08", "Attendance / leave summary closed for the month", "HR & Payroll", "Business Intelligence", "Employee ID, days present, absences, lates, leave days, overtime hours"),
    ("INT-09", "Month-end closing", "Finance & Accounting", "Business Intelligence", "Revenue, expenses, net income, cash in, cash out, cash balance, budget vs actual"),
    ("INT-10", "User signs in", "Integration (login)", "All modules", "Employee ID, name, role, allowed modules"),
]

LOGS = [
    ("LOG-0001", "Nov 09, 2026 10:42 AM", "INT-01", "MEM-2026-0018", "Member Management", "Finance & Accounting", "Success"),
    ("LOG-0002", "Nov 10, 2026 09:15 AM", "INT-05", "PAY-2026-0001", "Loans & Credit", "Finance & Accounting", "Success"),
    ("LOG-0003", "Nov 12, 2026 02:30 PM", "INT-04", "LN-2026-0010", "Loans & Credit", "Finance & Accounting", "Success"),
    ("LOG-0004", "Nov 15, 2026 04:05 PM", "INT-07", "PR-2026-11", "HR & Payroll", "Finance & Accounting", "Success"),
    ("LOG-0005", "Nov 16, 2026 11:20 AM", "INT-01", "MEM-2026-0019", "Member Management", "Finance & Accounting", "Success"),
    ("LOG-0006", "Nov 21, 2026 08:00 AM", "INT-06", "LN-2026-0003", "Loans & Credit", "Business Intelligence", "Success"),
    ("LOG-0007", "Nov 26, 2026 03:48 PM", "INT-03", "MEM-2026-0020", "Member Management", "Loans & Credit", "Failed: member status is Pending"),
    ("LOG-0008", "Nov 30, 2026 05:00 PM", "INT-09", "Nov 2026 closing", "Finance & Accounting", "Business Intelligence", "Success"),
]

ROLE_USERS = [
    ("EMP-0001", "Rosario T. Villacorta", "General Manager", "Approver", "All modules"),
    ("EMP-0002", "Ramon B. Abellana", "Loans Officer", "Loans user", "Loans & Credit"),
    ("EMP-0003", "Liza M. Ygot", "Credit Investigator / Collector", "Loans user", "Loans & Credit"),
    ("EMP-0004", "Jocelyn A. Cañete", "Bookkeeper", "Finance user", "Finance & Accounting"),
    ("EMP-0005", "Mark Anthony P. Rosales", "Cashier", "Finance user", "Finance & Accounting"),
    ("EMP-0006", "Grace L. Pepito", "Member Services Officer", "Member Mgmt user", "Member Management"),
    ("EMP-0007", "Kenneth D. Labra", "Membership Clerk", "Member Mgmt user", "Member Management"),
    ("EMP-0008", "Maricel S. Ouano", "HR & Admin Officer", "HR user", "HR & Payroll"),
    ("EMP-0009", "Jerome R. Baguio", "IT Staff / System Administrator", "System Admin", "Integration"),
]
