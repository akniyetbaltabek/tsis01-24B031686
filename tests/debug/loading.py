"""Pause one script response and inspect native disabled states before and after startup."""

import asyncio, functools, http.server, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright


async def main():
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
    async with async_playwright() as pw:
        browser = await getattr(pw, engine).launch(
            executable_path=sys.argv[3] if len(sys.argv) > 3 else None
        )
        for script in ["app.js", "content.js"]:
            page = await browser.new_page(viewport={"width": 375, "height": 812})
            release = asyncio.Event()
            pending = asyncio.Event()

            async def delay(route):
                pending.set()
                await release.wait()
                await route.continue_()

            await page.route("**/" + script, delay)
            await page.goto(url, wait_until="commit")
            await asyncio.wait_for(pending.wait(), 10)
            controls = page.locator(".languages button")
            try:
                await controls.last.wait_for(state="attached")
                during = await controls.evaluate_all("els=>els.map(e=>e.disabled)")
                readable = await page.locator("#projects").is_visible()
            finally:
                release.set()
            await page.wait_for_load_state()
            after = await controls.evaluate_all("els=>els.map(e=>e.disabled)")
            ru = page.get_by_test_id("lang-ru")
            if not await ru.is_disabled():
                await ru.click()
            switched = await page.locator("html").get_attribute("lang") == "ru"
            ok = during == [True] * 3 and after == [False] * 3 and readable and switched
            print(
                script,
                dict(
                    disabledWhilePending=during,
                    disabledAfterLoad=after,
                    englishVisible=readable,
                    russianWorks=switched,
                ),
                "PASS" if ok else "FAIL",
            )
            passed &= ok
            await page.close()
        await browser.close()
    server.shutdown()
    return int(not passed)


raise SystemExit(asyncio.run(main()))
