# Akniyet Baltabek · Personal portfolio

KBTU Software Engineering, TSIS 01. I study Information Systems. This portfolio presents my education, coursework, projects, activities and career plans in Kazakh, Russian and English.

[Project repository](https://github.com/akniyetbaltabek/tsis01-24B031686) · [Professional profile](https://github.com/akniyetbaltabek)

## Run locally

From the repository root on Windows, run the following command with Python 3 installed.

```powershell
py -m http.server 8000 --bind 127.0.0.1 --directory src
```

Open [the local preview](http://127.0.0.1:8000/). Stop the server with Ctrl+C. The site requires no build step, account or backend. The browser can remember the selected language under portfolio.lang. Clear site data to reset it.

## Check changes

Run `node tests/check.cjs` with Node.js. For the optional Python and Playwright suite, follow [the regression instructions](docs/evidence/REFACTORING.md) from the repository root. Use a separate checkout of commit 8f96b87 as the visual baseline.

Keep source text in UTF-8 and section anchors stable. Check all three languages, keyboard navigation, storage failure and the layout at 375 px. The [requirements](docs/requirements.csv) define AC-01 through AC-09. The [test record](docs/tests.csv) includes historical failures and retests.

## Repository map

- src contains the four public website files. Upload its contents to the InfinityFree htdocs directory.
- docs contains planning, design, tests, review, deployment and reflection records. Evidence stays outside the hosted site.
- tests contains development checks. Playwright is only needed for browser testing.
- ai records project exchanges with ChatGPT.
- submission holds the course deliverables. The root submission.json records release details.

## Release status

Local regression testing is recorded in [the testing report](docs/04_testing.md). The [public website](https://akniyetbaltabek.freedev.app) is hosted on InfinityFree over HTTPS. Launch verification and independent visitor feedback are recorded in [deployment](docs/06_deployment.md) and [testing](docs/04_testing.md). The submission release is designated v1.0. Review files for private data before committing. See [sources and licences](LICENSES.md).
