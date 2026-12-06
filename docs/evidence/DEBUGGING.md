# Iteration 2 debugging report

The baseline is the four website files in Testing_Context.zip. Only index.html and app.js changed. Copy the contents of src to the hosting document root when deploying. Keep tests and debug-evidence outside the public website. This package contains no release tag.

## D-01 — Focus across the 760 px breakpoint

The old resize handler hid the focused index or Menu button. The browser then assigned focus to the document body. The new handler records the active element before changing visibility. When the index collapses, focus moves to Menu. When Menu disappears, focus returns to the previous index link if available, otherwise the current section link or first link. Controls that remain visible keep their focus.

## D-02 — Language controls during startup and failure

The original HTML enabled the language buttons before the deferred scripts ran. Missing app.js left them without handlers. Missing content.js caused initialization to reference an undefined dictionary. The new HTML starts with native disabled buttons. Navigation initializes independently. The language initializer checks all required strings in all three dictionaries, applies the saved language, registers handlers and finally enables the buttons. Missing or incomplete translations leave the English document intact. If app.js fails, the ordinary anchor index remains visible. A failed network request can still appear in developer tools.

An intermediate Firefox run exposed another failure. After a successful visit, Firefox restored the enabled state on reload even when app.js failed. The buttons now use autocomplete="off" to prevent this restoration. The intermediate observation is preserved separately. The final reload tests first select Russian, then block one script and reload the same page.

## Comparable local runs

The expanded suite ran against both versions. Each engine ran 37 audit checks plus two delayed-response and two warm reload checks. Each improved from 30/41 to 41/41. The original independent audit used a different set of tests. Earlier evidence remains separate.

| Check per engine | Before | After |
|---|---|---|
| Desktop link collapses, round trip, mobile Menu expands | 0/3 | 3/3 |
| Unrelated focus and open index link | 2/2 | 2/2 |
| Initial disabled state, two missing scripts and incomplete dictionary | 0/4 | 4/4 |
| Delayed app.js and delayed content.js | 0/2 | 2/2 |
| Reload after using Russian, one script blocked | 0/2 | 2/2 |
| Remaining audit checks | 28/28 | 28/28 |

The 123 browser checks per version exclude six static checks, which passed on both snapshots. Supplementary keyboard and shortcut observations in extra.log are also excluded. Source size changed from 37,534 to 38,809 bytes.

## Evidence

See debug-evidence/before and debug-evidence/after. Each engine folder contains results.csv, environment.json with source hashes, events.json, rendered text, section checks at both widths, loading.log, reload.log and extra.log. exit.txt is the audit exit status. Code 1 is expected for the baseline. Injected failures are intentional. The regression scripts check disabled state before activating language controls. The comparison CSV combines audit, loading and reload results.

These are local headless runs on Chromium 158, Firefox 153 and WebKit 26.5. The run used a custom Chromium executable and the Playwright headless WebKit launcher. No deployment, live HTTPS check, external profile fetch, physical device test or screen reader test was performed during this round.

## Repeat in PowerShell

From the extracted folder, use Python 3.10 or later and Node.js. The audit starts a temporary loopback server. Use the original extracted Testing_Context folder as the project argument to repeat the baseline.

```powershell
py -m pip install playwright==1.62.0
py -m playwright install chromium firefox webkit
node tests/check.cjs
$run = Get-Date -Format yyyyMMdd-HHmmss
foreach ($engine in "chromium","firefox","webkit") {
    $out = "reruns/$run/$engine"
    py tests/debug/audit.py . --engine $engine --out $out
    py tests/debug/loading.py . $engine 2>&1 | Tee-Object "$out/loading.log"
    py tests/debug/reload.py . $engine 2>&1 | Tee-Object "$out/reload.log"
    py tests/debug/extra.py . $engine 2>&1 | Tee-Object "$out/extra.log"
}
```
