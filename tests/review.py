"""Run from the repository root with Python and Playwright installed."""
import argparse, functools, http.server, threading, re
from playwright.sync_api import sync_playwright, expect

args = argparse.ArgumentParser()
args.add_argument('engine', choices=['chromium','firefox','webkit'])
args.add_argument('--executable')
a = args.parse_args()
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory='src')
server = http.server.ThreadingHTTPServer(('127.0.0.1',0),handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url = 'http://127.0.0.1:%d/' % server.server_port
codes = ['kk','ru','en']
with sync_playwright() as pw:
    browser = getattr(pw,a.engine).launch(executable_path=a.executable)
    print(a.engine,browser.version)
    for script in ['content.js','app.js']:
        p = browser.new_page()
        p.route('**/'+script,lambda r:r.abort())
        p.goto(url)
        for code in codes:
            b = p.get_by_test_id('lang-'+code)
            expect(b).to_be_disabled()
            expect(b).to_have_css('cursor','not-allowed')
        print('PASS R-01 disabled cursor without',script)
        p.close()
    p = browser.new_page(viewport={'width':761,'height':812},reduced_motion='reduce')
    p.goto(url)
    for lang in codes:
        p.get_by_test_id('lang-'+lang).click()
        for code in codes:
            b = p.get_by_test_id('lang-'+code)
            expect(b).to_have_accessible_name(re.compile('^'+code.upper()+' — .+'))
            expect(b).to_have_css('cursor','pointer')
        print('PASS R-02 accessible names and enabled cursors in',lang)
    link = p.locator('nav a[href="#projects"]')
    menu = p.get_by_test_id('menu')
    for cycle in range(2):
        link.focus()
        p.set_viewport_size({'width':760,'height':812})
        expect(menu).to_be_focused()
        expect(link).to_be_hidden()
        p.set_viewport_size({'width':761,'height':812})
        expect(link).to_be_focused()
        expect(menu).to_be_hidden()
    print('PASS R-06 focus and menu visibility across 760 and 761 px twice')
    browser.close()
server.shutdown()
