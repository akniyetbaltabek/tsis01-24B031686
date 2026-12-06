---
id: 5
date: 2026-12-06
tool: ChatGPT
model: null
stage: debugging
---
## Prompt summary

Fix D-01 and D-02 without redesigning the portfolio. Compare the original and corrected implementations using the same expanded suite. The model name was not recorded.

## Exact prompt

Based on your independent testing results, please fix both identified defects in the existing iteration 2 website.

D-01: Keyboard focus is lost when resizing from desktop to mobile layout.
D-02: Language controls remain available when content.js or app.js fails to load.

Requirements:

1. Preserve keyboard focus when switching between desktop and mobile layouts.
2. Keep language controls disabled until translation data and event handlers are successfully initialized.
3. Preserve readable English content and functional navigation during script loading failures.
4. Maintain the existing visual design, four-file architecture and automated grading markers.
5. Avoid unrelated refactoring at this stage.

After implementing the fixes, repeat the affected tests and regression checks in Chromium, Firefox and WebKit where available.

Update the regression tests to check whether language controls are disabled before attempting to click them.

Provide:
- An explanation of each root cause.
- A description of the implemented corrections.
- Actual before-and-after test results.
- A downloadable TSIS_Debugged.zip containing the complete corrected src directory, updated regression test scripts and execution logs.

Do not overwrite previous testing evidence, modify my GitHub repository or create a final release.

## Complete response

TSIS_Debugged.zip

Both defects have been fixed. **All 123 browser regression checks passed.**

## 1. Root causes and corrections

### D-01 — Keyboard focus loss

**Root cause:** Resizing the browser hid the focused navigation element, causing keyboard focus to return to the document body.

**Correction:** Focus now moves to the mobile menu button when navigation collapses. When returning to desktop, focus is restored to the previous navigation link.

### D-02 — Language controls during script failures

**Root cause:** Language buttons were enabled before translation data and event handlers were initialized.

**Correction:** All language buttons are disabled by default and enabled only after successful initialization. English content and navigation remain accessible if either script fails.

An additional Firefox issue involving restored button states after reloading was also identified and corrected.

## 2. Before-and-after testing

The expanded regression suite was executed against both versions.

| Browser      | Before     | After       |
| ------------ | ---------- | ----------- |
| Chromium 158 | 30/41      | 41/41       |
| Firefox 153  | 30/41      | 41/41       |
| WebKit 26.5  | 30/41      | 41/41       |
| **Total**    | **90/123** | **123/123** |

All six original static checks also passed.

| Regression check            | Before | After |
| --------------------------- | ------ | ----- |
| Desktop-to-mobile focus     | FAIL   | PASS  |
| Mobile-to-desktop focus     | FAIL   | PASS  |
| Missing `content.js`        | FAIL   | PASS  |
| Missing `app.js`            | FAIL   | PASS  |
| Incomplete translations     | FAIL   | PASS  |
| Delayed script loading      | FAIL   | PASS  |
| Script failure after reload | FAIL   | PASS  |
| Language persistence        | PASS   | PASS  |
| Mobile navigation           | PASS   | PASS  |
| Horizontal overflow         | PASS   | PASS  |

## 3. Archive contents

- `src/` — Complete corrected website.
- `tests/` — Updated regression scripts checking disabled states before clicking.
- `debug-evidence/` — Separate before, intermediate and after execution logs.
- `DEBUGGING.md` — Root causes, corrections, results and PowerShell instructions.

Only `index.html` and `app.js` were modified. The visual design, translations, four-file architecture and grading markers remain unchanged.

**Updated website size:** 38,809 bytes.

## 4. Remaining limitations

Testing was performed locally in headless browsers. Physical mobile devices, screen readers and production HTTPS deployment remain unverified.

Previous testing evidence was preserved. No GitHub repository changes or final release were made.

## Output used

The corrected HTML and JavaScript are in src. Regression scripts are in tests/debug. The original comparison and run logs are under docs/evidence/debug-evidence.

## Problems found

The earlier resize handler hid the element that had focus. Language buttons were usable before the scripts were ready. Firefox could restore an enabled button after a failed reload.

## Changes made

The resize handler transfers focus only when needed. The language controls start disabled and use autocomplete="off". Initialization validates dictionary entries and attaches handlers before enabling the buttons. The test history retains the original failures.

## Verification sources

See docs/04_testing.md, the comparison CSV, the before and after engine manifests, and the intermediate Firefox logs. The expanded suite exercises both fixes. Live deployment and independent user testing remain separate tasks.
