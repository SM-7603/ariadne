"""Ariadne test suite. Run from the repo root:  python3 tests/run_tests.py
Needs Python 3 with Playwright and a Chromium build. Works offline (web fonts fall back).
Prints one PASS/FAIL line per check and ends with ALL GOOD when everything passes."""
import asyncio, pathlib, re, sys, unicodedata
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
EDITIONS = {
    "agent-lexicon": ROOT / "editions/agent-lexicon/index.html",
    "middle-earth": ROOT / "editions/middle-earth/index.html",
    "wandlight": ROOT / "editions/wandlight/index.html",
}
fails = 0
count = 0

def check(name, ok, detail=""):
    global fails, count
    count += 1
    if not ok:
        fails += 1
    print(("PASS " if ok else "FAIL ") + name + ("" if ok or not detail else f"  ({detail})"))

def slug(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("'", "").replace("’", "")
    return re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", s.lower()))

def parse(html):
    raw = html[html.index("const RAW=["):html.index("/* ---------- build graph")]
    rows = re.findall(r'^\["((?:[^"\\]|\\.)*)",(\d),(.*)\],?$', raw, re.M)
    names = [r[0] for r in rows]
    links = []
    for r in rows:
        cols = re.findall(r'"((?:[^"\\]|\\.)*)"', r[2])
        links.append(([x.split("@")[0] for x in cols[-1].split()], re.findall(r"\[\[([a-z0-9-]+)", r[2])))
    return names, links

def data_checks(ed, html):
    names, links = parse(html)
    ids = [slug(n) for n in names]
    check(f"{ed}: parsed entries", len(names) > 40, str(len(names)))
    check(f"{ed}: ids are unique", len(set(ids)) == len(ids))
    missing = sorted({x for l, inl in links for x in l + inl if x not in ids})
    check(f"{ed}: every link and [[ref]] resolves", not missing, ", ".join(missing))
    deg = {i: set() for i in ids}
    for me, (l, inl) in zip(ids, links):
        for x in l + inl:
            if x in deg and x != me:
                deg[me].add(x); deg[x].add(me)
    lonely = [i for i, s in deg.items() if not s]
    check(f"{ed}: no entry is unconnected", not lonely, ", ".join(lonely))
    check(f"{ed}: has a claude:search meta", 'name="claude:search"' in html)
    return names, ids

def book_checks(ed, html):
    """Wandlight only: every entry carries a book, and nothing points ahead of the book it is shown in."""
    raw = html[html.index("const RAW=["):html.index("/* ---------- build graph")]
    rows = re.findall(r'^\["((?:[^"\\]|\\.)*)",\d,(\d),(.*)\],?$', raw, re.M)
    book = {slug(n): int(b) for n, b, _ in rows}
    early = []
    for n, b, rest in rows:
        short, full, notes, *others = re.findall(r'"((?:[^"\\]|\\.)*)"', rest)
        early += [f"{n} > {x}" for x in re.findall(r"\[\[([a-z0-9-]+)", full) if book.get(x, 9) > int(b)]
        last = int(b)
        for note in filter(None, notes.split(" | ")):
            at = int(note[0])
            if not (note[1:3] == ": " and last < at <= 7): early.append(f"{n}: note order {note[:12]}")
            last = at
            early += [f"{n} ({at}) > {x}" for x in re.findall(r"\[\[([a-z0-9-]+)", note) if book.get(x, 9) > at]
        if any("[[" in o for o in [short] + others[:3]): early.append(f"{n}: a [[link]] outside the text")
    ok = len(book) == len(rows) and set(book.values()) == set(range(1, 8))
    check(f"{ed}: every entry has a book, and nothing links ahead of it", ok and not early, "; ".join(early[:5]))
    return book

async def shelf_checks(pg, ed, book, names, ids):
    shown = "+document.getElementById('sT').textContent"
    lit = "document.querySelectorAll('#sky .w.on').length"
    pal = "document.documentElement.dataset.pal"
    is_open = "document.body.classList.contains('open')"
    await pg.keyboard.press("Escape"); await pg.evaluate("document.activeElement.blur()")
    bad = []
    for n in range(1, 8):
        await pg.keyboard.press(str(n)); await pg.wait_for_timeout(30)
        want = [i for i in ids if book[i] <= n]
        if await pg.evaluate(shown) != len(want): bad.append(f"count at {n}")
        for i in want[::3]:
            await pg.evaluate(f"location.hash='{i}'"); await pg.wait_for_timeout(12)
            ahead = await pg.evaluate("[...document.querySelectorAll('#pin [data-id]')].map(e=>e.dataset.id)")
            bad += [f"{n}: {i} > {x}" for x in ahead if book[x] > n]
    check(f"{ed}: each shelf setting shows its own books and no later ones", not bad, "; ".join(bad[:5]))
    await pg.keyboard.press("1"); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(60)
    late = next(i for i in ids if book[i] == 7)
    await pg.evaluate(f"location.hash='{late}'"); await pg.wait_for_timeout(60)
    refused = not await pg.evaluate(is_open) and "book 7" in await pg.inner_text("#toast")
    check(f"{ed}: a link to a later entry says which book it waits in", refused)
    n = int((await pg.inner_text("#seen")).split("/")[0])
    check(f"{ed}: one castle window is lit per entry read", n > 0 and await pg.evaluate(lit) == n, str(n))
    async def say(word):
        await pg.keyboard.press("/"); await pg.keyboard.type(word); await pg.wait_for_timeout(200)
    await pg.keyboard.press("7"); await say("lumos")
    light = await pg.evaluate(pal) == "snow" and await pg.inner_text("#pt") == "Lumos"
    await say("nox")
    check(f"{ed}: lumos brings light, nox takes it away", light and await pg.evaluate(pal) == "midnight" and not await pg.evaluate(is_open))
    await say("alohomora")
    check(f"{ed}: alohomora opens the locked door", await pg.inner_text("#pt") == "Fluffy")
    await pg.keyboard.press("Escape")
    box = await pg.evaluate("(()=>{const a=document.getElementById('shelf').getBoundingClientRect(),b=document.getElementById('leg').getBoundingClientRect();return a.height>40&&a.top>=b.bottom-1&&a.bottom<=innerHeight})()")
    check(f"{ed}: the shelf sits clear of the legend", box)

async def page_checks(b, ed, path, names, ids, book=None):
    pg = await b.new_page(viewport={"width": 1400, "height": 860})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    url = path.as_uri()
    await pg.goto(url + "#" + ids[0])
    check(f"{ed}: a deep link skips the title", await pg.locator("#intro").count() == 0)
    await pg.wait_for_timeout(1200)
    check(f"{ed}: deep link opens the entry", (await pg.inner_text("#pt")) == names[0])
    bad = []
    for n, i in zip(names, ids):
        await pg.evaluate(f"location.hash='{i}'")
        await pg.wait_for_timeout(15)
        if (await pg.inner_text("#pt")) != n:
            bad.append(i)
    check(f"{ed}: every entry opens by hash ({len(ids)})", not bad, ", ".join(bad[:5]))
    await pg.evaluate(f"location.hash='{ids[0]}'"); await pg.wait_for_timeout(50)
    await pg.keyboard.press("ArrowRight")
    leaving = await pg.locator("#panel .ghost").count()
    await pg.wait_for_timeout(350)
    check(f"{ed}: the old entry steps aside, then is cleared away", leaving == 1 and await pg.locator("#panel .ghost").count() == 0)
    check(f"{ed}: right arrow goes to the next entry", (await pg.inner_text("#pt")) == names[1])
    await pg.keyboard.press("ArrowLeft"); await pg.wait_for_timeout(50)
    check(f"{ed}: left arrow goes back", (await pg.inner_text("#pt")) == names[0])
    await pg.click("#pin .chips button"); await pg.wait_for_timeout(50)
    check(f"{ed}: a connection chip opens another entry", (await pg.inner_text("#pt")) != names[0])
    covered = await pg.evaluate("""()=>['#palB','#sndB'].every(s=>{const b=document.querySelector(s).getBoundingClientRect();const el=document.elementFromPoint(b.x+b.width/2,b.y+b.height/2);return el&&el.closest(s)})""")
    check(f"{ed}: bottom-right buttons stay clickable with the panel open", covered)
    await pg.keyboard.press("Escape"); await pg.wait_for_timeout(100)
    check(f"{ed}: Esc closes the panel", not await pg.evaluate("document.body.classList.contains('open')"))
    await pg.keyboard.press("/"); await pg.keyboard.type(names[3][:4])
    await pg.wait_for_timeout(100)
    items = await pg.locator("#res li[data-id]").count()
    check(f"{ed}: search lists matches", items >= 1, str(items))
    await pg.keyboard.press("Enter"); await pg.wait_for_timeout(100)
    check(f"{ed}: Enter opens the top match", await pg.evaluate("document.body.classList.contains('open')"))
    await pg.keyboard.press("Escape")
    await pg.fill("#q", ""); await pg.dispatch_event("#q", "input")
    seen = await pg.inner_text("#seen")
    check(f"{ed}: explored counter counts visits", seen.split("/")[0].strip() not in ("", "0"), seen)
    await pg.click("#leg button[data-c='2']"); await pg.wait_for_timeout(50)
    check(f"{ed}: family filter updates the count", "·" in await pg.inner_text("#cnt"))
    await pg.click("#leg button[data-c='2']")
    await pg.click("#infoB"); await pg.wait_for_timeout(100)
    check(f"{ed}: About opens", await pg.evaluate("document.getElementById('about').classList.contains('on')"))
    await pg.click("#rstB"); await pg.wait_for_timeout(50)
    armed = (await pg.inner_text("#rstB")).startswith("Tap again")
    still = (await pg.inner_text("#seen")).split("/")[0].strip() != "0"
    check(f"{ed}: reset asks for a second tap first", armed and still)
    await pg.click("#rstB"); await pg.wait_for_timeout(50)
    check(f"{ed}: second tap resets progress", (await pg.inner_text("#seen")).split("/")[0].strip() == "0")
    await pg.keyboard.press("Escape")
    if ed == "middle-earth":
        await pg.keyboard.press("/"); await pg.keyboard.type("mellon"); await pg.wait_for_timeout(150)
        check(f"{ed}: the password opens Moria", (await pg.inner_text("#pt")) == "Moria")
        await pg.keyboard.press("Escape")
        for _ in range(3):
            await pg.click("#palB"); await pg.wait_for_timeout(60)
        check(f"{ed}: palette cycles to Mordor", (await pg.evaluate("document.documentElement.dataset.pal")) == "mordor")
    if ed == "wandlight":
        await shelf_checks(pg, ed, book, names, ids)
    # the menu: right click on empty space, then on the open entry with the keyboard
    menu_on = "document.getElementById('menu').classList.contains('on')"
    await pg.mouse.click(1380, 430, button="right"); await pg.wait_for_timeout(250)
    box = await pg.evaluate("(()=>{const b=document.getElementById('menu').getBoundingClientRect();return b.left>=0&&b.top>=0&&b.right<=innerWidth&&b.bottom<=innerHeight})()")
    check(f"{ed}: right click offers search and colours, inside the screen", await pg.evaluate(menu_on) and box and await pg.locator("#menu [data-pal-to]").count() >= 3)
    await pg.keyboard.press("Escape")
    check(f"{ed}: Escape closes the menu", not await pg.evaluate(menu_on))
    await pg.evaluate(f"location.hash='{ids[0]}'"); await pg.wait_for_timeout(300)
    await pg.keyboard.press("m"); await pg.keyboard.press("ArrowDown")
    act = await pg.evaluate("document.activeElement.dataset.act")
    check(f"{ed}: the menu works by keyboard and leaves the entry alone", act == "link" and (await pg.inner_text("#pt")) == names[0], str(act))
    await pg.keyboard.press("Escape"); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(100)
    ink = "getComputedStyle(document.documentElement).getPropertyValue('--bg')"
    before = await pg.evaluate(ink)
    await pg.click("#palB"); await pg.wait_for_timeout(250); half = await pg.evaluate(ink)
    await pg.wait_for_timeout(900); after = await pg.evaluate(ink)
    check(f"{ed}: paper colour fades instead of snapping", len({before, half, after}) == 3, f"{before} > {half} > {after}")
    check(f"{ed}: no script errors (desktop)", not errs, "; ".join(errs))
    await pg.close()
    m = await b.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    merrs = []
    m.on("pageerror", lambda e: merrs.append(str(e)))
    await m.goto(url + "#" + ids[2]); await m.wait_for_timeout(1200)
    wide = await m.evaluate("document.documentElement.scrollWidth > innerWidth")
    check(f"{ed}: phone has no sideways scroll", not wide)
    sheet = await m.evaluate("document.getElementById('panel').getBoundingClientRect().top > 100")
    check(f"{ed}: phone shows the entry as a bottom sheet", sheet)
    short = await m.evaluate("document.getElementById('panel').offsetHeight <= innerHeight * .6")
    await m.evaluate("const p=document.getElementById('pin');p.scrollTop=200;p.dispatchEvent(new Event('scroll'))")
    await m.wait_for_timeout(600)
    tall = await m.evaluate("document.body.classList.contains('tall') && document.getElementById('panel').offsetHeight > innerHeight * .8")
    check(f"{ed}: phone sheet leaves room for the graph, then grows as you read", short and tall)
    await m.evaluate("location.hash=''"); await m.wait_for_timeout(1300)
    cdp = await m.context.new_cdp_session(m)
    rot = lambda: m.evaluate("parseFloat((document.querySelector('#cmpS')||{style:{transform:'rotate(0deg)'}}).style.transform.slice(7))||0")
    async def touch(kind, x):
        await cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [] if kind == "touchEnd" else [{"x": x, "y": 420}]})
    async def swipe(hold):
        await touch("touchStart", 60)
        for k in range(1, 11):
            await touch("touchMove", 60 + k * 20); await m.wait_for_timeout(16)
        if hold: await m.wait_for_timeout(200)
        await touch("touchEnd", 0); a = await rot(); await m.wait_for_timeout(700); return abs(await rot() - a)
    # every point of the strip at the top of the sheet must be the strip itself, with the text passing underneath
    solid = """()=>{const p=document.getElementById('panel').getBoundingClientRect(),h=document.querySelector('.ph').getBoundingClientRect();
      if(h.top-p.top>1.5)return false;for(let y=p.top+3;y<h.bottom-1;y+=4)for(let x=24;x<innerWidth-24;x+=12){const e=document.elementFromPoint(x,y);if(!e||!e.closest('.ph'))return false}return true}"""
    gaps = []
    for e in (ids[2], ids[0]):
        await m.evaluate(f"location.hash='{e}'"); await m.wait_for_timeout(1300)
        for top in (0, 10, 40, 90, 160, 300, 9999):
            await m.evaluate(f"document.getElementById('pin').scrollTop={top}"); await m.wait_for_timeout(500 if top == 40 else 60)
            if not await m.evaluate(solid): gaps.append(top)
    check(f"{ed}: no text shows behind the bar at any scroll position", not gaps, str(gaps))
    async def pull(dist):  # hold the sheet's header strip and swipe down
        await m.evaluate(f"location.hash='{ids[2]}'"); await m.wait_for_timeout(900)
        y = await m.evaluate("document.getElementById('panel').getBoundingClientRect().top") + 20
        at = lambda k: [{"x": 150, "y": y + dist * k / 10}]
        await cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": at(0)})
        for k in range(1, 11):
            await cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": at(k)}); await m.wait_for_timeout(16)
        held.append(await m.evaluate(solid))
        await m.wait_for_timeout(200)
        await cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []}); await m.wait_for_timeout(700)
        return await m.evaluate("[document.body.classList.contains('open'), document.getElementById('panel').style.transform, location.hash]")
    held = []
    short_ok = (await pull(50))[:2] == [True, ""] and await m.evaluate(solid)
    check(f"{ed}: a short pull on the sheet eases back", short_ok)
    check(f"{ed}: swiping the sheet down puts it away", await pull(260) == [False, "", ""] and all(held))
    async def hold(move, ms):
        await touch("touchStart", 60)
        if move: await touch("touchMove", 60 + move)
        await m.wait_for_timeout(ms); on = await m.evaluate("document.getElementById('menu').classList.contains('on')")
        await touch("touchEnd", 0); await m.wait_for_timeout(60); return on
    kept = await hold(0, 700) and await m.evaluate("document.getElementById('menu').classList.contains('on')")
    await hold(0, 60)  # a tap elsewhere puts it away
    gone = not await m.evaluate("document.getElementById('menu').classList.contains('on')")
    check(f"{ed}: press and hold opens the menu, a tap elsewhere closes it", kept and gone)
    check(f"{ed}: moving the finger cancels the hold", not await hold(30, 700))
    if ed != "agent-lexicon":  # the compass needle, or the weathervane, shows the camera's turn
        flung = await swipe(False); await m.wait_for_timeout(1200); held = await swipe(True)
        check(f"{ed}: a flick keeps turning; holding still before lifting doesn't", flung > 8 and held < 1, f"flick {flung:.1f}, held {held:.1f}")
    check(f"{ed}: no script errors (phone)", not merrs, "; ".join(merrs))
    await m.close()

async def progress_checks(b):
    """Both editions on one address, as on the live site: neither may touch the other's saved progress."""
    c = await b.new_context()
    pair = [EDITIONS["agent-lexicon"], EDITIONS["middle-earth"]]
    a_ids, m_ids = ([slug(n) for n in parse(p.read_text(encoding="utf-8"))[0]] for p in pair)
    a_url, m_url = (p.as_uri() for p in pair)
    async def visit(url, *ids):
        pg = await c.new_page(); await pg.goto(url + (f"#{ids[0]}" if ids else "")); await pg.wait_for_timeout(1200)
        for i in ids[1:]:
            await pg.evaluate(f"location.hash='{i}'"); await pg.wait_for_timeout(50)
        seen = (await pg.inner_text("#seen")).split("/")[0].strip(); await pg.close(); return int(seen)
    pg = await c.new_page(); await pg.goto(a_url)  # what v0.5 and earlier left behind, both editions in one list
    await pg.evaluate("l=>{localStorage.clear();localStorage.setItem('lex.seen',JSON.stringify(l))}", a_ids[:2] + m_ids[:3]); await pg.close()
    got = [await visit(a_url), await visit(m_url)]
    check("progress: what was saved before is carried over to each edition", got == [2, 3], str(got))
    got = [await visit(a_url, a_ids[5]), await visit(m_url, m_ids[6], m_ids[7]), await visit(a_url), await visit(m_url)]
    check("progress: reading in one edition leaves the other alone", got[2:] == [3, 5], str(got))
    await c.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for ed, path in EDITIONS.items():
            html = path.read_text(encoding="utf-8")
            names, ids = data_checks(ed, html)
            await page_checks(b, ed, path, names, ids, book_checks(ed, html) if ed == "wandlight" else None)
        await progress_checks(b)
        await b.close()
    print(f"\n{count - fails}/{count} checks passed")
    print("ALL GOOD" if not fails else "SOMETHING FAILED")
    sys.exit(1 if fails else 0)

asyncio.run(main())
