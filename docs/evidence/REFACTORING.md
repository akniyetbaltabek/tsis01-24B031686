# Portfolio refactoring

Only src/app.js changed from TSIS_Debugged.zip. The HTML, CSS and translations are byte-identical. The site still uses four static files with no runtime dependencies. Upload only the contents of src when deploying.

## Decisions and trade-offs

| Change | Benefit | Trade-off |
|---|---|---|
| Cache the header, description and translatable elements once | Validation and rendering use the same elements without repeated DOM queries. | New elements added after startup would need registration. This page has a fixed structure. |
| Read supported language codes from the three buttons | Storage validation and dictionary checks share the same list. | Adding a language requires a matching button and dictionary. |
| Separate translation validation, rendering and user selection | Startup can apply a saved language without writing to storage or moving the page. A user selection also preserves the reading position and saves the preference. | The two entry points must continue to share the same renderer. |
| Isolate storage reads and writes | Failed reads fall back to English. Failed writes leave the selected language usable. | A blocked write cannot persist across reloads. |
| Group navigation setup and name the layout and link handlers | Focus restoration, Escape and modified clicks are easier to follow. Navigation starts independently of translation data. | The previous index link still needs one small piece of state. |
| Share the end-of-page check and simplify scroll restoration | Both section tracking and translation use the same boundary rule. At the page end, the code avoids scanning every section before choosing the target. | The anchor gap and mobile breakpoint must stay aligned with CSS. |

The separate enablement loop is deliberate. Buttons stay disabled until every handler is attached. The Firefox reload safeguard remains in the HTML. The clearer names and comments increased total uncompressed size by 578 bytes, from 38,809 to 39,387 bytes.

## Verification

All six original static checks passed. Chromium 158, Firefox 153 and WebKit 26.5 each passed 37 audit checks, two delayed-script checks and two failed-script reload checks. All 123 browser checks passed. Supplementary keyboard observations are in extra.log.

All 27 before-and-after PNG pairs were byte-identical. Each engine compared English, Russian and Kazakh at 375 and 1440 CSS pixels and the open mobile menu at 375 pixels. The viewport height was 812 pixels. These comparisons used reduced motion. The visual logs record both SHA-256 hashes.

Tests used local headless browsers. Live hosting, physical devices, screen readers, animation timing and external profile availability were outside this run. Playwright WebKit does not establish compatibility with every Safari version.

## Repeat locally

Extract the debugged and refactored packages into separate folders. Run these commands from the refactored folder. Set the baseline path to the extracted debugged folder. Python and Playwright are used only for testing.

```powershell
$baseline = "..\TSIS_Debugged"
py -m pip install playwright==1.62.0
py -m playwright install chromium firefox webkit
node tests/check.cjs
$run = Get-Date -Format yyyyMMdd-HHmmss
foreach ($engine in "chromium","firefox","webkit") {
    $out = "reruns/$run/$engine"
    py tests/debug/audit.py . --engine $engine --out $out
    foreach ($test in "loading","reload","extra") {
        py "tests/debug/$test.py" . $engine 2>&1 | Tee-Object "$out/$test.log"
    }
    py tests/debug/visual.py $baseline . --engine $engine 2>&1 | Tee-Object "$out/visual.log"
}
```

The original regression scripts are unchanged. visual.py adds the screenshot comparison. The recorded run used custom executable paths for headless Chromium and the WebKit launcher. Each engine folder under refactor-logs contains the browser version, source hashes, individual outcomes and execution logs.
