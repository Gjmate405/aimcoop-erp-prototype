import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from core import *
from shell import head
import screens_in, screens_mm, screens_ln, screens_fa, screens_hr, screens_bi

OUT = sys.argv[1]

def index():
    groups = [("IN", "Integration", ["IN-00", "IN-01", "IN-02", "IN-03", "IN-04", "IN-05", "IN-06"], "Mate"),
              ("MM", "Member Management", [c for c in SCREENS if c.startswith("MM")], "Satolumbon"),
              ("LN", "Loans & Credit", [c for c in SCREENS if c.startswith("LN")], "Ansay"),
              ("FA", "Finance & Accounting", [c for c in SCREENS if c.startswith("FA")], "Castillo"),
              ("HR", "HR & Payroll", [c for c in SCREENS if c.startswith("HR")], "Crodua"),
              ("BI", "Business Intelligence", [c for c in SCREENS if c.startswith("BI")], "Maranga")]
    cards = []
    for key, name, codes, grp in groups:
        m = MODULES[key]
        items = "".join(
            f'<li><a href="{href(c)}"><span class="code">{c}</span><span>{E(SCREENS[c]["label"] if c not in ("IN-01",) else "ERP Home (module launcher)")}</span></a></li>'
            for c in codes)
        cards.append(f'<section class="mod-card" style="--mc:{m["color"]}"><h2>{ic(m["icon"], 22)}{E(name)}</h2>'
                     f'<p class="who-line">{len(codes)} screens · {grp} group</p><ol>{items}</ol></section>')
    flow = (f'<div class="flowline">Member Management {ic("arrow-r", 16)} Loans &amp; Credit {ic("arrow-r", 16)} '
            f'Finance &amp; Accounting {ic("arrow-r", 16)} Business Intelligence<span class="muted" style="font-weight:500">'
            f'&nbsp;&nbsp;·&nbsp;&nbsp;HR &amp; Payroll {ic("arrow-r", 16)} Finance and BI</span></div>')
    how = (f'<div class="how">'
           f'<div class="card"><h3>Click through</h3><p>Start at the login screen. The sidebar opens every module, and linked IDs '
           f'(LN-2026-0003, MEM-2026-0003, EMP-0004, APP-2026-0033) open their detail screens.</p></div>'
           f'<div class="card"><h3>Import to Figma</h3><p>Open a screen, then use an HTML-to-Figma plugin at 1440 px for desktop and '
           f'390 px for phone. Each page title starts with its screen code, so frames come in named.</p></div>'
           f'<div class="card"><h3>Data rules</h3><p>Every value comes from the shared dataset. Dashboards use Org Totals; tables use the sample records. '
           f'System date Nov 30, 2026.</p></div></div>')
    return (head("AIMCOOP ERP Prototype") +
            f'<body class="map-body"><header class="map-hero"><div class="in">'
            f'<img src="assets/aimcoop-logo.png" alt="AIMCOOP logo" width="72" height="72"><div class="t">'
            f'<h1>AIMCOOP ERP prototype</h1><p>43 clickable screens for Minglanilla AIMCOOP across six modules, built from the shared '
            f'style guide and dataset. Every screen works at desktop (1440 px) and phone (390 px) width.</p></div>'
            f'<a class="btn primary" href="{href("IN-00")}" style="background:#fff;color:var(--navy)">Start at login {ic("arrow-r", 16)}</a>'
            f'</div></header><main class="map-wrap">{flow}<div class="mods">{"".join(cards)}</div>{how}</main>'
            f'</body></html>')

def main():
    os.makedirs(OUT, exist_ok=True)
    count = 0
    for mod in (screens_in, screens_mm, screens_ln, screens_fa, screens_hr, screens_bi):
        for fn in mod.SCREEN_FUNCS:
            code = fn.__name__.upper()[:2] + "-" + fn.__name__[2:]
            html = fn()
            with open(os.path.join(OUT, SCREENS[code]["file"]), "w", encoding="utf-8") as f:
                f.write(html)
            count += 1
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index())
    print("wrote", count, "screens + index")

main()
