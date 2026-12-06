"""Additional keyboard, fragment and partial failure probes."""

import sys, threading, functools, http.server
from pathlib import Path
from playwright.sync_api import sync_playwright

root, engine = sys.argv[1:3]
server = http.server.ThreadingHTTPServer(
    ("127.0.0.1", 0),
    functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(Path(root) / "src")
    ),
)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = "http://127.0.0.1:%d/" % server.server_port
with sync_playwright() as pw:
    b = getattr(pw, engine).launch(
        executable_path=sys.argv[3] if len(sys.argv) > 3 else None
    )
    p = b.new_page(viewport=dict(width=375, height=812))
    p.set_default_timeout(4000)
    p.goto(url + "#projects")
    for l in ["kk", "ru", "en"]:
        btn = p.get_by_test_id("lang-" + l)
        assert btn.is_enabled(), "Language unavailable during normal load"
        btn.press("Space")
        print(
            "Space",
            l,
            p.evaluate(
                "[document.documentElement.lang,document.activeElement.dataset.label,getComputedStyle(document.activeElement).outline,location.hash,document.querySelector('#projects').getBoundingClientRect().top]"
            ),
        )
    p.locator(".top").click()
    print("Back to top", p.url)
    p.locator(".jump").click()
    print("Project shortcut", p.url)
    p.route("**/app.js", lambda r: r.abort())
    p.reload()
    ru = p.get_by_test_id("lang-ru")
    if not ru.is_disabled():
        ru.click()
    print(
        "Blocked app.js, RU enabled, resulting language, navigation visible",
        p.get_by_test_id("lang-ru").is_enabled(),
        p.locator("html").get_attribute("lang"),
        p.locator("nav").is_visible(),
    )
    b.close()
server.shutdown()
