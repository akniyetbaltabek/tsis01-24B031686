"""Read-only portfolio checks. Run with Python 3.10+ and Playwright."""

import argparse, csv, datetime, functools, hashlib, http.server, json, threading, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

a = argparse.ArgumentParser()
a.add_argument("root", type=Path, help="Project folder containing src")
a.add_argument(
    "--engine", choices=["chromium", "firefox", "webkit"], default="chromium"
)
a.add_argument("--executable")
a.add_argument(
    "--online",
    action="store_true",
    help="Also fetch the public GitHub profile using HTTPS",
)
a.add_argument("--out", type=Path, default=Path("new-results"))
args = a.parse_args()
src = args.root.resolve() / "src"
out = args.out
out.mkdir(parents=True, exist_ok=True)
if (out / "results.csv").exists():
    raise SystemExit("Choose a fresh --out directory to preserve earlier evidence.")
ids = "intro education subjects activities projects plans contact privacy".split()
langs = ["kk", "ru", "en"]
profile = "https://github.com/akniyetbaltabek"
rows = []
events = []


def check(ref, test, expected, actual, ok):
    row = dict(
        ref=ref,
        test=test,
        expected=expected,
        actual=str(actual),
        result="PASS" if ok else "FAIL",
    )
    rows.append(row)
    print(*row.values(), sep=" | ", flush=True)


def save(name, value):
    (out / name).write_text(
        json.dumps(value, ensure_ascii=False, indent=2), encoding="utf8"
    )


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(
    ("127.0.0.1", 0), functools.partial(Handler, directory=str(src))
)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = "http://127.0.0.1:%d/" % server.server_port


def page(w=375, init=None, js=True, block=False):
    p = b.new_page(
        viewport=dict(width=w, height=812),
        java_script_enabled=js,
        reduced_motion="reduce",
    )
    p.set_default_timeout(4000)
    p.on(
        "pageerror",
        lambda e: events.append(["injected" if block else "normal", "error", str(e)]),
    )
    p.on("response", lambda r: events.append(["response", r.status, r.url]))
    if init:
        p.add_init_script(init)
    if block:
        if block == "partial":
            p.route(
                "**/content.js",
                lambda r: r.fulfill(
                    content_type="application/javascript",
                    body="const portfolioContent={en:{}};",
                ),
            )
        else:
            p.route("**/" + block, lambda r: r.abort())
    p.goto(url)
    return p


def choose(p, l):
    button = p.get_by_test_id("lang-" + l)
    if button.is_disabled():
        raise AssertionError("Unexpected disabled language on normal load: " + l)
    button.click()


def lang(p):
    return p.locator("html").get_attribute("lang")


def focus(p):
    return p.evaluate(
        "document.activeElement.id||document.activeElement.outerHTML.slice(0,80)"
    )


def matches(p, l):
    return p.evaluate(
        """l=>{
 const d=portfolioContent[l];
 return document.documentElement.lang===l && document.title===d.title &&
 document.querySelector('meta[name=description]').content===d.description &&
 [...document.querySelectorAll('[data-i18n]')].every(e=>e.textContent===d[e.dataset.i18n] && e.textContent.trim()) &&
 [...document.querySelectorAll('[data-label]')].every(e=>e.getAttribute('aria-label')===d[e.dataset.label]) &&
 [...document.querySelectorAll('.languages button')].every(e=>!e.disabled && e.getAttribute('aria-pressed')===String(e.dataset.label===l));
 }""",
        l,
    )


def visible(p, k):
    return p.locator("#" + k + " .heading").evaluate(
        """e=>{const r=e.getBoundingClientRect();return r.top>=document.querySelector('header').getBoundingClientRect().bottom && r.bottom<=innerHeight}"""
    )


def go(p, k, w=375):
    if w == 375:
        p.get_by_test_id("menu").click()
    p.locator('nav a[href="#' + k + '"]').click()


def run():
    p = page()
    data = {}
    for l in langs:
        choose(p, l)
        data[l] = {k: p.locator("#" + k).inner_text() for k in ids}
        data[l]["title"] = p.title()
        data[l]["description"] = p.locator("meta[name=description]").get_attribute(
            "content"
        )
    save("rendered.json", data)
    for ref, k, terms in [
        (
            "01",
            "intro plans",
            ["Akniyet Baltabek", "Information Systems", "software engineer"],
        ),
        (
            "03",
            "education subjects",
            ["gymnasium", "KBTU", "graph", "SQL", "Java", "VLAN"],
        ),
        (
            "04",
            "projects",
            [
                "Smart Campus",
                "interval",
                "TypeScript",
                "Opto-market",
                "filter",
                "validation",
            ],
        ),
        (
            "05",
            "activities",
            [
                "video games",
                "musical instruments",
                "cooking",
                "observer",
                "social work",
                "crew",
            ],
        ),
        ("06", "privacy", ["portfolio.lang", "GitHub", "hosting"]),
    ]:
        body = " ".join(data["en"][i] for i in k.split()).lower()
        missing = [t for t in terms if t.lower() not in body]
        check(
            "AC-" + ref,
            k + " English content",
            "Find " + ", ".join(terms),
            "Missing " + str(missing),
            not missing,
        )
    href = p.locator("#contact a").get_attribute("href")
    check("AC-06", "Contact destination", profile, href, href == profile)
    if args.online and href == profile:
        try:
            with urllib.request.urlopen(href, timeout=25) as r:
                title = r.read().decode().split("<title>")[1].split("</title>")[0]
                check(
                    "AC-06",
                    "Independent HTTPS GET",
                    "200 and matching GitHub profile",
                    (r.status, r.url, title),
                    r.status == 200
                    and r.url.rstrip("/") == profile
                    and "akniyetbaltabek" in title.lower(),
                )
        except Exception as e:
            events.append(["external fetch unverified", str(e)])
    for w in [375, 1440]:
        p = page(w)
        nav = []
        switch = []
        widths = []
        details = []
        for k in ids:
            go(p, k, w)
            nav.append(p.url.endswith("#" + k) and visible(p, k) and focus(p) == k)
            for l in langs:
                choose(p, l)
                ok = (
                    matches(p, l)
                    and visible(p, k)
                    and p.url.endswith("#" + k)
                    and p.locator("nav [aria-current]").get_attribute("href") == "#" + k
                )
                switch.append(ok)
                widths.append(p.evaluate("document.documentElement.scrollWidth"))
                details.append([k, l, ok, widths[-1]])
        for l in langs:
            choose(p, l)
            if w == 375:
                p.get_by_test_id("menu").click()
            widths.append(
                p.evaluate(
                    'Math.max(document.documentElement.scrollWidth,document.querySelector("nav").scrollWidth-document.querySelector("nav").clientWidth+innerWidth)'
                )
            )
            if w == 375:
                p.keyboard.press("Escape")
        save(str(w) + ".json", details)
        check(
            "AC-02",
            str(w) + " anchors",
            "8 visible targets with focus",
            sum(nav),
            all(nav),
        )
        check(
            "AC-07",
            str(w) + " section and translations",
            "24 matching DOM, metadata, active links and visible headings",
            sum(switch),
            all(switch),
        )
        check(
            "NFR-01",
            str(w) + " overflow",
            "No extra width including open index",
            max(widths),
            max(widths) <= w,
        )
    p = page()
    choose(p, "ru")
    p.reload()
    state = p.evaluate(
        '[localStorage.getItem("portfolio.lang"),localStorage.length,document.cookie]'
    )
    check(
        "AC-08",
        "Reload",
        "Russian DOM, only ru preference and no page cookies",
        state,
        matches(p, "ru") and state == ["ru", 1, ""],
    )
    for v in ["fr", "RU", "constructor", "__proto__", "<b>invalid</b>", ""]:
        p.evaluate("v=>localStorage.setItem('portfolio.lang',v)", v)
        p.reload()
        states = [lang(p)]
        for l in langs:
            choose(p, l)
            states.append(lang(p))
        check(
            "AC-09",
            "Invalid " + repr(v),
            "en kk ru en",
            states,
            states == ["en"] + langs,
        )
    for name, script in [
        (
            "getter",
            "Object.defineProperty(window,'localStorage',{get(){window.hits++;throw new DOMException('blocked','SecurityError')}})",
        ),
        (
            "read",
            "Storage.prototype.getItem=()=>{window.hits++;throw new DOMException('blocked','SecurityError')}",
        ),
        (
            "write",
            "Storage.prototype.setItem=()=>{window.hits++;throw new DOMException('full','QuotaExceededError')}",
        ),
    ]:
        p = page(init="window.hits=0;" + script)
        states = [lang(p)]
        for l in ["kk", "en", "ru"]:
            choose(p, l)
            states.append(lang(p))
        hits = p.evaluate("hits")
        p.reload()
        states.append(lang(p))
        check(
            "AC-09",
            name + " failure",
            "en kk en ru en with injected exception",
            str(states) + " throws=" + str(hits),
            hits > 0 and states == ["en", "kk", "en", "ru", "en"],
        )
    p = page()
    key = p.keyboard.press
    key("Tab")
    outline = p.evaluate("getComputedStyle(document.activeElement).outline")
    key("Enter")
    check(
        "NFR-03",
        "Skip link",
        "Visible outline and main focus",
        (outline, focus(p)),
        focus(p) == "main" and "solid" in outline,
    )
    p = page()
    key = p.keyboard.press
    for _ in range(3):
        key("Tab")
    key("Enter")
    for _ in range(4):
        key("Tab")
    first = focus(p)
    key("Escape")
    check(
        "NFR-03",
        "Tab, open, Escape",
        "First link reached, menu closed, focus restored",
        (first, focus(p)),
        "#intro" in first and focus(p) == "menu" and p.locator("nav").is_hidden(),
    )
    key("Enter")
    for _ in range(8):
        key("Tab")
    key("Enter")
    check(
        "NFR-03",
        "Keyboard Projects",
        "Menu closes and Projects receives focus",
        focus(p),
        focus(p) == "projects" and p.locator("nav").is_hidden(),
    )
    p = page(1440)
    p.locator("nav a").first.focus()
    p.set_viewport_size(dict(width=375, height=812))
    p.wait_for_timeout(200)
    check(
        "NFR-03",
        "Resize with focused desktop link",
        "Focus stays on a visible control",
        focus(p),
        focus(p) == "menu",
    )
    p = page(js=False)
    p.locator('nav a[href="#projects"]').click()
    check(
        "Fallback",
        "Scripts disabled",
        "English and working direct navigation",
        p.url,
        visible(p, "projects") and lang(p) == "en",
    )
    p = page(1440)
    project = p.locator('nav a[href="#projects"]')
    project.focus()
    for width in [375, 1440]:
        p.set_viewport_size(dict(width=width, height=812))
        p.wait_for_timeout(250)
    check(
        "D-01",
        "Desktop round trip",
        "Restore Projects link",
        focus(p),
        project.evaluate("e=>e===document.activeElement"),
    )
    p = page()
    p.get_by_test_id("menu").focus()
    p.set_viewport_size(dict(width=1440, height=812))
    p.wait_for_timeout(250)
    check(
        "D-01",
        "Mobile Menu to desktop",
        "Visible index link receives focus",
        focus(p),
        p.locator("nav a:focus").count() == 1,
    )
    ru = p.get_by_test_id("lang-ru")
    ru.focus()
    p.set_viewport_size(dict(width=375, height=812))
    p.wait_for_timeout(250)
    check(
        "D-01",
        "Unrelated focus",
        "RU keeps focus",
        focus(p),
        ru.evaluate("e=>e===document.activeElement"),
    )
    p = page()
    p.get_by_test_id("menu").click()
    p.locator('nav a[href="#subjects"]').focus()
    p.set_viewport_size(dict(width=1440, height=812))
    p.wait_for_timeout(250)
    check(
        "D-01",
        "Open index expands",
        "Subjects keeps focus",
        focus(p),
        p.locator('nav a[href="#subjects"]:focus').count() == 1,
    )
    p = page(js=False)
    states = [p.get_by_test_id("lang-" + l).is_disabled() for l in langs]
    check(
        "D-02",
        "Initial HTML before enhancement",
        "All three disabled",
        states,
        all(states),
    )
    for failure in ["content.js", "app.js", "partial"]:
        start = len(events)
        p = page(block=failure)
        disabled = [p.get_by_test_id("lang-" + l).is_disabled() for l in langs]
        if not disabled[1]:
            p.get_by_test_id("lang-ru").click()
        if p.get_by_test_id("menu").is_visible():
            p.get_by_test_id("menu").click()
        p.locator('nav a[href="#projects"]').click()
        errors = [e[2] for e in events[start:] if e[0] == "injected"]
        english = (
            lang(p) == "en" and "booking" in p.locator("#projects").inner_text().lower()
        )
        working = visible(p, "projects") and p.url.endswith("#projects")
        check(
            "D-02",
            "Fault " + failure,
            "Disabled controls, English, working Projects anchor, no uncaught JS exception",
            dict(disabled=disabled, english=english, navigation=working, errors=errors),
            all(disabled) and english and working and not errors,
        )
    p = page()
    p.evaluate("window.scrollTo(0,document.body.scrollHeight)")
    p.wait_for_timeout(100)
    before = p.locator("#privacy").bounding_box()["y"]
    choose(p, "kk")
    after = p.locator("#privacy").bounding_box()["y"]
    check(
        "AC-07",
        "Manual scroll to end",
        "Privacy remains in view",
        (before, after),
        after < 812,
    )
    errs = [
        e
        for e in events
        if e[:2] == ["normal", "error"] or e[0] == "response" and e[1] >= 400
    ]
    check(
        "Security",
        "Normal local loads",
        "No uncaught errors or HTTP failures",
        errs,
        not errs,
    )


with sync_playwright() as pw:
    b = getattr(pw, args.engine).launch(executable_path=args.executable)
    save(
        "environment.json",
        dict(
            time=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            engine=args.engine,
            version=b.version,
            sha256={
                f.name: hashlib.sha256(f.read_bytes()).hexdigest()
                for f in src.glob("*")
                if f.is_file() and not f.name.startswith(".")
            },
        ),
    )
    try:
        run()
    finally:
        save("events.json", events)
        with (out / "results.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f, fieldnames=["ref", "test", "expected", "actual", "result"]
            )
            writer.writeheader()
            writer.writerows(rows)
        b.close()
        server.shutdown()
raise SystemExit(int(any(r["result"] == "FAIL" for r in rows)))
