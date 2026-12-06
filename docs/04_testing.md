# Testing, security and quality

## Local results on 6 December 2026

The student tested iteration 2 in Chrome on Windows using a local Python server. Chrome DevTools simulated a 375 by 812 CSS pixel screen. Screenshots 02–07 show the desktop and simulated mobile states. Screenshot 01 shows the earlier English prototype.

## Manual checks

The student confirmed these five outcomes in the project discussion. These notes record actions that a single screenshot cannot demonstrate.

| Test | Observation |
|---|---|
| T-01 | Kazakh remained selected after F5. The later browser audit covers Russian separately. |
| T-02 | Escape closed the open mobile menu. Focus return still needs a separate check. |
| T-03 | Switching language while reading Projects kept that section in view. |
| T-04 | The contact link opened the intended GitHub profile. |
| T-05 | All eight navigation links worked. |

## Content and layout inspection

T-06 through T-09 and T-17 are assistant inspections of the English content in src/content.js and the section bindings in src/index.html. The introduction names the student, degree and goal. Education covers the gymnasium and KBTU. Coursework includes graph traversal, SQL, Java and VLANs. The two project descriptions distinguish booking checks from team marketplace work. Activities cover three hobbies and three roles. The privacy notice identifies portfolio.lang and external providers. T-10 covers only the visible mobile examples. Final translation accuracy requires the student's review.

## Automated checks

Run `node tests/check.cjs` from the repository root. The captured output in docs/evidence/static-checks.txt comes from an assistant run on the supplied iteration 2 source. T-11 through T-16 inspect files. Browser behaviour requires separate checks. Repeat after changing the release.


## Cross-browser audit before fixes

The assistant ran Playwright against the local snapshot at 8e0e970. The three results tables contain 85 passes and 6 failures. Chromium recorded 29 passes and two failures, including a separate successful HTTPS request to the GitHub profile. Firefox and WebKit each recorded 28 passes and two failures. These are engine checks. Physical devices, screen readers and the public hosting environment still need separate consideration.

Rows T-01 through T-17 retain the earlier local checks. Rows T-18 onward transcribe the browser results. The date is 6 December 2026. The original scripts, environment hashes, logs and rerun instructions are in [audit-before](evidence/audit-before/README.md). Keep those files unchanged when retesting. Screenshot 08 confirms the student also ran all six static checks on Windows.

## Acceptance coverage

All nine criteria passed within the local scope. The two defects found during the first audit concern additional keyboard and failure scenarios.

| Criterion | Browser test IDs |
|---|---|
| AC-01 | T-18, T-49, T-79 |
| AC-02 | T-25, T-28, T-55, T-58, T-85, T-88 |
| AC-03 | T-19, T-50, T-80 |
| AC-04 | T-20, T-51, T-81 |
| AC-05 | T-21, T-52, T-82 |
| AC-06 | T-22, T-23, T-24, T-53, T-54, T-83, T-84 |
| AC-07 | T-26, T-29, T-47, T-56, T-59, T-77, T-86, T-89, T-107 |
| AC-08 | T-31, T-61, T-91 |
| AC-09 | T-32, T-33, T-34, T-35, T-36, T-37, T-38, T-39, T-40, T-62, T-63, T-64, T-65, T-66, T-67, T-68, T-69, T-70, T-92, T-93, T-94, T-95, T-96, T-97, T-98, T-99, T-100 |

AC-07 includes 144 combinations of eight sections, three languages, two widths and three engines. AC-08 checks Russian after reload. AC-09 covers six invalid values, a blocked storage getter and separate read and write errors. Dictionary matching does not establish the quality of a translation.

## Defects and corrections

- The first prototype requested a missing favicon. The current page embeds an SVG. The AB icon is visible in screenshots 02–04.
- D-01 was reproduced in all three engines. At the 760 px breakpoint, the focused link disappeared. The corrected handler remembers the link and transfers focus to Menu. On expansion it restores a visible link. T-109, T-111 and T-113 passed.
- D-02 was reproduced in all three engines. The buttons looked available when a script failed. They now start disabled and become available after dictionary validation and event registration. An intermediate Firefox run exposed restored button state on reload. Setting autocomplete="off" on the buttons addressed this case. T-110, T-112 and T-114 passed.

## Regression results

The original audit recorded 85 passes and six failures across 91 checks. Its failing rows remain in tests.csv as historical evidence. A separate expanded suite used identical checks on both snapshots. Each engine ran 37 main checks, two delayed loads and two reload checks. The six new CSV rows summarise defect retests. The [comparison table](evidence/debug-evidence/comparison.csv) contains individual outcomes.

| Engine | Original code | Corrected code |
|---|---|---|
| Chromium 158 | 30/41 | 41/41 |
| Firefox 153 | 30/41 | 41/41 |
| WebKit 26.5 | 30/41 | 41/41 |
| Total | 90/123 | 123/123 |

The assistant ran these local browser tests. Source hashes match the corrected files. All six static checks also passed on the corrected 38,809-byte snapshot. Run the commands in [the debugging notes](evidence/DEBUGGING.md) from the repository root. Record later runs separately.

## Size, security and recovery

The local static run measured 36,596 bytes. The archived test input used CRLF instead of LF on 938 lines, bringing the total to 37,534 bytes. Converting the four original files to CRLF reproduces every SHA-256 value in the engine manifests. Both totals meet the 1 MB limit.

The portfolio has no forms or authentication. It accepts three stored language values and inserts translations as plain text. Git history and the first prototype archive support recovery. Review secrets and public screenshots before release. Check the public HTTPS URL, redirects, assets and navigation after deployment. The GitHub profile response only verifies the contact destination.

## Refactoring verification

Only app.js changed relative to 8f96b87. The four files now total 39,387 bytes. Both defect fixes remained effective in the recorded tests. T-115 through T-121 summarise this round. Each summary groups multiple checks, so the number of CSV rows differs from the browser assertion count.

| Engine | Regression checks | Matching screenshot pairs |
|---|---|---|
| Chromium 158 | 41/41 | 9/9 |
| Firefox 153 | 41/41 | 9/9 |
| WebKit 26.5 | 41/41 | 9/9 |

The [logs](evidence/refactor-logs/summary.csv) record assistant-run local tests. The screenshot hashes compare the two versions within each engine at 375 and 1440 pixels and with the mobile menu open. Reduced motion was enabled. These comparisons cannot establish animation timing or the quality of the translations. All six static checks also passed.

See the [refactoring notes](evidence/REFACTORING.md) for the changes and repeat commands. Run them from the repository root with a separate checkout of 8f96b87 as the baseline.

## Checks after the code review

The review of 2ebb1cc reported 39,577 bytes. The earlier refactoring archive measured 39,387 bytes. Converting the 190 LF endings in app.js to CRLF accounts for the difference. The reviewed changes to labels and cursor rules bring the four files to 39,649 bytes in the tested CRLF copy. The student should retain the measurement printed by the local checkout if it differs.

The assistant reran six static checks and the full local suite on the revised files. Chromium, Firefox and WebKit each passed 37 audit checks, two delayed loads and two reloads with blocked scripts. Per-engine results.csv, loading.log and reload.log are under docs/evidence/review. The new review.log files record six additional groups per engine covering cursors, accessible names and focus at the breakpoint. T-122 through T-133 summarise these results. The earlier visual comparison applies to the refactoring stage only.

To repeat the focused checks with Python and Playwright installed, run `py tests/review.py chromium` from the project root. Repeat with firefox and webkit. These checks use browser accessibility names and do not simulate a screen reader.

## Remaining evidence

Record the student translation review, regression checks after any further changes, a separate usability session with another person and live desktop and mobile results. Add the final release reference after testing.

## Hosted website verification

On 6 December 2026 the student deployed the
portfolio to InfinityFree and manually tested
the public HTTPS website using Chrome on Windows.

Ten additional test records (T-134 to T-143)
document the upload, public availability,
desktop and mobile language views, navigation
and secure connection.

All ten recorded checks passed within their
documented scope. Mobile testing used Chrome
DevTools at 375 x 812 CSS pixels.

Screenshots 09-16 provide deployment evidence.
Additional details are recorded in 06_deployment.md.

These results are separate from the 123 local
automated regression checks. Independent user
testing and final translation review require
separate confirmation.
