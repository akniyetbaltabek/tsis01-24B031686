"""Check restored button states on a warm reload with one failed script."""

import functools, http.server, sys, threading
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
passed = True
with sync_playwright() as pw:
    browser = getattr(pw, engine).launch(
        executable_path=sys.argv[3] if len(sys.argv) > 3 else None
    )
    for script in ["app.js", "content.js"]:
        p = browser.new_page(viewport=dict(width=375, height=812))
        p.goto(url)
        ru = p.get_by_test_id("lang-ru")
        assert ru.is_enabled()
        ru.click()
        assert p.locator("html").get_attribute("lang") == "ru"
        p.route("**/" + script, lambda r: r.abort())
        p.reload()
        disabled = [
            p.get_by_test_id("lang-" + l).is_disabled() for l in ["kk", "ru", "en"]
        ]
        if not disabled[1]:
            ru.click()
        menu = p.get_by_test_id("menu")
        if menu.is_visible():
            menu.click()
        p.locator('nav a[href="#projects"]').click()
        english = (
            p.locator("html").get_attribute("lang") == "en"
            and "booking" in p.locator("#projects").inner_text().lower()
        )
        nav = (
            p.url.endswith("#projects")
            and p.locator("#projects").bounding_box()["y"] < 812
        )
        ok = all(disabled) and english and nav
        print(
            script,
            dict(disabled=disabled, english=english, navigation=nav),
            "PASS" if ok else "FAIL",
        )
        passed &= ok
        p.close()
    browser.close()
server.shutdown()
raise SystemExit(int(not passed))
