"""Page shell: sidebar, top bar, mobile tab bar."""
from core import *

FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">')

def head(title):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            f'<title>{E(title)}</title>{FONT}<link rel="stylesheet" href="styles.css"></head>')

def sidebar(active_mod, active_code):
    items = []
    for key in NAV_ORDER:
        m = MODULES[key]
        on = key == active_mod
        cls = "nav-item on" if on else "nav-item"
        items.append(f'<li><a class="{cls}" href="{href(MOD_HOME[key])}"{" aria-current=page" if on else ""}>'
                     f'<span class="nav-ic" style="--mc:{m["color"]}">{ic(m["icon"], 20)}</span><span>{E(m["name"])}</span></a>')
        if on and key != "HOME":
            subs = [c for c, s in SCREENS.items() if s["mod"] == key and c != "IN-00"]
            if key == "IN":
                subs = ["IN-02", "IN-03", "IN-04", "IN-05", "IN-06"]
            sub = "".join(
                f'<li><a class="sub-item{" on" if c == active_code else ""}" href="{href(c)}">{E(SCREENS[c]["label"])}</a></li>'
                for c in subs)
            items.append(f'<ul class="subnav">{sub}</ul>')
        items.append("</li>")
    return (f'<aside class="sidebar" id="sidebar" aria-label="Main navigation"><div class="sb-in">'
            f'<a class="brand" href="{href("IN-01")}"><img src="assets/aimcoop-logo.png" alt="AIMCOOP logo" width="40" height="40">'
            f'<span>AIMCOOP ERP</span></a>'
            f'<nav><ul class="nav">{"".join(items)}</ul></nav>'
            f'<div class="nav-foot"><a class="nav-item" href="#">{ic("settings", 20)}<span>Settings</span></a>'
            f'<a class="nav-item" href="{href("IN-00")}">{ic("logout", 20)}<span>Log out</span></a></div></div></aside>')

def topbar(mod, crumbs, user=None):
    name, role, ini = user or USERS[mod]
    cr = []
    for i, (text, code) in enumerate(crumbs):
        last = i == len(crumbs) - 1
        if code and not last:
            cr.append(f'<a href="{href(code)}">{E(text)}</a>')
        else:
            cr.append(f'<span{" aria-current=page" if last else ""}>{E(text)}</span>')
    sep = f'<span class="sep">/</span>'
    return (f'<header class="topbar">'
            f'<button type="button" class="icon-btn menu-btn" aria-label="Open menu" data-menu>{ic("menu", 22)}</button>'
            f'<a class="m-brand" href="{href("IN-01")}"><img src="assets/aimcoop-logo.png" alt="" width="28" height="28"><span>AIMCOOP ERP</span></a>'
            f'<nav class="crumbs" aria-label="Breadcrumb">{sep.join(cr)}</nav>'
            f'<label class="input has-ic left global-search" for="g-search">{ic("search", 18)}'
            f'<input id="g-search" type="search" placeholder="Search member, loan or employee ID…" aria-label="Search"></label>'
            f'<div class="top-right">'
            f'<span class="date-chip">{ic("calendar", 16)}Nov 30, 2026</span>'
            f'<a class="icon-btn bell" href="{href("BI-06")}" aria-label="3 notifications">{ic("bell", 20)}<span class="nbadge">3</span></a>'
            f'<span class="user"><span class="avatar">{ini}</span><span class="who"><b>{E(name)}</b><small>{E(role)}</small></span></span>'
            f'</div></header>')

def tabbar(mod):
    items = [("HOME", "IN-01"), ("MM", "MM-01"), ("LN", "LN-01"), ("FA", "FA-01")]
    out = []
    for key, code in items:
        m = MODULES[key]
        on = " on" if key == mod else ""
        out.append(f'<a class="tb{on}" href="{href(code)}">{ic(m["icon"], 22)}<span>{E(m["short"])}</span></a>')
    on = " on" if mod in ("HR", "BI", "IN") else ""
    out.append(f'<button type="button" class="tb{on}" data-menu>{ic("grid", 22)}<span>More</span></button>')
    return f'<nav class="tabbar" aria-label="Quick navigation">{"".join(out)}</nav>'

def page(code, title, body, sub=None, actions="", crumbs=None, mod=None, user=None):
    s = SCREENS[code]
    mod = mod or s["mod"]
    m = MODULES[mod]
    crumbs = crumbs or ([(MODULES[mod]["name"], MOD_HOME[mod]), (s["label"], code)] if mod != "HOME" else [("Home", "IN-01")])
    subtitle = f'<p class="sub">{sub}</p>' if sub else ""
    acts = f'<div class="page-actions">{actions}</div>' if actions else ""
    doc_title = f"{code} {title} · AIMCOOP ERP"
    return (head(doc_title) +
            f'<body class="m-{mod.lower()}" style="--accent:{m["color"]}" data-screen="{code}">'
            f'<div class="app">{sidebar(mod, code)}<div class="scrim" data-menu></div>'
            f'<div class="main">{topbar(mod, crumbs, user)}'
            f'<main class="content" id="main"><div class="page-head"><div class="ph-text">'
            f'<h1>{E(title)}</h1>{subtitle}</div>{acts}</div>'
            f'{body}</main></div></div>{tabbar(mod)}'
            f'<div class="toast" role="status" hidden>{ic("check", 18)}<span></span></div>'
            f'<script src="app.js"></script></body></html>')
