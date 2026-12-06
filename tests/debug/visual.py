"""Compare PNG output for two local project directories in the same browser."""

import argparse
import functools
import hashlib
import http.server
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser()
parser.add_argument("baseline", type=Path)
parser.add_argument("candidate", type=Path)
parser.add_argument(
    "--engine", choices=["chromium", "firefox", "webkit"], default="chromium"
)
parser.add_argument("--executable")
args = parser.parse_args()


def capture(browser, root):
    handler = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(root / "src")
    )
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    images = {}
    try:
        for width in [375, 1440]:
            page = browser.new_page(
                viewport={"width": width, "height": 812}, reduced_motion="reduce"
            )
            page.goto(f"http://127.0.0.1:{server.server_port}/")
            for language in ["en", "ru", "kk"]:
                button = page.get_by_test_id("lang-" + language)
                assert button.is_enabled()
                button.click()
                assert page.locator("html").get_attribute("lang") == language
                page.mouse.move(1, 1)
                images[width, language, "full"] = page.screenshot(
                    full_page=True, animations="disabled"
                )
                if width == 375:
                    page.get_by_test_id("menu").click()
                    assert page.locator("nav").is_visible()
                    page.mouse.move(1, 1)
                    images[width, language, "menu"] = page.screenshot(
                        animations="disabled"
                    )
                    page.keyboard.press("Escape")
            page.close()
    finally:
        server.shutdown()
        server.server_close()
    return images


with sync_playwright() as pw:
    browser = getattr(pw, args.engine).launch(executable_path=args.executable)
    print(args.engine, browser.version)
    baseline = capture(browser, args.baseline)
    candidate = capture(browser, args.candidate)
    browser.close()
for key, original in baseline.items():
    updated = candidate[key]
    print(
        *key,
        hashlib.sha256(original).hexdigest(),
        hashlib.sha256(updated).hexdigest(),
        "PASS" if original == updated else "FAIL",
    )
raise SystemExit(int(baseline != candidate))
