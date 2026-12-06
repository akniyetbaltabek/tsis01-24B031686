# Testing, security and quality

## Local results on 6 December 2026

The student tested iteration 2 in Chrome on Windows using a local Python server. Chrome DevTools simulated a 375 by 812 CSS pixel screen. Screenshots 02–07 show the desktop and simulated mobile states. Screenshot 01 shows the earlier English prototype.

## Manual checks

The student confirmed these five outcomes in the project discussion. These notes record actions that a single screenshot cannot demonstrate.

| Test | Observation |
|---|---|
| T-01 | Kazakh remained selected after F5. Repeat with Russian for the exact AC-08 scenario. |
| T-02 | Escape closed the open mobile menu. Focus return still needs a separate check. |
| T-03 | Switching language while reading Projects kept that section in view. |
| T-04 | The contact link opened the intended GitHub profile. |
| T-05 | All eight navigation links worked. |

## Content and layout inspection

T-06 through T-09 and T-17 are assistant inspections of the English content in src/content.js and the section bindings in src/index.html. The introduction names the student, degree and goal. Education covers the gymnasium and KBTU. Coursework includes graph traversal, SQL, Java and VLANs. The two project descriptions distinguish booking checks from team marketplace work. Activities cover three hobbies and three roles. The privacy notice identifies portfolio.lang and external providers. T-10 covers only the visible mobile examples. Final translation accuracy requires the student's review.

## Automated checks

Run `node tests/check.cjs` from the repository root. The captured output in docs/evidence/static-checks.txt comes from an assistant run on the supplied iteration 2 source. T-11 through T-16 inspect files. Browser behaviour requires separate checks. Repeat after changing the release.

## Coverage and remaining work

| Criterion | Evidence | Follow-up |
|---|---|---|
| AC-01 | T-06 | Confirm final wording |
| AC-02 | T-05, T-11 | Repeat on the hosted site |
| AC-03 | T-07 | Confirm school wording |
| AC-04 | T-08 | Check final project descriptions |
| AC-05 | T-09 | Confirm final activity descriptions |
| AC-06 | T-04, T-17 | Retest hosted link |
| AC-07 | T-03, T-10, T-13 | Verify live metadata, language and controls in each locale |
| AC-08 | T-01 | Repeat with Russian |
| AC-09 | Pending independent execution | Exercise invalid values and blocked reads and writes |

A PASS in tests.csv applies only to the stated steps. The second-person usability session, cross-browser checks, complete accessibility checks and hosted HTTPS tests are pending. Record actual outcomes and fixes before release.

## Defects and corrections

The prototype server logged a 404 for /favicon.ico. Iteration 2 embeds an SVG icon. The AB icon is visible in screenshots 02–04. Verify network requests again on the hosted site.

## Security and recovery

The site has no accounts or submission forms. The script accepts only kk, ru and en from storage, handles access errors and writes translated text with textContent. Check the final repository and history for secrets before release. Verify HTTPS and mixed content after upload. Git history and the original prototype archive support source recovery. A final tagged release is still required.
