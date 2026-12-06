---
id: 4
date: 2026-12-06
tool: ChatGPT
model: null
stage: testing
---
## Prompt summary

Run independent browser checks against the project snapshot at 8e0e970. Preserve failures and leave the website unchanged. The model name was not recorded.

## Exact prompt

I have completed iteration 2 and performed manual and automated testing. All six local static checks passed.

Please independently test the attached project against the requirements in docs/requirements.csv.

Focus on the following:

1. Language switching and metadata updates.
2. Russian language persistence after page reload.
3. Invalid localStorage values.
4. Unavailable localStorage, including failed reads and writes.
5. Keyboard accessibility and focus management.
6. Mobile navigation and horizontal overflow at 375 px.
7. Internal links and section preservation.
8. Browser compatibility where possible.
9. Security and graceful failure.

Run actual automated browser tests where possible.

Provide:
- A test results table with expected and actual results.
- Coverage of acceptance criteria AC-01 through AC-09.
- Any reproducible defects or weaknesses.
- Recommended corrections.
- A downloadable ZIP containing reusable test scripts and execution logs, if possible.

Clearly distinguish executed tests from unverified checks. Do not modify the website source code yet.

Follow-up in the same conversation: «Продолжи этот чат».

## Complete response

TSIS_Independent_Tests.zip

Архив содержит тестовые скрипты, реальные журналы выполнения, таблицы результатов CSV и инструкцию для повторного запуска через PowerShell.

Исходный код сайта не изменён.

## 1. Independent testing results

Testing was performed using Playwright in three browser engines.

| Browser      | Passed | Failed |
| ------------ | ------ | ------ |
| Chromium 158 | 29     | 2      |
| Firefox 153  | 28     | 2      |
| WebKit 26.5  | 28     | 2      |
| **Total**    | **85** | **6**  |

All six original static checks also passed independently.

The six failed browser checks represent two reproducible weaknesses found in all three engines.

## 2. Acceptance criteria coverage

| ID    | Expected result                                       | Actual result                  | Status |
| ----- | ----------------------------------------------------- | ------------------------------ | ------ |
| AC-01 | Identity, major and career goal                       | All present                    | PASS   |
| AC-02 | Eight working navigation links                        | All targets accessible         | PASS   |
| AC-03 | Education and coursework examples                     | Four subjects described        | PASS   |
| AC-04 | Two projects with personal contributions              | Both projects verified         | PASS   |
| AC-05 | Three hobbies and three experiences                   | All present                    | PASS   |
| AC-06 | Working GitHub link and privacy notice                | HTTPS 200, notice present      | PASS   |
| AC-07 | Complete language switching with section preservation | 144 combinations passed        | PASS   |
| AC-08 | Russian remains selected after reload                 | Preference restored correctly  | PASS   |
| AC-09 | Invalid or unavailable storage handled safely         | All simulated failures handled | PASS   |

**All nine acceptance criteria passed within the tested scope.**

## 3. Additional testing

| Test                                        | Result |
| ------------------------------------------- | ------ |
| Dynamic HTML language and metadata          | PASS   |
| Invalid localStorage values                 | PASS   |
| Storage read failure                        | PASS   |
| Storage write failure                       | PASS   |
| Keyboard language selection                 | PASS   |
| Escape key and menu focus restoration       | PASS   |
| Horizontal overflow at 375 px               | PASS   |
| Navigation without JavaScript               | PASS   |
| Focus preservation during viewport resizing | FAIL   |
| Partial JavaScript loading failure          | FAIL   |

## 4. Reproducible defects

### D-01 — Keyboard focus loss

**Steps**

1. Open the website at 1440 px.
2. Focus a navigation link.
3. Resize the viewport to 375 px.

**Actual result:** Keyboard focus moves to the document body.

**Recommended correction:** Move focus to the mobile menu button when the desktop navigation becomes hidden.

### D-02 — Inactive language controls after script failure

**Steps**

1. Block `content.js`.
2. Reload the website.
3. Select Russian.

**Actual result:** English remains readable, but the language buttons appear functional and do nothing. A similar problem occurs when `app.js` fails to load.

**Recommended correction:** Disable or hide language controls until translation data and event handlers are successfully initialized.

## 5. Documentation corrections

- Add the Russian reload test to `docs/tests.csv`. The existing test checks Kazakh, while AC-08 specifically requires Russian.
- Add executed AC-09 storage failure tests.
- Record the current source size of **37,534 bytes**.
- Document both defects and repeat affected tests after correction.

## 6. Remaining limitations

- InfinityFree deployment and production HTTPS remain unverified.
- Physical mobile devices and screen readers were not tested.
- WebKit testing does not establish full Safari compatibility.
- Translation accuracy requires personal review.

**Conclusion:** The website satisfies all nine acceptance criteria. The two identified weaknesses should be addressed during debugging and refactoring before the final release.

## Output used

The returned scripts, result tables and logs are preserved in docs/evidence/audit-before. They provide the baseline for regression tests.

## Problems found

D-01 loses keyboard focus. D-02 leaves controls enabled when a required script fails. The original browser test clicks RU before inspecting its state. A disabled control can make that click time out. Check availability before interacting in the regression test.

## Changes made

Updated the traceability table and recorded the failures separately from passing acceptance checks. Kept both size measurements because the line endings differ. No website code changed in this exchange.

## Verification sources

The three results.csv files contain 91 outcomes. The extra.log files cover the app.js failure. The environment.json hashes match all four original files after conversion to CRLF. Screenshot 08 records the student's local static run.
