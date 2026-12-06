# Independent portfolio audit

The tested input was Testing_Context.zip. The scripts serve only src on loopback and use temporary browser profiles. The supplied site was unchanged. No deployment was performed.

## Repeat on Windows

Extract this audit into a separate folder. Open PowerShell there. Set $project to the folder containing src and docs.

```powershell
$project = "$env:USERPROFILE\tsis01-24B031686"
py -m pip install playwright==1.62.0
py -m playwright install chromium firefox webkit
foreach ($engine in "chromium","firefox","webkit") {
    py audit.py $project --engine $engine --out "repeat-$engine" --online
    py extra.py $project $engine
}
Push-Location $project
node tests/check.cjs
Pop-Location
```

Use Python 3.10 or newer. Node is needed only for the original static checks. Omit --online to skip the separate HTTPS request to GitHub. An unsuccessful network request is recorded as unverified in events.json. The audit exits with code 1 if a check fails. This is expected for the supplied snapshot. The extra script prints observations for manual comparison. The included check.cjs is a copy of the original project test and expects its original tests directory location.

## Evidence

Each engine folder contains the results table, source hashes, browser version, UTC start time, network and exception log, rendered text and supplementary keyboard observations. The width files contain section, language, combined assertion outcome and document width. The three top-level browser logs are run.log (Chromium), firefox.log and webkit.log. static.log records the separate six original checks. The scripts were formatted after execution without changing test logic.

Chromium used a custom headless executable and WebKit used its headless WPE launcher. The online profile request ran once with Chromium's suite through Python HTTPS. Browser emulation does not establish physical phone or Safari compatibility.

## Acceptance evidence

| ID | Expected | Observed |
|---|---|---|
| AC-01 | Identity, major and career | Name, Information Systems and software engineering present |
| AC-02 | Reach eight sections | All eight headings visible and targets focused at both widths |
| AC-03 | Education and coursework examples | School, KBTU and four subjects with examples present |
| AC-04 | Two project contributions | Booking intervals and tests, product filtering and validation present |
| AC-05 | Three hobbies and three roles | All six described |
| AC-06 | Correct profile and privacy explanation | HTTPS href matched, independent GET returned 200 with matching title, storage and external links explained |
| AC-07 | Translate in place | 144 section, language, width and engine combinations passed, including title, description, accessible labels and selected state |
| AC-08 | Reload in Russian | ru persisted and the Russian interface returned |
| AC-09 | Recover from unsupported settings and storage errors | Six invalid values and separate getter, read and write failures handled in each engine |

All nine criteria passed within this scope. Content checks combine English keyword assertions and inspection of rendered descriptions. Dictionary comparisons verify bindings. Translation quality and personal claims need owner review. No horizontal overflow was observed at 375 or 1440 CSS pixels. Keyboard activation retained language button focus. Escape restored menu focus. English anchors worked without JavaScript. No unexpected local page errors or HTTP failures appeared in normal runs.

## Reproducible findings

1. Focus a desktop index link at 1440 px. Resize to 375 px. In all three engines the index disappears and focus falls to body. Move focus to Menu when collapsing a focused index. Also handle the reverse transition if the menu button disappears.
2. Block content.js and reload. English remains readable, but RU stays enabled and does nothing. The console reports a missing portfolioContent binding. Blocking app.js separately also leaves inactive controls enabled. Start with controls hidden or disabled and enable them after dictionaries and handlers are ready. Keep English and anchors usable on failure.

The main tables contain 85 passing and 6 failing rows across engines. The six failures repeat the two findings above. The supplementary app.js probe is logged separately.

## Documentation and limits

The supplied tests.csv maps a Kazakh reload to AC-08. Add the Russian reload and AC-09 fault cases with real evidence. Keep the original test history. The current four files total 37,534 bytes. Record this snapshot separately from the earlier 36,596-byte measurement.

Source inspection found an explicit language allowlist, textContent updates and a fixed HTTPS profile link. The local reload check observed one stored key and no page cookies. This is a limited security review. Hosting headers, HTTPS deployment, repository history, real devices, screen readers, full contrast compliance and independent human usability testing remain unverified.
