# Project instructions

## Scope

Maintain a static, trilingual student portfolio for free InfinityFree hosting. Publish only the contents of src. Keep the public repository free of secrets, private photos, grades and account credentials. Check screenshot contents as well as text. Use HTTPS for external and deployed links.

## Commands

Run from the project root on Windows.

- `py -m http.server 8000 --bind 127.0.0.1 --directory src` serves the local preview.
- `node tests/check.cjs` runs the static checks.
- `py tests/debug/audit.py . --engine chromium --out reruns/current/chromium` runs the main Playwright audit after installing its browser. Use a fresh output folder for each run. See docs/evidence/REFACTORING.md for the full suite.

## Conventions

Use UTF-8 and relative asset paths. Keep semantic English fallback markup in index.html, styles in styles.css, matching dictionaries in content.js and behaviour in app.js. Keep the 760 px breakpoint consistent. Preserve the required data-section and data-testid attributes. Make small, traceable commits. Record actual outcomes and keep previous evidence intact.

## Acceptance criteria

- AC-01 to AC-06 cover identity, plans, eight navigation targets, education, subjects, two projects, activities, contact and privacy. Verify claims with the student.
- AC-07 requires in-place switching between kk, ru and en, including document language, metadata and accessible labels.
- AC-08 requires Russian to survive reload when storage works. AC-09 requires a usable fallback when storage fails.
- Check keyboard focus through layout changes, disabled language controls during script failure, reduced motion and no horizontal overflow at 375 px. Keep the four files below 1 MB combined.
- Before release, check the live HTTPS site and record user feedback, limitations and evidence. Keep the Markdown, CSV and submission documents consistent.
