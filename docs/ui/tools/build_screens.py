"""Generates docs/ui/components.html and docs/ui/screens/*.html from one source.

Run from the repo root: python3 -I docs/ui/tools/build_screens.py .
Then: python3 -I docs/ui/tools/nest.py . (tag nesting), capture.cjs checks, impeccable detect, the stories.
The generated HTML is committed; edit this file, not the HTML.
"""
import html
import os
import sys

ROOT = sys.argv[1]
UI = os.path.join(ROOT, "docs/ui")
SCREENS = os.path.join(UI, "screens")

SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
  <symbol id="i-more" viewBox="0 0 24 24"><circle cx="5" cy="12" r="1.4"/><circle cx="12" cy="12" r="1.4"/><circle cx="19" cy="12" r="1.4"/></symbol>
  <symbol id="i-cal" viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="15" rx="3"/><path d="M4 10h16M9 3v4M15 3v4"/></symbol>
  <symbol id="i-arrow" viewBox="0 0 24 24"><path d="M7 17L17 7M9 7h8v8"/></symbol>
  <symbol id="i-grid" viewBox="0 0 24 24"><rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/></symbol>
  <symbol id="i-back" viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></symbol>
  <symbol id="i-alert" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5h.01"/></symbol>
  <symbol id="i-up" viewBox="0 0 24 24"><path d="M12 19V5M6 11l6-6 6 6"/></symbol>
  <symbol id="i-down" viewBox="0 0 24 24"><path d="M12 5v14M6 13l6 6 6-6"/></symbol>
  <symbol id="i-top" viewBox="0 0 24 24"><path d="M5 4h14M12 20V8M7 13l5-5 5 5"/></symbol>
  <symbol id="i-bottom" viewBox="0 0 24 24"><path d="M5 20h14M12 4v12M7 11l5 5 5-5"/></symbol>
  <symbol id="i-edit" viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16v4z"/></symbol>
  <symbol id="i-info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.5h.01"/></symbol>
  <symbol id="i-grip" viewBox="0 0 24 24"><circle cx="9" cy="6" r="1.3"/><circle cx="15" cy="6" r="1.3"/><circle cx="9" cy="12" r="1.3"/><circle cx="15" cy="12" r="1.3"/><circle cx="9" cy="18" r="1.3"/><circle cx="15" cy="18" r="1.3"/></symbol>
  <symbol id="i-check" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></symbol>
  <symbol id="i-retry" viewBox="0 0 24 24"><path d="M4 12a8 8 0 1 0 2.5-5.8M4 4v4.5h4.5"/></symbol>
  <symbol id="i-trash" viewBox="0 0 24 24"><path d="M5 7h14M10 7V4h4v3M7 7l1 13h8l1-13"/></symbol>
</svg>"""

TICK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'


def icon(name, label=None):
    return f'<svg class="icon" aria-hidden="true"><use href="#i-{name}"/></svg>'


def e(s):
    return html.escape(s, quote=True)


def page(title, body, css_prefix="", script=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<link rel="stylesheet" href="{css_prefix}tokens.css">
<link rel="stylesheet" href="{css_prefix}screens/app.css">
</head>
<body>
{SPRITE}
{body}
<script>(function(){{const o=new URLSearchParams(location.search).get('only');if(!o)return;document.querySelectorAll('section.state').forEach(s=>{{if(s.id!==o)s.hidden=true;}});}})();</script>
{('<script>' + script + '</script>') if script else ''}
</body>
</html>
"""


def screen_page(title, body, script=""):
    return page(title, body, "../", script).replace('href="../screens/app.css"', 'href="app.css"')


_BAND = [0]


def _uniq_ids(inner, n):
    import re
    if n == 1:
        return inner
    inner = re.sub(r'\b(id|for)="([^"]+)"', lambda m: f'{m.group(1)}="{m.group(2)}-{n}"', inner)
    return re.sub(r'aria-(describedby|labelledby)="([^"]+)"', lambda m: f'aria-{m.group(1)}="' + " ".join(x + f"-{n}" for x in m.group(2).split()) + '"', inner)


def state(label, inner, interactive=False, sid=None):
    _BAND[0] += 1
    inner = _uniq_ids(inner, _BAND[0])
    attrs = '' if interactive else ' inert'
    sid_attr = f' id="{sid}"' if sid else ''
    return f'<section class="state"{sid_attr}{attrs} aria-label="State: {e(label)}"><p class="state-label">{e(label)}</p>\n{inner}\n</section>'



# ================= round 2 generator body =================
_state_r1 = state


def state(label, inner, interactive=False, sid=None):
    out = _state_r1(label, inner, interactive, sid)
    return out.replace('<section class="state"', '<section class="state" data-interactive', 1) if interactive else out


def top():
    return ('<header class="top"><a class="wordmark" href="lists.html">Todo</a>'
            '<div class="acct"><span class="who">Signed in as <b>Noor de Vries</b></span><a href="#signout">Sign out</a></div></header>')


def banner(kind, text, ico=None):
    ico = ico or ("info" if kind == "info" else "alert")
    role = "status" if kind == "info" else "alert"
    return f'<div class="banner {kind}" role="{role}">{icon(ico)}<p>{text}</p></div>'


import re
import re as _re
_TOK = open(os.path.join(UI, "tokens.css"), encoding="utf-8").read()
_TEXT2 = ";".join(f"{m.group(1)}:{int(m.group(2)) * 2}px" for m in _re.finditer(r"(--text-[a-z0-9-]+):\s*(\d+)px", _TOK))
T2 = "200% text (every text size doubled, layout unchanged: the page reflows)"


def text2(inner):
    return f'<div class="text2" style="{_TEXT2}">{inner}</div>'


def ua(text, lang=None):
    """User-authored text: direction from content, language for hyphenation when known."""
    l = f' lang="{lang}"' if lang else ''
    return f'<span dir="auto"{l}>{e(text)}</span>'


# ---------- data ----------
HOME = [
    dict(t="Call the plumber about the kitchen tap", due="Sat 5 Dec", overdue=True),
    dict(t="Oat milk", done=True),
    dict(t="Book a dentist appointment", due="Sat 12 Dec"),
    dict(t="Water the plants"),
    dict(t="Return library books", done=True),
    dict(t="Pay the energy bill", due="Fri 18 Dec"),
    dict(t="Find the warranty card for the washing machine before the repair visit on Thursday"),
]
GROCERIES = [dict(t="Sourdough loaf"), dict(t="Tomatoes"), dict(t="Coffee beans", done=True), dict(t="Oat milk"),
             dict(t="Lemons"), dict(t="Rice"), dict(t="Dish soap", done=True), dict(t="Cheddar"), dict(t="Bananas")]
MIXED = [
    dict(t="Bake a ‘kanelbullar’ batch for the neighbours 🎄", due="Sun 20 Dec"),
    dict(t="買い物リストを確認する"),
    dict(t="להתקשר לסבתא ביום שישי", due="Fri 11 Dec"),
    dict(t="Renew the Rechtsschutzversicherungsgesellschaftsvertrag before the deadline, and ask whether the excess has changed since last year, because the letter from November mentioned new terms that start on the first of January", due="Thu 31 Dec", lang="de"),
]
THIRTY = (HOME + [
    dict(t="Sort the winter clothes"), dict(t="Fix the squeaky door", done=True), dict(t="Order printer ink", due="Mon 30 Nov", overdue=True),
    dict(t="Defrost the freezer"), dict(t="Clean the oven", done=True), dict(t="Replace the hallway bulb"),
    dict(t="Renew the parking permit", due="Thu 3 Dec", overdue=True), dict(t="Book the chimney sweep"), dict(t="Wash the curtains", done=True),
    dict(t="Bleed the radiators"), dict(t="Recycle the old batteries", done=True), dict(t="Buy a new doormat"),
    dict(t="Check the smoke alarms", due="Tue 15 Dec"), dict(t="Return the drill to Sam", done=True), dict(t="Paint the shed door"),
    dict(t="Measure the window for blinds"), dict(t="Donate the old sofa", done=True), dict(t="Cancel the magazine subscription"),
    dict(t="Descale the kettle", done=True), dict(t="Oil the bike chain"), dict(t="Plant the tulip bulbs", done=True),
    dict(t="Frame the holiday photos", due="Wed 23 Dec"), dict(t="Tidy the garage", done=True),
])[:30]
LISTS = [("Home", "lilac"), ("Groceries", "mint"), ("Work", "sky"), ("Errands", "peach")]
MANY_LISTS = [("Home", "lilac"), ("Groceries", "mint"), ("Work", "sky"), ("Errands", "peach"), ("Garden", "mint"), ("Books to read", "lilac"),
              ("Gifts", "peach"), ("Car", "sky"), ("Trip to Lisbon", "sky"), ("Bills", "peach"), ("Kids’ school", "lilac"), ("Recipes", "mint"),
              ("Birthday party", "peach"), ("Bathroom refit", "sky"), ("Running", "mint"), ("Plants", "lilac")]
LONG_LIST = "Presents to buy before the family dinner on the 24th, and the wrapping paper, tape and cards for everyone"[:100]


# ---------- todo rows ----------
def todo_row(td, actions=True, cls_extra="", row_err=None, after="", pending=False):
    cls = ["todo"]
    done = td.get("done")
    if done:
        cls.append("is-done")
    if td.get("overdue") and not done:
        cls.append("is-overdue")
    if cls_extra:
        cls.append(cls_extra)
    title = td["t"]
    meta = []
    if td.get("overdue"):
        meta.append(f'<span class="badge"{" hidden" if done else ""}>Overdue</span>')
    if td.get("due"):
        meta.append(f'<span class="due">{icon("cal")}<span class="sr-only">Due </span>{e(td["due"])}</span>')
    if pending:
        meta.append('<span class="due"><span class="spinner" aria-hidden="true"></span>Saving…</span>')
    meta_html = f'<div class="meta">{"".join(meta)}</div>' if meta else ''
    checked = " checked" if done else ""
    data_overdue = ' data-overdue="1"' if td.get("overdue") else ''
    if actions:
        act = (f'<span class="handle" aria-hidden="true" title="Drag to reorder">{icon("grip")}</span>'
               f'<button class="icon-btn" type="button" aria-label="Actions for {e(title)}" aria-haspopup="menu"{" aria-expanded=\"true\"" if cls_extra == "is-active" else ""}>{icon("more")}</button>')
    else:
        act = '<span></span><span></span>'
    err = (f'<p class="row-err" role="alert">{icon("alert")}{row_err}<button class="text-btn" type="button">{icon("retry")}Retry</button></p>' if row_err else '')
    return (f'<li class="{" ".join(cls)}"{data_overdue}><label class="check"><input type="checkbox"{checked} aria-label="{e(title)}">{TICK}</label>'
            f'<div class="body"><span class="ttl" dir="auto"{(" lang=" + chr(34) + td["lang"] + chr(34)) if td.get("lang") else ""}>{e(title)}</span>{meta_html}</div>{act}{err}{after}</li>')


def todo_list(items, actions=True, active=None, menu_html="", lifted=None, drop_after=None, row_err=None, saved=None, pending=None, nojs=False):
    out = []
    for i, t in enumerate(items):
        extra = "is-active" if i == active else ("is-lifted" if i == lifted else ("is-saved" if i == saved else ""))
        row = todo_row(t, actions, extra, row_err[1] if row_err and row_err[0] == i else None,
                       menu_html if i == active else "", pending=(i == pending))
        if nojs:
            row = re.sub(r'<span class="handle"[^>]*>.*?</span>', '<span></span>', row)
            row = re.sub(r'<button class="icon-btn" type="button" aria-label="Actions for ([^"]*)" aria-haspopup="menu">(.*?)</button>',
                         r'<a class="icon-btn" href="edit-todo.html" aria-label="Edit, move or delete \1">\2</a>', row)
        out.append(row)
        if drop_after is not None and i == drop_after:
            out.append('<li class="drop-line" aria-hidden="true"></li>')
    return '<ul class="todos">' + "".join(out) + '</ul>'


ROW_MENU = (lambda title, at_bottom=False, at_top=False:
            f'<ul class="menu" role="menu" aria-label="Actions for {e(title)}">'
            f'<li role="menuitem">{icon("edit")}Edit</li><hr>'
            f'<li role="menuitem"{" aria-disabled=\"true\"" if at_top else ""}>{icon("up")}Move up</li>'
            f'<li role="menuitem"{" aria-disabled=\"true\"" if at_bottom else ""}>{icon("down")}Move down</li>'
            f'<li role="menuitem"{" aria-disabled=\"true\"" if at_top else ""}>{icon("top")}Move to top</li>'
            f'<li role="menuitem"{" aria-disabled=\"true\"" if at_bottom else ""}>{icon("bottom")}Move to bottom</li><hr>'
            f'<li role="menuitem" class="danger">{icon("trash")}Delete</li></ul>')

LIST_MENU = (f'<ul class="menu" role="menu" aria-label="Actions for list Home" style="position:absolute;right:0;top:calc(100% + var(--spacing-1));z-index:3">'
             f'<li role="menuitem">{icon("edit")}Rename</li><hr>'
             f'<li role="menuitem" aria-disabled="true">{icon("up")}Move up</li><li role="menuitem">{icon("down")}Move down</li>'
             f'<li role="menuitem" aria-disabled="true">{icon("top")}Move to top</li><li role="menuitem">{icon("bottom")}Move to bottom</li><hr>'
             f'<li role="menuitem" class="danger">{icon("trash")}Delete list</li></ul>')


# ---------- navigation ----------
# AC-028: open count, earliest open due date, overdue count per list (sample data)
SUMMARY = {
    "Home": (5, "Sat 5 Dec", 1), "Home & garden": (5, "Sat 5 Dec", 1), "Groceries": (7, None, 0),
    "Work": (3, "Mon 14 Dec", 0), "Errands": (0, None, 0), "Garden": (2, "Sun 20 Dec", 0),
    "Books to read": (4, None, 0), "Trip to Lisbon": (6, "Fri 15 Jan", 0), "Bills": (2, "Thu 10 Dec", 1),
}
ALL_DONE = object()


def summary_of(name):
    if name in SUMMARY:
        return SUMMARY[name]
    return ((len(name) * 7) % 9, None, 0)


_CARD = [0]


def summary_html(name, override=None, sid=""):
    n, due, over = override or summary_of(name)
    if n is ALL_DONE:
        main = "All done"
    elif n == 0:
        main = "No todos"
    else:
        main = f"{n} open"
    d = (f'<span class="due">{icon("cal")}<span class="sr-only">next due </span>{due}</span>' if due else '')
    b = (f'<span class="badge">{over} overdue</span>' if over else '')
    return f'<span class="sum"{(" id=" + chr(34) + sid + chr(34)) if sid else ""}><span>{main}</span>{d}{b}</span>'


def rail_count(name):
    n = summary_of(name)[0]
    if n is ALL_DONE or not n:
        return ''
    return f'<span class="count"><span class="sr-only">, </span><span data-n>{n}</span><span class="sr-only"> open</span></span>'


def chips(current="Home", lists=None):
    lists = lists or LISTS + [("Garden", "mint")]
    out = [f'<a class="chip" href="lists.html">{icon("grid")}<span>All lists</span></a>']
    for name, _ in lists:
        cur = ' aria-current="page"' if name == current else ''
        out.append(f'<a class="chip" href="#{e(name.lower())}" title="{e(name)}"{cur}><span>{e(name)}</span></a>')
    return '<nav class="chips" aria-label="Lists">' + "".join(out) + '</nav>'


def rail(current="Home", lists=None):
    many = lists is not None
    lists = lists or LISTS + [("Garden", "mint"), ("Books to read", "lilac")]
    items = "".join(
        f'<li><a href="#{e(n.lower())}" data-rail="{e(n.lower())}"{" aria-current=\"page\"" if n == current else ""}><i class="dot c-{c}"></i><span>{e(n)}</span>{rail_count(n)}</a></li>'
        for n, c in lists)
    return (f'<nav class="rail{" scroll" if many else ""}" aria-label="All your lists"><a href="lists.html">{icon("grid")}<span>All lists</span></a>'
            f'<h2>Lists</h2><ul>{items}</ul><a class="new" href="lists.html#new">{icon("plus")}<span>New list</span></a></nav>')


# ---------- add bar ----------
def addbar(value="", error=None, date_open=False, date_value="", date_error=None, banner_html="", toast="", disabled=False):
    inv = ' invalid' if error else ''
    described = ' aria-describedby="add-err" aria-invalid="true"' if error else ''
    err = f'<p class="err" id="add-err">{icon("alert")}{e(error)}</p>' if error else ''
    date = ''
    if date_open:
        dinv = ' invalid' if date_error else ''
        dd = ' aria-describedby="date-err" aria-invalid="true"' if date_error else ''
        date = (f'<div class="add-date"><label class="field date-field{dinv}"><span class="sr-only">Due date</span>'
                f'<input type="date" name="due" value="{e(date_value)}" aria-label="Due date"{dd}></label>'
                f'<button class="text-btn" type="button">Remove date</button></div>'
                + (f'<p class="err" id="date-err">{icon("alert")}{e(date_error)}</p>' if date_error else ''))
    dis = ' disabled' if disabled else ''
    return (f'<form class="addbar" action="#" method="post" data-add>{toast}'
            f'<div class="add"><label class="field{inv}"><input name="title" value="{e(value)}" placeholder="Add a todo" aria-label="New todo" autocomplete="off"{described}{dis}>'
            f'<button class="icon-btn" type="button" aria-label="Add date" aria-expanded="{"true" if date_open else "false"}" data-date-toggle{dis}>{icon("cal")}</button></label>'
            f'<button class="btn btn-primary" type="submit"{dis}>{icon("plus")}Add</button></div>{date}{err}{banner_html}</form>')


# ---------- list detail ----------
def list_head(title="Home", colour="lilac", mark_all=True, clear=True, menu_open=False, title_html=None):
    bulk = []
    if mark_all:
        bulk.append(f'<button class="btn btn-sm btn-secondary" type="button" data-mark-all>{icon("check")}Mark all done</button>')
    if clear:
        bulk.append(f'<button class="btn btn-sm btn-secondary danger-text" type="button" data-clear>{icon("trash")}Clear completed</button>')
    bulk_html = f'<div class="bulk">{"".join(bulk)}</div>' if bulk else ''
    th = title_html or f'<h1 class="title" data-list-title dir="auto">{e(title)}</h1>'
    exp = ' aria-expanded="true"' if menu_open else ''
    return (f'<div class="list-head c-{colour}" data-list-head><div class="title-row" style="position:relative">{th}'
            f'<button class="square" type="button" aria-label="Actions for list {e(title)}" aria-haspopup="menu"{exp}>{icon("more")}</button>'
            f'{LIST_MENU if menu_open else ""}</div>{bulk_html}</div>')


def list_screen(title="Home", items=HOME, colour="lilac", mark_all=None, clear=None, add=None, static=True,
                panel_html=None, head=None, above_panel="", rows_kw=None, overlay="", nav_lists=None):
    if mark_all is None:
        mark_all = any(not t.get("done") for t in items)
    if clear is None:
        clear = any(t.get("done") for t in items)
    panel = panel_html if panel_html is not None else f'<section class="panel" aria-label="Todos in {e(title)}">{todo_list(items, **(rows_kw or {}))}</section>'
    head = head if head is not None else list_head(title, colour, mark_all, clear)
    return (f'<div class="stage"><div class="page app{" static" if static else ""}">{top()}<div class="layout">{rail(title, nav_lists)}<div class="main">{chips(title, nav_lists)}'
            f'{head}{above_panel}{panel}{add if add is not None else addbar()}</div></div></div>{overlay}</div>')


def scrim(inner):
    return f'<div class="scrim overlay">{inner}</div>'


def dialog(h, p, action, cancel="Cancel", busy=False, err=None, as_form=False, focus=False):
    a = (f'<button class="btn btn-danger" type="button" aria-busy="true"><span class="spinner" aria-hidden="true"></span>{e(busy)}</button>' if busy
         else f'<button class="btn btn-danger" value="confirm"{"" if as_form else " type=\"button\""}>{e(action)}</button>')
    c = f'<button class="btn btn-secondary{" is-focus" if focus else ""}" value="cancel"{"" if as_form else " type=\"button\""}{" disabled" if busy else ""}>{cancel}</button>'
    errh = banner("error", err) if err else ''
    inner = f'<h2 id="c-h">{h}</h2><p>{p}</p>{errh}<div class="row">{c}{a}</div>'
    if as_form:
        return f'<dialog class="dialog" aria-labelledby="c-h"><form method="dialog">{inner}</form></dialog>'
    return f'<div class="dialog" role="alertdialog" aria-modal="true" aria-labelledby="c-h">{inner}</div>'


def frame(inner, scroll_to):
    """A phone-height viewport, scrolled, so the pinned add bar shows as it does on a device."""
    return f'<div class="viewport" data-scroll="{scroll_to}">{inner}</div>'


LIST_JS = r"""
(function(){
  document.querySelectorAll('.viewport[data-scroll]').forEach(v => { v.scrollTop = +v.dataset.scroll; });
  document.querySelectorAll('.rail.scroll ul').forEach(u => { const cur = u.querySelector('[aria-current]'); if (cur) u.scrollTop = cur.offsetTop - u.clientHeight / 2; });
  document.querySelectorAll('.chips').forEach(c => { const cur = c.querySelector('[aria-current]'); if (cur && cur.offsetLeft + cur.offsetWidth > c.clientWidth) c.scrollLeft = cur.offsetLeft - 20; });
  const band = document.querySelector('[data-interactive]');
  if (!band) return;
  const DATA = {
    home: null,
    groceries: [['Sourdough loaf',false],['Tomatoes',false],['Coffee beans',true],['Oat milk',false],['Lemons',false],['Rice',false],['Dish soap',true],['Cheddar',false],['Bananas',false]],
    work: [['Send the Q4 report',false,'Mon 14 Dec'],['Book the team lunch',false],['Update the rota',true],['Reply to the auditor',false,'Fri 11 Dec'],['Order a new headset',false]],
    errands: [['Post the parcel',false],['Pick up the dry cleaning',false],['Get the bike serviced',false,'Sat 19 Dec'],['Renew the library card',true],['Buy stamps',false]],
    garden: [['Rake the leaves',false],['Cover the pond',false],['Store the hose',true],['Prune the roses',false],['Buy bird seed',false]]
  };
  const COLOURS = {home:'lilac', groceries:'mint', work:'sky', errands:'peach', garden:'mint'};
  const tick = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
  const ic = n => `<svg class="icon" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  const esc = s => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const row = (t, done, due) => `<li class="todo${done?' is-done':''}"><label class="check"><input type="checkbox"${done?' checked':''} aria-label="${esc(t)}">${tick}</label><div class="body"><span class="ttl" dir="auto">${esc(t)}</span>${due?`<div class="meta"><span class="due">${ic('cal')}<span class="sr-only">Due </span>${esc(due)}</span></div>`:''}</div><span class="handle" aria-hidden="true" title="Drag to reorder">${ic('grip')}</span><button class="icon-btn" type="button" aria-label="Actions for ${esc(t)}" aria-haspopup="menu">${ic('more')}</button></li>`;
  const list = () => band.querySelector('.todos');
  const sync = () => {
    const boxes = [...band.querySelectorAll('.todo input[type=checkbox]')];
    const m = band.querySelector('[data-mark-all]'), c = band.querySelector('[data-clear]');
    if (m) m.hidden = !boxes.some(b => !b.checked);
    if (c) c.hidden = !boxes.some(b => b.checked);
    const bulk = band.querySelector('.bulk'); if (bulk) bulk.hidden = (!m || m.hidden) && (!c || c.hidden);
    const panel = band.querySelector('.panel');
    const empty = band.querySelector('[data-empty]');
    if (empty) empty.hidden = boxes.length > 0;
    if (panel) panel.hidden = boxes.length === 0;
    const cnt = band.querySelector('.rail a[aria-current] .count');
    const open = boxes.filter(b => !b.checked).length;
    if (cnt) { cnt.querySelector('[data-n]').textContent = String(open); cnt.hidden = open === 0; }
  };
  band.addEventListener('change', ev => {
    const cb = ev.target.closest('.todo input[type=checkbox]');
    if (!cb) return;
    const li = cb.closest('.todo');
    li.classList.toggle('is-done', cb.checked);
    if (li.dataset.overdue) {
      li.classList.toggle('is-overdue', !cb.checked);
      const badge = li.querySelector('.badge');
      if (badge) badge.hidden = cb.checked;
    }
    sync();
  });
  band.addEventListener('click', ev => {
    const t = ev.target.closest('.todo .ttl');
    if (!t || band.querySelector('.todo.edit')) return;
    const li = t.closest('.todo'); const old = li.innerHTML; const was = li.querySelector('input[type=checkbox]').checked;
    const title = t.textContent;
    li.classList.add('edit');
    li.innerHTML = `<form style="grid-column:1/-1" aria-label="Edit ${esc(title)}"><label class="sr-only" for="ie-x">Title</label><div class="field"><textarea id="ie-x" rows="1" dir="auto">${esc(title)}</textarea></div><div class="row" style="margin-top:var(--spacing-3)"><button class="btn btn-primary" type="submit">Save</button><button class="btn btn-secondary" type="button" data-cancel>Cancel</button></div></form>`;
    const ta = li.querySelector('textarea'); ta.focus(); ta.setSelectionRange(ta.value.length, ta.value.length);
    const restore = nt => {
      li.classList.remove('edit'); li.innerHTML = old; li.querySelector('input[type=checkbox]').checked = was;
      if (nt) { li.querySelector('.ttl').textContent = nt; li.querySelector('input[type=checkbox]').setAttribute('aria-label', nt); }
      li.querySelector('input[type=checkbox]').focus();
    };
    li.querySelector('form').addEventListener('submit', e2 => { e2.preventDefault(); const v = ta.value.trim(); if (v) restore(v); });
    li.querySelector('[data-cancel]').addEventListener('click', () => restore());
    ta.addEventListener('keydown', k => { if (k.key === 'Escape') restore(); if (k.key === 'Enter' && !k.shiftKey) { k.preventDefault(); li.querySelector('form').requestSubmit(); } });
  });
  const form = band.querySelector('[data-add]');
  form.addEventListener('submit', ev => {
    ev.preventDefault();
    const input = form.querySelector('input[name=title]');
    const t = input.value.trim();
    const field = input.closest('.field');
    let err = form.querySelector('#add-err');
    if (t.length < 1 || [...new Intl.Segmenter().segment(t)].length > 200) {
      field.classList.add('invalid'); input.setAttribute('aria-invalid','true');
      if (!err) { form.querySelector('.add').insertAdjacentHTML('afterend','<p class="err" id="add-err">' + ic('alert') + 'Title must be 1–200 characters</p>'); input.setAttribute('aria-describedby','add-err'); }
      input.focus(); return;
    }
    field.classList.remove('invalid'); input.removeAttribute('aria-invalid'); if (err) err.remove();
    const d = form.querySelector('input[type=date]');
    let due = '';
    if (d && d.value) { const dt = new Date(d.value + 'T12:00'); due = dt.toLocaleDateString('en-GB', {weekday:'short', day:'numeric', month:'short'}).replace(',', ''); }
    list().insertAdjacentHTML('beforeend', row(t, false, due));
    input.value = ''; if (d) d.closest('.add-date').remove();
    form.querySelector('[data-date-toggle]').setAttribute('aria-expanded','false');
    input.focus(); sync();
  });
  form.querySelector('[data-date-toggle]').addEventListener('click', ev => {
    const b = ev.currentTarget;
    if (b.getAttribute('aria-expanded') === 'true') return;
    b.setAttribute('aria-expanded','true');
    form.querySelector('.add').insertAdjacentHTML('afterend','<div class="add-date"><label class="field date-field"><span class="sr-only">Due date</span><input type="date" name="due" min="2000-01-01" max="2100-12-31" aria-label="Due date"></label></div>');
    form.querySelector('input[type=date]').focus();
  });
  const m = band.querySelector('[data-mark-all]');
  const dropToast = () => band.querySelectorAll('.addbar [data-undo-toast]').forEach(t => t.remove());
  if (m) m.addEventListener('click', () => {
    const changed = [...band.querySelectorAll('.todo input[type=checkbox]')].filter(cb => !cb.checked);
    changed.forEach(cb => { cb.checked = true; cb.dispatchEvent(new Event('change', {bubbles:true})); });
    dropToast();
    const n = changed.length;
    band.querySelector('.addbar').insertAdjacentHTML('afterbegin', `<div class="toast" role="status" data-undo-toast>${ic('check')}<span>${n} todo${n===1?'':'s'} marked done</span><button class="text-btn" type="button" data-undo>${ic('retry')}Undo</button></div>`);
    band.querySelector('[data-undo]').addEventListener('click', () => {
      changed.forEach(cb => { if (cb.isConnected && cb.checked) { cb.checked = false; cb.dispatchEvent(new Event('change', {bubbles:true})); } });
      dropToast(); band.querySelector('.addbar input[name=title]')?.focus();
    });
    band.querySelector('[data-undo]').focus();
  });
  // the message stays until the next action
  band.addEventListener('click', ev => { if (!ev.target.closest('[data-undo-toast], [data-mark-all]')) dropToast(); }, true);
  const dlg = band.querySelector('dialog');
  const c = band.querySelector('[data-clear]');
  if (c && dlg) c.addEventListener('click', () => {
    const n = band.querySelectorAll('.todo.is-done').length;
    const name = band.querySelector('[data-list-title]').textContent;
    dlg.querySelector('h2').textContent = `Remove ${n} completed todo${n===1?'':'s'} from “${name}”?`;
    dlg.querySelector('[value=confirm]').textContent = `Remove ${n} todo${n===1?'':'s'}`;
    dlg.showModal();
  });
  if (dlg) dlg.addEventListener('close', () => {
    if (dlg.returnValue === 'confirm') band.querySelectorAll('.todo.is-done').forEach(li => li.remove());
    sync();
  });
  const go = key => {
    band.querySelectorAll('.chip, .rail a[data-rail]').forEach(x => x.removeAttribute('aria-current'));
    band.querySelectorAll(`.chip[href="#${key}"], .rail a[data-rail="${key}"]`).forEach(x => x.setAttribute('aria-current','page'));
    const name = band.querySelector(`.chip[href="#${key}"]`).textContent.trim();
    band.querySelector('[data-list-title]').textContent = name;
    const head = band.querySelector('[data-list-head]');
    head.className = 'list-head c-' + COLOURS[key];
    band.querySelector('.panel').setAttribute('aria-label', 'Todos in ' + name);
    if (DATA.home === null) DATA.home = list().innerHTML;
    list().innerHTML = key === 'home' ? DATA.home : DATA[key].map(r => row(r[0], r[1], r[2])).join('');
    sync();
  };
  band.querySelectorAll('.chip[href^="#"], .rail a[data-rail]').forEach(a => a.addEventListener('click', ev => {
    ev.preventDefault(); go((a.dataset.rail) || a.getAttribute('href').slice(1));
  }));
  sync();
})();
"""


def clear_dialog_native():
    return dialog("Remove 2 completed todos from “Home”?", "They’re deleted for good.", "Remove 2 todos", as_form=True)


def _match_div_end(h, start):
    depth = 0
    for m in re.finditer(r'<div\b|</div>', h[start:]):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0:
            return start + m.start()
    raise ValueError('unbalanced div')


def add_main(h):
    if '<main' in h:
        return h
    i = h.find('<div class="main">')
    if i >= 0:
        j = _match_div_end(h, i)
        return h[:i] + '<main class="main">' + h[i + len('<div class="main">'):j] + '</main>' + h[j + 6:]
    m = re.search(r'<div class="page[^"]*"', h)
    k = h.find('</header>', m.start()) if m else -1
    if not m or k < 0:
        return h
    j = _match_div_end(h, m.start())
    k += len('</header>')
    return h[:k] + '<main>' + h[k:j] + '</main>' + h[j:]


_state_raw = state
def state(label, html, **kw):
    return _state_raw(label, add_main(html), **kw)


def build_list():
    empty = ('<div class="empty" data-empty hidden><h2>Nothing here yet</h2><p>Add your first todo below.</p></div>')
    interactive = list_screen().replace('<section class="panel"', empty + '<section class="panel"') + clear_dialog_native()
    long_rows = THIRTY
    bands = [
        state("Default, with JavaScript (clickable: add, tick, tap a title to edit it, switch lists, mark all done, clear completed). Phone: the add bar is pinned to the bottom (see “30 todos”). From 1024 px a rail of lists replaces the chips.",
              interactive, interactive=True, sid="default"),
        state("30 todos, scrolled to the middle on a phone-height screen: the add bar stays pinned in thumb reach",
              frame(list_screen(items=long_rows, static=False), 900)),
        state("Empty list (no todos yet)", list_screen(items=[], panel_html='<div class="empty"><h2>Nothing here yet</h2><p>Add your first todo below.</p></div>')),
        state("Long and mixed-script titles (wrap in full; German hyphenates)", list_screen(items=MIXED + HOME[:2])),
        state("All done: “Mark all done” hidden", list_screen(items=[dict(t=x["t"], done=True) for x in HOME[:4]])),
        state("Nothing done: “Clear completed” hidden", list_screen(items=[dict(x, done=False) for x in HOME[:4]])),
        state("Add date open (one tap on the calendar button)", list_screen(add=addbar(value="Buy wrapping paper", date_open=True, date_value="2026-12-19"))),
        state("Invalid title (empty after trimming)", list_screen(add=addbar(value="", error="Title must be 1–200 characters"))),
        state("Invalid due date (the entered date is kept)", list_screen(add=addbar(value="Plan the trip", date_open=True, date_value="1999-01-01", date_error="Enter a date between 2000 and 2100"))),
        state("Todo limit reached (500): the message sits under the add field; Add is disabled until a todo is removed", list_screen(
            add=addbar(value="One more thing", disabled=True, banner_html=banner("error", "<strong>A list can hold at most 500 todos.</strong> Delete or clear some to add more.")))),
        state("Todo actions menu open, anchored to its row; at the last row it opens upward (Base UI Menu collision), and the moves down are disabled",
              list_screen(rows_kw=dict(active=6, menu_html=ROW_MENU(HOME[6]["t"], at_bottom=True).replace('class="menu"', 'class="menu up"', 1)))),
        state("List actions menu open (rename, move, delete the list)", list_screen(head=list_head(menu_open=True))),
        state("Reordering: dragging “Water the plants” by its handle, drop line below “Oat milk” (keyboard: Move up / Move down in the row menu)",
              list_screen(items=HOME[:3] + [HOME[3]] + HOME[4:], rows_kw=dict(lifted=3, drop_after=1))),
        state("Clear completed: confirmation over the list (Base UI Alert Dialog)", list_screen(overlay=scrim(dialog("Remove 2 completed todos from “Home”?", "They’re deleted for good.", "Remove 2 todos")))),
        state("Tick didn’t reach the server: the row is back in its saved state, with Retry", list_screen(rows_kw=dict(row_err=(3, "Not saved. Check your connection.")))),
        state("“Mark all done” done: the message and Undo stay above the add bar until the next action (AC-043)", list_screen(
            items=[dict(td, done=True, overdue=False) for td in HOME], head=list_head(mark_all=False),
            add=addbar(toast=f'<div class="toast" role="status">{icon("check")}<span>5 todos marked done</span><button class="text-btn" type="button">{icon("retry")}Undo</button></div>'))),
        state("Undo failed (offline): the todos stay done; Retry tries the undo again", list_screen(
            items=[dict(td, done=True, overdue=False) for td in HOME], head=list_head(mark_all=False),
            add=addbar(toast=f'<div class="toast error" role="alert">{icon("alert")}<span>Couldn’t undo. Nothing was changed.</span><button class="text-btn" type="button">{icon("retry")}Retry</button></div>'))),
        state("Without JavaScript: after the reload the same message, and Undo is a form post with the changed todos’ IDs", list_screen(
            items=[dict(td, done=True, overdue=False) for td in HOME], head=list_head(mark_all=False), rows_kw=dict(nojs=True),
            add='<form id="undo-mark-all" action="#" method="post" hidden><input type="hidden" name="ids" value="t1,t3,t4,t6,t7"></form>'
                + addbar(toast=f'<div class="toast" role="status">{icon("check")}<span>5 todos marked done</span><button class="text-btn" type="submit" form="undo-mark-all">{icon("retry")}Undo</button></div>'))),
        state("“Mark all done” failed: nothing changed (toast above the add bar, with Retry)", list_screen(
            add=addbar(toast=f'<div class="toast error" role="alert">{icon("alert")}<span>Couldn’t mark the todos done. Nothing was changed.</span><button class="text-btn" type="button">{icon("retry")}Retry</button></div>'))),
        state("Adding on a slow network: the todo shows at once, marked “Saving…”; the field is ready for the next one",
              list_screen(items=HOME + [dict(t="Buy wrapping paper")], rows_kw=dict(pending=7))),
        state("Add didn’t reach the server: the new todo stays, with Retry; nothing typed is lost",
              list_screen(items=HOME + [dict(t="Buy wrapping paper")], rows_kw=dict(row_err=(7, "Not saved. Check your connection.")))),
        state("Without JavaScript: each “…” is a link to the todo’s edit page (edit, position, delete); the list’s “…” links to Edit list",
              list_screen(rows_kw=dict(nojs=True)).replace('<button class="square" type="button" aria-label="Actions for list Home" aria-haspopup="menu">', '<a class="square" href="rename-list.html" aria-label="Edit, move or delete list Home">').replace(icon("more") + '</button></div>', icon("more") + '</a></div>', 1)),
        state("After “Clear completed”: back on the list, “2 todos removed” above the add bar",
              list_screen(items=[x for x in HOME if not x.get("done")], add=addbar(toast=f'<div class="toast" role="status">{icon("check")}<span>2 todos removed</span></div>'))),
        state("100 lists: the chip row starts at the current list; from 1024 px the rail scrolls on its own",
              list_screen(title="Trip to Lisbon", colour="sky", items=MIXED[:1] + HOME[2:5], nav_lists=MANY_LISTS)),
        state("Loading (slow network): the add bar works straight away; only the list waits",
              list_screen(panel_html='<div class="panel" aria-busy="true" aria-label="Loading todos">' + ''.join(
                  f'<div class="todo"><span></span><div class="body"><div class="skel" style="width:{w}%"></div></div><span></span><span></span></div>' for w in (70, 40, 85, 55, 60)) + '</div>',
                  head=list_head(mark_all=False, clear=False))),
        state(T2, text2(list_screen(items=HOME[:3]))),
    ]
    return screen_page("Screen: list (todos)", "\n".join(bands), LIST_JS)


# ---------- lists overview ----------
def card(name, colour, lang=None, cls="", summ=None):
    _CARD[0] += 1
    k = f"card{_CARD[0]}"
    # the link's name is the list name; the summary is its description (AC-028)
    return (f'<li><a class="card c-{colour}{(" " + cls) if cls else ""}" href="list.html" title="{e(name)}" aria-labelledby="{k}-n" aria-describedby="{k}-s">'
            f'<span class="name" id="{k}-n" dir="auto"{(" lang=" + chr(34) + lang + chr(34)) if lang else ""}>{e(name)}</span>'
            f'{summary_html(name, summ, k + "-s")}</a></li>')


def overview(cards, header_extra="", title="Your lists", busy=False, above=""):
    items = "".join(card(*c) if isinstance(c, tuple) else c for c in cards)
    b = ' aria-busy="true"' if busy else ''
    return (f'<div class="page app">{top()}<div class="title-row"><h1 class="title">{e(title)}</h1>'
            f'<button class="square" type="button" aria-label="New list" aria-expanded="false" data-new-list>{icon("plus")}</button></div>'
            f'{header_extra}{above}<ul class="cards"{b}>{items}</ul></div>')


def new_list_form(value="", error=None, limit=False, busy=False):
    inv = ' invalid' if error else ''
    d = ' aria-invalid="true" aria-describedby="nl-err"' if error else ''
    err = f'<p class="err" id="nl-err">{icon("alert")}{e(error)}</p>' if error else ''
    btn = (f'<button class="btn btn-primary" type="submit" aria-busy="true"><span class="spinner" aria-hidden="true"></span>Creating…</button>' if busy
           else f'<button class="btn btn-primary" type="submit"{" disabled" if limit else ""}>Create list</button>')
    return (f'<form class="field-group" action="#" method="post" data-new-list-form><div class="add"><label class="field{inv}"><input name="name" value="{e(value)}" placeholder="List name" aria-label="List name" autocomplete="off"{d}{" readonly" if busy else ""}></label>'
            f'{btn}</div>{err}</form>')


OVERVIEW_JS = r"""
(function(){
  const COLOURS = ['lilac','mint','sky','peach'];
  const esc = s => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  document.querySelectorAll('[data-interactive]').forEach(band => {
    const form = band.querySelector('[data-new-list-form]');
    const toggle = band.querySelector('[data-new-list]');
    let cards = band.querySelector('.cards');
    if (toggle && form) toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      form.hidden = open;
      if (!open) form.querySelector('input').focus();
    });
    form.addEventListener('submit', ev => {
      ev.preventDefault();
      const input = form.querySelector('input');
      const name = input.value.trim();
      const field = input.closest('.field');
      const old = form.querySelector('.err'); if (old) old.remove();
      if (name.length < 1 || [...new Intl.Segmenter().segment(name)].length > 100) {
        field.classList.add('invalid'); input.setAttribute('aria-invalid','true');
        form.insertAdjacentHTML('beforeend','<p class="err" id="nl-err"><svg class="icon" aria-hidden="true"><use href="#i-alert"/></svg>List name must be 1–100 characters</p>');
        input.setAttribute('aria-describedby','nl-err'); input.focus(); return;
      }
      field.classList.remove('invalid'); input.removeAttribute('aria-invalid');
      const empty = band.querySelector('.empty');
      if (empty && !cards) {
        empty.insertAdjacentHTML('afterend', '<ul class="cards"></ul>');
        cards = band.querySelector('.cards');
        empty.querySelector('h2').textContent = 'Add another list, or open one';
        empty.querySelector('p').textContent = 'Lists you create appear below.';
      }
      const n = cards.children.length;
      cards.insertAdjacentHTML('beforeend', `<li><a class="card c-${COLOURS[n % 4]}" href="list.html" title="${esc(name)}" aria-labelledby="new${n}-n" aria-describedby="new${n}-s"><span class="name" id="new${n}-n" dir="auto">${esc(name)}</span><span class="sum" id="new${n}-s"><span>No todos</span></span></a></li>`);
      input.value = ''; input.focus();
    });
  });
})();
"""


def build_overview():
    first_run = (f'<div class="page app">{top()}<div class="title-row"><h1 class="title">Your lists</h1></div>'
                 '<div class="empty"><h2>Start your first list</h2><p>Give it a name, like Groceries or Work.</p>'
                 + new_list_form().replace('<form class="field-group"', '<form class="field-group" style="margin:0"') +
                 '</div></div>')
    default_interactive = overview(LISTS + [card(LONG_LIST[:52], "lilac", summ=(ALL_DONE, None, 0))],
                                   header_extra=new_list_form().replace('data-new-list-form>', 'data-new-list-form hidden>'))
    many = list(zip(
        ["Home", "Groceries", "Work", "Errands", "Garden", "Books to read", "Gifts", "Car", "Trip to Lisbon", "Bills", "Kids’ school", "Recipes"],
        ["lilac", "mint", "sky", "peach", "mint", "lilac", "peach", "sky", "sky", "peach", "lilac", "mint"]))
    mixed = [("買い物", "mint"), ("רשימת קניות", "sky"), ("🎄 Christmas", "peach"),
             ("Steuererklärungsunterlagen zusammensuchen und an die Steuerberaterin schicken, bevor die Frist am Monatsende abläuft", "lilac", "de"),
             (LONG_LIST, "mint")]
    opened = lambda s: s.replace('aria-expanded="false"', 'aria-expanded="true"', 1)
    drag = [card(*LISTS[0]), card(*LISTS[1]), '<li class="drop-slot" aria-hidden="true"></li>', card(*LISTS[3]), card("Work", "sky", cls="is-dragging")]
    bands = [
        state("First run (clickable: create lists; the field stays focused for the next one)", first_run, interactive=True, sid="first-run"),
        state("Default, with JavaScript (clickable: “+” opens the new-list field; the whole card opens the list)", default_interactive, interactive=True, sid="default"),
        state("New list field open", opened(overview(LISTS, header_extra=new_list_form("Garden")))),
        state("Creating (slow network)", opened(overview(LISTS, header_extra=new_list_form("Garden", busy=True)))),
        state("Create failed (offline): the name is kept", opened(overview(LISTS, header_extra=new_list_form("Garden") + banner("error", "<strong>Couldn’t create the list.</strong> Check your connection and try again.")))),
        state("Invalid list name", opened(overview(LISTS, header_extra=new_list_form("", "List name must be 1–100 characters")))),
        state("List limit reached (100): Create list is disabled", opened(overview(LISTS, header_extra=new_list_form("Plants", limit=True) + banner("error", "<strong>You can have at most 100 lists.</strong> Delete one to add another.")))),
        state("Reordering: dragging “Work” to the third place (keyboard: Move up / Move down in the list’s menu)", overview(drag)),
        state("Many lists (12 shown; 100 scroll the same way)", overview(many)),
        state("Long and mixed-script names (4 lines, then clipped; the full name is the card’s accessible name and tooltip, and the list’s title)", overview(mixed)),
        state("Loading (slow network)", f'<div class="page app">{top()}<div class="title-row"><h1 class="title">Your lists</h1></div><ul class="cards" aria-busy="true" aria-label="Loading lists">' + ''.join('<li><div class="skel-card"></div></li>' for _ in range(4)) + '</ul></div>'),
        state(T2, text2(overview(LISTS))),
    ]
    return screen_page("Screen: lists overview", "\n".join(bands), OVERVIEW_JS)


# ---------- edit todo ----------
LONG_TITLE = ("Ring the insurance company about the claim for the water damage in the kitchen, ask for the reference number, "
              "and send them the photos and the plumber’s invoice before the end of next week, then file.")
assert len(LONG_TITLE) == 200, len(LONG_TITLE)


def title_field(value, err=None, cls=""):
    inv = ' invalid' if err else ''
    d = ' aria-invalid="true" aria-describedby="t-err"' if err else ''
    return (f'<div class="field-group"><label class="field-label" for="t">Title</label><div class="field{inv}">'
            f'<textarea id="t" name="title" rows="1" dir="auto" class="{cls}"{d}>{e(value)}</textarea></div>'
            + (f'<p class="err" id="t-err">{icon("alert")}{e(err)}</p>' if err else '') + '</div>')


def date_field(value, err=None):
    inv = ' invalid' if err else ''
    d = ' aria-invalid="true" aria-describedby="d-err"' if err else (' aria-describedby="d-hint"' if not value else '')
    rm = f'<button class="text-btn flush" type="button">Remove date</button>' if value else ''
    hint = '' if value or err else '<p class="hint" id="d-hint">No due date. Pick one to add it.</p>'
    return (f'<div class="field-group"><label class="field-label" for="d">Due date <span class="optional">(optional)</span></label>'
            f'<div class="row"><div class="field date-field{inv}"><input id="d" type="date" name="due" value="{e(value)}"{d}></div>{rm}</div>{hint}'
            + (f'<p class="err" id="d-err">{icon("alert")}{e(err)}</p>' if err else '') + '</div>')


def save_row(busy=False, label="Save", busy_label="Saving…", cancel_href="list.html"):
    if busy:
        return (f'<div class="row"><button class="btn btn-primary" type="submit" aria-busy="true"><span class="spinner" aria-hidden="true"></span>{busy_label}</button>'
                f'<a class="btn btn-secondary" aria-disabled="true">Cancel</a></div>')
    return f'<div class="row"><button class="btn btn-primary" type="submit">{label}</button><a class="btn btn-secondary" href="{cancel_href}">Cancel</a></div>'


def back(list_name="Home", colour="lilac"):
    return f'<a class="back" href="list.html">{icon("back")}<i class="dot c-{colour}"></i>Back to {ua(list_name)}</a>'


def move_zone(kind="todo", delete_href=None):
    btns = (f'<button class="btn btn-secondary" type="button">{icon("up")}Move up</button><button class="btn btn-secondary" type="button">{icon("down")}Move down</button>'
            f'<button class="btn btn-secondary" type="button">{icon("top")}Move to top</button><button class="btn btn-secondary" type="button">{icon("bottom")}Move to bottom</button>')
    dl = (f'<a class="btn btn-danger-outline" href="{delete_href}">{icon("trash")}Delete list</a>' if delete_href
          else f'<button class="btn btn-danger-outline" type="submit" formaction="#delete">{icon("trash")}Delete todo</button>')
    note = ("Deletes it at once. There’s no undo." if kind == "todo" else "You’ll be asked to confirm. Its todos go with it.")
    return (f'<aside class="side"><h2 class="headline" style="margin-top:0">Position</h2><div class="move-grid">{btns}</div>'
            f'<div class="danger-zone"><h2 class="headline" style="margin-top:0">Delete</h2><p class="hint" style="margin:0 0 var(--spacing-3)">{note}</p>{dl}</div></aside>')


def yours_box(text):
    return (f'<div class="your-version"><p style="margin:0 0 var(--spacing-2)">Your change: <b dir="auto">{text}</b></p>'
            f'<button class="btn btn-sm btn-secondary" type="button">Put my change back</button>'
            f'<p class="hint" style="margin:var(--spacing-2) 0 0">This fills the form. Save to keep it.</p></div>')


def edit_page(title="Book a dentist appointment", date="2026-12-12", banner_html="", title_err=None, date_err=None, busy=False, yours=None, toast=""):
    yv = yours_box(f'{e(yours[0])}, due {e(yours[1])}') if yours else ''
    fields = title_field(title, title_err, "title-input") + date_field(date, date_err) + save_row(busy)
    dis = ' inert' if busy else ''
    return (f'<div class="page app static">{top()}{back()}<div class="title-row"><h1 class="title">Edit todo</h1></div>'
            f'<div class="edit-layout"><div>{toast}{banner_html}{yv}<form class="panel form-card c-lilac" style="padding:var(--spacing-5);margin-top:var(--spacing-3)" action="#" method="post"{dis}>{fields}</form></div>'
            f'{move_zone()}</div></div>')


def inline_edit(title="Book a dentist appointment", date="2026-12-12", msg=""):
    fields = (msg + f'<label class="sr-only" for="ie">Title</label><div class="field"><textarea id="ie" name="title" rows="1" dir="auto">{e(title)}</textarea></div>'
              f'<div class="row" style="margin-top:var(--spacing-3)"><div class="field date-field"><input type="date" name="due" value="{e(date)}" aria-label="Due date"></div>'
              f'<button class="text-btn" type="button">Remove date</button></div>'
              f'<div class="row"><button class="btn btn-primary" type="submit">Save</button><button class="btn btn-secondary" type="button">Cancel</button></div>')
    rows = (todo_list(HOME[:2]).replace('</ul>', '')
            + f'<li class="todo edit" aria-label="Editing {e(title)}"><form style="grid-column:1/-1" action="#" method="post">{fields}</form></li>'
            + todo_list(HOME[3:6]).replace('<ul class="todos">', ''))
    return list_screen(panel_html=f'<section class="panel" aria-label="Todos in Home">{rows}</section>')


def toast_ok(text):
    return f'<div class="toast" role="status">{icon("check")}<span>{text}</span></div>'


def after_save():
    return list_screen(rows_kw=dict(saved=2), add=addbar(toast=toast_ok("Saved")))


def build_edit():
    stale = banner("error", "<strong>This todo changed since you opened it.</strong> Its current values are in the form. Check them, then save again.")
    offline = banner("error", "<strong>Couldn’t save.</strong> Check your connection and try again. Your changes are still in the form.")
    bands = [
        state("Inline edit, with JavaScript (tap the title, or Edit in its menu; Enter saves, Esc cancels)", inline_edit(), interactive=True),
        state("Edit page, without JavaScript (the row’s “…” link; also holds position and delete)", edit_page()),
        state("Saving (slow network): fields locked, Save shows progress", edit_page(busy=True)),
        state("Couldn’t save (offline): message above the form, the changes kept", edit_page(title="Book a dentist appointment for Sam", banner_html=offline)),
        state("Saved: back on the list, the row in the list’s colour, “Saved” above the add bar", after_save()),
        state("After “Move up” without JavaScript: the page stays, and says where the todo is now",
              edit_page(toast=f'<div class="toast-row" style="justify-content:flex-start;margin-top:0">{toast_ok("Moved up. It’s now 2nd of 7.")}</div>')),
        state("After “Delete todo”: back on the list, “Todo deleted” above the add bar",
              list_screen(items=HOME[:2] + HOME[3:], add=addbar(toast=toast_ok("Todo deleted")))),
        state("Invalid title (empty)", edit_page(title="", title_err="Title must be 1–200 characters")),
        state("Invalid due date (the entered date is kept)", edit_page(date="1999-01-01", date_err="Enter a date between 2000 and 2100")),
        state("Stale: changed in another tab (current values in the form, the user’s own change kept above it)",
              edit_page(title="Book a dentist appointment for Sam", date="2026-12-14", banner_html=stale, yours=("Book a dentist appointment", "Sat 12 Dec"))),
        state("No due date (after “Remove date”; saved with Save)", edit_page(date="")),
        state("Title at the 200-character limit (the field grows; nothing is cut)", edit_page(title=LONG_TITLE)),
        state("Hebrew title (aligns right)", edit_page(title="להתקשר לסבתא ביום שישי ולשאול על ארוחת החג", date="")),
        state("Japanese title with emoji", edit_page(title="年末の大掃除🧹 窓とベランダを洗う", date="2026-12-27")),
        state("Inline edit with a long title", inline_edit(LONG_TITLE)),
        state("Inline save failed (offline): message in the row, the changes kept",
              inline_edit("Book a dentist appointment for Sam", msg=banner("error", "<strong>Couldn’t save.</strong> Check your connection and try again."))),
        state("Inline stale edit: current values in the fields, the user’s own change kept above them",
              inline_edit("Book a dentist appointment for Sam", "2026-12-14", msg=banner("error", "<strong>This todo changed since you opened it.</strong> Check the current values, then save again.") + yours_box("Book a dentist appointment, due Sat 12 Dec"))),
        state(T2, text2(edit_page())),
    ]
    return screen_page("Screen: edit todo", "\n".join(bands))


# ---------- rename / edit list ----------
def rename_page(value="Home", err=None, banner_html="", busy=False, yours=None):
    inv = ' invalid' if err else ''
    d = ' aria-invalid="true" aria-describedby="r-err"' if err else ''
    dis = ' inert' if busy else ''
    yv = yours_box(e(yours)) if yours else ''
    return (f'<div class="page app static">{top()}{back()}<div class="title-row"><h1 class="title">Edit list</h1></div>'
            f'<div class="edit-layout"><div>{banner_html}{yv}<form class="panel form-card c-lilac" style="padding:var(--spacing-5);margin-top:var(--spacing-3)" action="#" method="post"{dis}><div class="field-group"><label class="field-label" for="n">List name</label>'
            f'<div class="field{inv}"><textarea id="n" name="name" rows="1" dir="auto" class="title-input"{d}>{e(value)}</textarea></div>'
            + (f'<p class="err" id="r-err">{icon("alert")}{e(err)}</p>' if err else '') + '</div>'
            + save_row(busy) + f'</form></div>{move_zone("list", "confirm.html")}</div></div>')


def inline_rename(value="Home", msg=""):
    th = (f'<h1 class="sr-only">Rename list</h1><form class="inline-rename" action="#" method="post">{msg}<label class="field-label" for="ir">List name</label>'
          f'<div class="field"><textarea id="ir" name="name" rows="1" dir="auto" class="title-input">{e(value)}</textarea></div>'
          f'<div class="row"><button class="btn btn-primary" type="submit">Save</button><button class="btn btn-secondary" type="button">Cancel</button></div></form>')
    head = (f'<div class="list-head c-lilac" data-list-head>{th}'
            f'<div class="bulk"><button class="btn btn-sm btn-secondary" type="button">{icon("check")}Mark all done</button>'
            f'<button class="btn btn-sm btn-secondary danger-text" type="button">{icon("trash")}Clear completed</button></div></div>')
    return list_screen(head=head)


def build_rename():
    stale = banner("error", "<strong>This list changed since you opened it.</strong> Its current name is in the field. Your new name is kept below.")
    offline = banner("error", "<strong>Couldn’t save.</strong> Check your connection and try again. Your new name is still in the field.")
    bands = [
        state("Inline rename, with JavaScript (Rename in the list’s menu; Enter saves, Esc cancels)", inline_rename(), interactive=True),
        state("Edit list page, without JavaScript (the list’s “…” link; also holds position and delete)", rename_page()),
        state("Saving (slow network)", rename_page("Home & garden", busy=True)),
        state("Couldn’t save (offline)", rename_page("Home & garden", banner_html=offline)),
        state("Renamed: the header shows the new name, “Renamed” above the add bar",
              list_screen(title="Home & garden", nav_lists=[("Home & garden", "lilac")] + LISTS[1:] + [("Garden", "mint")], add=addbar(toast=toast_ok("Renamed")))),
        state("Invalid name", rename_page("", "List name must be 1–100 characters")),
        state("Stale: renamed in another tab (its current name in the field, the user’s own name kept above it)",
              rename_page("House", banner_html=stale, yours="Home & garden")),
        state("Japanese name with emoji", rename_page("買い物 🛒 週末")),
        state("Inline rename at the 100-character limit (the field wraps)", inline_rename(LONG_LIST)),
        state("Inline rename failed (offline): the new name kept",
              inline_rename("Home & garden", msg=banner("error", "<strong>Couldn’t save.</strong> Check your connection and try again."))),
        state("Inline stale rename: its current name in the field, the user’s own name kept above it",
              inline_rename("House", msg=banner("error", "<strong>This list changed since you opened it.</strong> Its current name is in the field.") + yours_box("Home &amp; garden"))),
        state("Edit list page at the 100-character limit", rename_page(LONG_LIST)),
        state(T2, text2(rename_page())),
    ]
    return screen_page("Screen: edit list", "\n".join(bands))


# ---------- confirmations ----------
EMPTY_PANEL = '<div class="empty"><h2>Nothing here yet</h2><p>Add your first todo below.</p></div>'


def over_list(dlg, items=HOME, title="Home", colour="lilac"):
    kw = dict(panel_html=EMPTY_PANEL) if not items else {}
    return list_screen(title=title, colour=colour, items=items, overlay=scrim(dlg), **kw)


def confirm_page(h1, q, p, action, busy=False, err=None):
    errh = banner("error", err) if err else ''
    btn = (f'<button class="btn btn-danger" type="submit" aria-busy="true"><span class="spinner" aria-hidden="true"></span>{e(busy)}</button>' if busy
           else f'<button class="btn btn-danger" type="submit">{e(action)}</button>')
    return (f'<div class="page app static">{top()}{back()}<div class="title-row"><h1 class="title">{h1}</h1></div>'
            f'<form class="panel form-card c-lilac" style="padding:var(--spacing-5)" action="#" method="post">{errh}<h2 class="confirm-q">{q}</h2>'
            f'<p style="margin:0 0 var(--spacing-5)">{p}</p><div class="row"><a class="btn btn-secondary" href="list.html">Cancel</a>{btn}</div></form></div>')


def build_confirm():
    nm = f'“{e(LONG_LIST)}”'
    clr = ("Remove 2 completed todos from “Home”?", "They’re deleted for good.", "Remove 2 todos")
    bands = [
        state("Delete list, with JavaScript (Base UI Alert Dialog over the list; focus starts on Cancel)",
              over_list(dialog("Delete “Home” and its 7 todos?", "This can’t be undone.", "Delete list", focus=True)), interactive=True),
        state("Delete list with no todos", over_list(dialog("Delete “Errands”?", "It has no todos. This can’t be undone.", "Delete list"), items=[], title="Errands", colour="peach")),
        state("Delete list with a 100-character name", over_list(dialog(f"Delete {nm} and its 12 todos?", "This can’t be undone.", "Delete list"))),
        state("Delete list with a Japanese name", over_list(dialog("Delete “買い物 🛒 週末” and its 9 todos?", "This can’t be undone.", "Delete list"), title="買い物 🛒 週末", colour="mint")),
        state("Deleting (slow network)", over_list(dialog("Delete “Home” and its 7 todos?", "This can’t be undone.", "Delete list", busy="Deleting…"))),
        state("Delete failed (offline): nothing was deleted", over_list(dialog("Delete “Home” and its 7 todos?", "This can’t be undone.", "Delete list",
              err="<strong>Couldn’t delete the list.</strong> Nothing was deleted. Try again."))),
        state("After “Delete list”: on Your lists, “Home” deleted", overview(LISTS[1:], above=f'<div class="toast-row">{toast_ok("“Home” deleted")}</div>')),
        state("Clear completed, with JavaScript", over_list(dialog(*clr))),
        state("Clear completed, one todo", over_list(dialog("Remove 1 completed todo from “Home”?", "It’s deleted for good.", "Remove 1 todo"))),
        state("Clearing (slow network)", over_list(dialog(*clr, busy="Removing…"))),
        state("Clear failed (offline): nothing was removed", over_list(dialog(*clr, err="<strong>Couldn’t remove the todos.</strong> Nothing was changed. Try again."))),
        state("Delete list, without JavaScript (confirmation page)", confirm_page("Delete list", "Delete “Home” and its 7 todos?", "This can’t be undone.", "Delete list")),
        state("Clear completed, without JavaScript (confirmation page)", confirm_page("Clear completed", *clr)),
        state("Delete list with no todos, without JavaScript", confirm_page("Delete list", "Delete “Errands”?", "It has no todos. This can’t be undone.", "Delete list")),
        state("Delete failed, without JavaScript", confirm_page("Delete list", "Delete “Home” and its 7 todos?", "This can’t be undone.", "Delete list", err="<strong>Couldn’t delete the list.</strong> Nothing was deleted. Try again.")),
        state("Clear failed, without JavaScript", confirm_page("Clear completed", *clr, err="<strong>Couldn’t remove the todos.</strong> Nothing was changed. Try again.")),
        state(T2, text2(over_list(dialog("Delete “Home” and its 7 todos?", "This can’t be undone.", "Delete list")))),
    ]
    return screen_page("Screen: confirmations", "\n".join(bands))


# ---------- not found / error ----------
def simple(title, text, link, colour):
    return (f'<div class="page app static">{top()}<div class="title-row"><h1 class="title balance">{title}</h1></div>'
            f'<div class="note-card c-{colour}"><p>{text}</p></div><a class="btn btn-primary" href="lists.html">{link}</a></div>')


NF = ("Not found", "This list or todo doesn’t exist. It may have been deleted.", "Back to your lists", "sky")
ER = ("Something went wrong on our side", "Your last change may not have been saved. Go back and try again.", "Back to your lists", "warn")


def build_not_found():
    return screen_page("Screen: not found", "\n".join([
        state("Not found (404): a list or todo that isn’t yours or no longer exists", simple(*NF), interactive=True),
        state(T2, text2(simple(*NF))),
    ]))


def build_error():
    return screen_page("Screen: error", "\n".join([
        state("Unexpected server error (heading, text and link fixed by AC-073; “Go back” means the browser’s back)", simple(*ER), interactive=True),
        state(T2, text2(simple(*ER))),
    ]))


# ---------- Keycloak theme ----------
def auth_field(label, typ, name, value="", err=None, auto="", hint=None, focus=False, extra=""):
    inv = ' invalid' if err else ''
    desc = []
    if hint and not err:
        desc.append(f"{name}-hint")
    if err:
        desc.append(f"{name}-err")
    d = (f' aria-describedby="{" ".join(desc)}"' if desc else '') + (' aria-invalid="true"' if err else '')
    a = f' autocomplete="{auto}"' if auto else ''
    show = (f'<button class="text-btn pw-toggle" type="button" aria-pressed="false" aria-label="Show password">Show</button>' if typ == "password" else '')
    fc = ' is-focus' if focus else ''
    da = ' dir="auto"' if typ in ("text", "email") else ''
    return (f'<div class="field-group"><label class="field-label" for="{name}">{label}</label><div class="field{inv}{fc}"><input id="{name}" name="{name}" type="{typ}" value="{e(value)}"{a}{d}{da}{extra}>{show}</div>'
            + (f'<p class="hint" id="{name}-hint">{hint}</p>' if hint and not err else '')
            + (f'<p class="err" id="{name}-err">{icon("alert")}{e(err)}</p>' if err else '') + '</div>')


def auth_shell(title, form, foot, colour="lilac", intro_colour="peach"):
    return (f'<main class="auth"><div class="intro c-{intro_colour}"><div class="wordmark">Todo</div><h1 class="title">{title}</h1></div>'
            f'<div><form class="panel c-{colour}" action="lists.html" method="get">{form}</form><p class="switch">{foot}</p></div></main>')


def sign_in(email="", remember=False, banner_html="", busy=False, pw_focus=False):
    rem = ' checked' if remember else ''
    btn = ('<button class="btn btn-primary" type="submit" aria-busy="true"><span class="spinner" aria-hidden="true"></span>Signing in…</button>' if busy
           else '<button class="btn btn-primary" type="submit">Sign in</button>')
    form = (f'{banner_html}{auth_field("Email", "email", "username", email, auto="username", extra=" required")}'
            f'{auth_field("Password", "password", "password", "••••••••••" if busy else "", auto="current-password", focus=pw_focus, extra=" required")}'
            f'<label class="checkline"><input type="checkbox" name="rememberMe" aria-describedby="rem-hint"{rem}>Remember me</label><p class="hint rem-hint" id="rem-hint">Stay signed in on this device for 30 days.</p>{btn}')
    return auth_shell("Sign in", form, 'New here? <a href="register.html">Register</a>')


def register(vals=None, errs=None, banner_html="", busy=False):
    vals = vals or {}
    errs = errs or {}
    btn = ('<button class="btn btn-primary" type="submit" aria-busy="true"><span class="spinner" aria-hidden="true"></span>Creating account…</button>' if busy
           else '<button class="btn btn-primary" type="submit">Register</button>')
    form = (banner_html
            + auth_field("Email", "email", "email", vals.get("email", ""), errs.get("email"), "email", extra=" required")
            + auth_field("Name", "text", "firstName", vals.get("name", ""), errs.get("name"), "name", extra=" required maxlength=\"255\"")
            + auth_field("Password", "password", "password", "••••••••••" if busy else "", errs.get("password"), "new-password", hint="At least 8 characters", extra=" required minlength=\"8\"")
            + auth_field("Confirm password", "password", "password-confirm", "••••••••••" if busy else "", errs.get("confirm"), "new-password", extra=" required")
            + btn)
    return auth_shell("Register", form, 'Already have an account? <a href="sign-in.html">Sign in</a>', colour="lilac", intro_colour="peach")


def build_sign_in():
    wrong = banner("error", "<strong>That email and password don’t match.</strong> Check them and try again.")
    expired = banner("info", "Your session ended. Sign in again to continue.")
    bands = [
        state("Sign in (clickable; Keycloak theme; no “Forgot password?”, AC-009a)", sign_in(), interactive=True, sid="default"),
        state("Remember me ticked (30-day session, AC-007)", sign_in("noor@example.com", True)),
        state("Signing in (slow network)", sign_in("noor@example.com", True, busy=True)),
        state("Wrong email or password (the email and Remember me are kept)", sign_in("noor@example.com", True, banner_html=wrong)),
        state("After the session expired, or from “Sign in instead” on Register: email pre-filled, focus in Password (AC-006)", sign_in("noor@example.com", banner_html=expired, pw_focus=True)),
        state("Long email", sign_in("noor.de.vries-van-den-berg.household.admin@example-family-mail.com")),
        state(T2, text2(sign_in("noor@example.com"))),
    ]
    return screen_page("Screen: sign in (Keycloak theme)", "\n".join(bands))


def build_register():
    bands = [
        state("Register (Keycloak theme, AC-009)", register(), interactive=True),
        state("Field errors (Email and Name kept; browsers also check these before sending)", register({"email": "noor@example", "name": "Noor de Vries"},
              {"email": "Enter a valid email address", "password": "Password must be at least 8 characters", "confirm": "Passwords don’t match"})),
        state("Name left empty (AC-009)", register({"email": "noor@example.com", "name": ""}, {"name": "Enter your name"})),
        state("Email already registered (AC-009; accepted pilot exception). “Sign in instead” opens sign-in with this email filled in",
              register({"email": "noor@example.com", "name": "Noor de Vries"},
              banner_html=banner("error", "<strong>An account with this email already exists.</strong> <a href=\"sign-in.html\">Sign in instead</a>"))),
        state("Creating account (slow network)", register({"email": "noor@example.com", "name": "Noor de Vries"}, busy=True)),
        state("Long email and a Hebrew name", register({"email": "noor.de.vries-van-den-berg.household.admin@example-family-mail.com", "name": "נועה דה פריס"})),
        state(T2, text2(register({"email": "noor@example.com", "name": "Noor de Vries"}))),
    ]
    return screen_page("Screen: register (Keycloak theme)", "\n".join(bands))


# ---------- components ----------
MOTION_JS = r"""
(() => {
  const list = document.querySelector('[data-demo-list] ul');
  if (!list) return;
  list.addEventListener('change', ev => { const li = ev.target.closest('.todo'); if (li) li.classList.toggle('is-done', ev.target.checked); });
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('[data-demo-move]').forEach(b => b.addEventListener('click', () => {
    const rows = [...list.children];
    const row = rows.find(r => r.textContent.includes('Water the plants'));
    const to = rows.indexOf(row) + Number(b.dataset.demoMove);
    if (to < 0 || to >= rows.length) return;
    const first = new Map(rows.map(r => [r, r.getBoundingClientRect().top]));
    if (Number(b.dataset.demoMove) < 0) list.insertBefore(row, rows[to]); else list.insertBefore(row, rows[to].nextSibling);
    rows.forEach(r => r.classList.remove('is-saved'));
    row.classList.add('is-saved');
    if (still.matches) return;
    rows.forEach(r => {
      const dy = first.get(r) - r.getBoundingClientRect().top;
      if (!dy) return;
      r.classList.remove('is-sliding'); r.style.transform = `translateY(${dy}px)`;
      requestAnimationFrame(() => requestAnimationFrame(() => { r.classList.add('is-sliding'); r.style.transform = ''; }));
      r.addEventListener('transitionend', () => r.classList.remove('is-sliding'), { once: true });
    });
  }));
  const dlg = document.querySelector('[data-demo-dlg]');
  document.querySelector('[data-demo-dialog]').addEventListener('click', () => dlg.showModal());
})();
"""


def build_components():
    def sec(title, base, body):
        return f'<h2 class="headline">{title}</h2><p class="hint" style="margin:calc(var(--spacing-2) * -1) 0 var(--spacing-3)">Builds on: {base}</p>{body}'
    parts = [
        sec("Buttons", "native &lt;button&gt; / &lt;a&gt;",
            '<div class="row">'
            '<button class="btn btn-primary" type="button">Add</button><button class="btn btn-primary is-hover" type="button">Hover</button>'
            '<button class="btn btn-primary is-focus" type="button">Focus</button><button class="btn btn-primary" type="button" disabled>Disabled</button>'
            '<button class="btn btn-primary" type="button" aria-busy="true"><span class="spinner" aria-hidden="true"></span>Saving…</button></div>'
            '<div class="row" style="margin-top:var(--spacing-3)"><button class="btn btn-secondary" type="button">Cancel</button><button class="btn btn-secondary is-hover" type="button">Hover</button>'
            '<button class="btn btn-secondary is-focus" type="button">Focus</button>'
            f'<button class="btn btn-danger-outline" type="button">{icon("trash")}Delete todo</button><button class="btn btn-danger-outline is-hover" type="button">Hover</button>'
            '<button class="btn btn-danger" type="button">Delete list</button><button class="btn btn-danger is-focus" type="button">Focus</button></div>'
            '<p class="hint">Filled red only for the confirming button in a dialog; elsewhere delete is outlined.</p>'
            '<div class="row" style="margin-top:var(--spacing-3)">'
            f'<button class="btn btn-sm btn-secondary" type="button">{icon("check")}Mark all done</button><button class="btn btn-sm btn-secondary danger-text" type="button">{icon("trash")}Clear completed</button>'
            f'<button class="square" type="button" aria-label="New list">{icon("plus")}</button><button class="square is-hover" type="button" aria-label="New list, hover">{icon("plus")}</button>'
            f'<button class="square is-focus" type="button" aria-label="New list, focus">{icon("plus")}</button>'
            '<button class="text-btn" type="button">Remove date</button><button class="text-btn is-hover" type="button">Hover</button>'
            f'<button class="icon-btn" type="button" aria-label="Actions">{icon("more")}</button><button class="icon-btn is-focus" type="button" aria-label="Actions, focus">{icon("more")}</button></div>'),
        sec("Fields", "Base UI Field + native &lt;input&gt; / &lt;textarea&gt;; dates use native &lt;input type=date&gt;",
            '<div class="field-group"><label class="field-label" for="c1">List name</label><div class="field"><input id="c1" placeholder="List name"></div></div>'
            '<div class="field-group"><label class="field-label" for="c2">Focus</label><div class="field is-focus"><input id="c2" value="Groceries"></div></div>'
            f'<div class="field-group"><label class="field-label" for="c3">Error</label><div class="field invalid"><input id="c3" aria-invalid="true" aria-describedby="c3e"></div><p class="err" id="c3e">{icon("alert")}List name must be 1–100 characters</p></div>'
            '<div class="field-group"><label class="field-label" for="c4">Disabled</label><div class="field disabled"><input id="c4" value="Read only" disabled></div></div>'
            '<div class="field-group"><label class="field-label" for="c5">Due date <span class="optional">(optional)</span></label><div class="field" style="max-width:13rem"><input id="c5" type="date" value="2026-12-12"></div></div>'
            '<div class="field-group"><label class="field-label" for="c6">Password</label><div class="field"><input id="c6" type="password" value="hunter22hunter"><button class="text-btn pw-toggle" type="button" aria-pressed="false" aria-label="Show password">Show</button></div><p class="hint">At least 8 characters</p></div>'),
        sec("List navigation", "native &lt;a&gt; links in a &lt;nav&gt;: chips under 1024 px, a rail from 1024 px",
            '<nav class="chips" aria-label="Lists, example" style="margin:0;padding-left:0">'
            f'<a class="chip" href="#">{icon("grid")}<span>All lists</span></a><a class="chip" href="#" aria-current="page"><span>Home</span></a>'
            '<a class="chip is-hover" href="#"><span>Hover</span></a><a class="chip is-focus" href="#"><span>Focus</span></a>'
            '<a class="chip" href="#"><span>Presents to buy before the family dinner on the 24th</span></a></nav>'
            '<div class="rail-demo">' + rail("Home") + '</div>'),
        sec("List header", "native; the list’s own colour (AC-027)", list_head()),
        sec("List cards", "native &lt;a&gt;; colour from the list ID (AC-027)",
            '<ul class="cards">' + card("Home", "lilac") + card("Groceries", "mint") + card("Work", "sky") + card("Errands", "peach") + '</ul>'
            '<ul class="cards" style="padding-top:0">' + card("Hover (straightens)", "lilac", cls="is-hover") + card("Focus (straightens)", "mint", cls="is-focus")
            + card("Dragging", "sky", cls="is-dragging") + '<li class="drop-slot" aria-hidden="true"></li></ul>'),
        sec("Todo rows", "native checkbox; a drag handle (pointer); actions open a Base UI Menu",
            '<div class="panel" style="position:relative">' + todo_list([HOME[3], HOME[1], HOME[0], HOME[2], HOME[6]], row_err=(0, "Not saved. Check your connection.")) + '</div>'),
        sec("Actions menu", "Base UI Menu, anchored to the row’s “…”",
            f'<ul class="menu" role="menu" aria-label="Example actions"><li role="menuitem">{icon("edit")}Edit</li><hr><li role="menuitem" class="is-hover">{icon("up")}Move up (hover)</li>'
            f'<li role="menuitem">{icon("down")}Move down</li><li role="menuitem" aria-disabled="true">{icon("top")}Move to top (disabled at the top)</li><li role="menuitem">{icon("bottom")}Move to bottom</li><hr>'
            f'<li role="menuitem" class="danger">{icon("trash")}Delete</li></ul>'),
        sec("Confirmation dialog", "Base UI Alert Dialog over a black 40% scrim (no JS: a confirmation page)",
            '<div style="position:relative">' + list_screen(items=HOME[:3], overlay=scrim(dialog("Delete “Home” and its 7 todos?", "This can’t be undone.", "Delete list"))) + '</div>'),
        sec("Toasts", "Base UI Toast; sits just above the add bar",
            f'<div class="row"><div class="toast" role="status">{icon("check")}<span>Saved</span></div>'
            f'<div class="toast error" role="status">{icon("alert")}<span>Couldn’t mark the todos done. Nothing was changed.</span><button class="text-btn" type="button">{icon("retry")}Retry</button></div></div>'),
        sec("Banners", "native &lt;div role=alert / status&gt;",
            banner("error", "<strong>You can have at most 100 lists.</strong> Delete one to add another.")
            + banner("info", "Your session ended. Sign in again to continue.")),
        sec("Badge", "native &lt;span&gt;", '<span class="badge">Overdue</span>'),
        sec("Empty state", "native",
            '<div class="empty"><h3>Start your first list</h3><p>Give it a name, like Groceries or Work.</p>' + new_list_form() + '</div>'),
        sec("Loading", "native", '<div class="panel" style="padding:var(--spacing-4)"><div class="skel" style="width:70%;margin-bottom:var(--spacing-3)"></div><div class="skel" style="width:45%"></div></div>'),
        sec("Motion", "CSS transitions on motion tokens; Base UI Dialog’s data-starting-style / data-ending-style in the app; the reorder slide is FLIP over the drag library’s drop (chosen in /design)",
            '<p class="hint">Tick the rows, move “Water the plants”, or open the dialog. With reduced motion, the same state changes happen without movement.</p>'
            '<div class="row" style="margin-bottom:var(--spacing-3)"><button class="btn btn-sm btn-secondary" type="button" data-demo-move="-1">' + icon("up") + 'Move up</button>'
            '<button class="btn btn-sm btn-secondary" type="button" data-demo-move="1">' + icon("down") + 'Move down</button>'
            '<button class="btn btn-sm btn-secondary" type="button" data-demo-dialog>Open the dialog</button></div>'
            '<section class="panel" aria-label="Motion demo todos" data-demo-list>' + todo_list(HOME[2:6], actions=False) + '</section>'
            + dialog("Remove 2 completed todos from “Home”?", "They’re deleted for good.", "Remove 2 todos", as_form=True).replace('<dialog class="dialog" aria-labelledby="c-h"', '<dialog class="dialog" data-demo-dlg aria-labelledby="demo-h"', 1).replace('<h2 id="c-h">', '<h2 id="demo-h">', 1)),
        sec("Checkbox (Keycloak “Remember me”)", "native checkbox",
            '<label class="checkline"><input type="checkbox">Remember me</label><label class="checkline"><input type="checkbox" checked>Remember me (ticked)</label><p class="hint">Stay signed in on this device for 30 days.</p>'),
    ]
    body = ('<main class="page" style="padding-bottom:var(--spacing-16)"><div class="title-row"><h1 class="title">Components</h1></div>'
            '<p class="hint" style="font-size:var(--text-base);margin:0 0 var(--spacing-6)">Direction D, tokens from tokens.css. Each component in default, hover, focus, disabled and error where it has them.</p>'
            + "".join(parts) + '</main>')
    return page("Todo components", body, "", script=MOTION_JS)


def write(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


os.makedirs(SCREENS, exist_ok=True)
write(os.path.join(UI, "components.html"), build_components())
for name, fn in [("lists", build_overview), ("list", build_list), ("edit-todo", build_edit), ("rename-list", build_rename),
                 ("confirm", build_confirm), ("not-found", build_not_found), ("error", build_error),
                 ("sign-in", build_sign_in), ("register", build_register)]:
    _BAND[0] = 0
    write(os.path.join(SCREENS, f"{name}.html"), fn())
print("ok")
