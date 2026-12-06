# AI workflow and agentic review

## Context given to the agent

The reviewer received Final_Review_Context.zip from commit 2ebb1cc and the assignment materials. The request covered requirements, security, accessibility, translation, maintenance, performance and release readiness. The archive contained the tracked snapshot without its Git history.

ChatGPT helped prepare the requirements and design, generated the prototype, assisted with multilingual implementation, testing, debugging and refactoring, and reviewed the result. The seven records in ai contain the prompts and responses selected for these stages. The student also ran local checks and supplied screenshots. The original coding prompt and first output remain in docs/evidence.

## Review findings

The student agreed to the review decisions. Acceptance of an action does not establish its completion. The status of each action is described below.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Correct the disabled cursor | accepted | The later selector overrode the disabled rule. Restricting it to enabled buttons lets unavailable controls show the correct cursor. | src/styles.css, tests/review.py, review.log |
| R-02 | Include each visible language code in its accessible name | accepted | A visitor can refer to the same short label shown on screen. The translated name remains available. | src/index.html, src/content.js, review.log |
| R-03 | Stabilise size and hash reporting | corrected | Record each snapshot separately and compare its actual bytes. Preserve earlier evidence. Defer repository-wide line-ending changes during release preparation. | docs/04_testing.md, environment.json, static.log |
| R-03b | Add .gitattributes for this release | rejected | A new checkout policy could change the verified file hashes on Windows. Keep the measured snapshots and their manifests for this submission. Revisit normalisation in a separate change. | docs/evidence/review, git diff 2ebb1cc |
| R-04 | Verify translations personally | accepted | The side-by-side comparison is ready. The student reviewed the translations and reported no significant problems. | docs/evidence/translations.md |
| R-05 | Test with another person | accepted | A separate visitor can identify navigation problems. An independent participant tested the published website and reported no noticeable errors. | docs/04_testing.md |
| R-06a | Test both sides of the breakpoint | accepted | Focus can disappear when the navigation changes layout. The test crosses 760 and 761 px twice. | tests/review.py, review.log |
| R-06b | Further centralise layout configuration | rejected | One media query and its matching JavaScript condition are easy to inspect. Extra configuration would add a dependency to the layout. Keep both at 760 px and rerun the boundary test after edits. | src/app.js, src/styles.css, tests/review.py |
| R-07 | Preserve this review | accepted | The full response and supporting evidence are recorded. The student agreed to the review decisions. | ai/exchange-07.md |
| R-08 | Inspect repository privacy | accepted | A snapshot cannot show removed files. Git history was scanned and screenshots were visually reviewed. No matching secret patterns or visible credentials were identified. | Git history, docs/evidence |
| R-09 | Verify public HTTPS deployment | accepted | The local server cannot establish public availability. Completed on 6 December 2026. Public HTTPS deployment was verified. | docs/06_deployment.md |
| R-10 | Record supervision and reflection | accepted | Only actual feedback may be attributed to a teacher. No meetings were reported at planning. The reflection is recorded in docs/07_reflection.md; no teacher feedback has been reported. | docs/07_reflection.md, docs/08_checkpoints.md |
| R-11 | Complete the submission package | accepted | The form and reports need the same release details. The five submission files and metadata have been prepared for student verification. | submission.json, submission/ |
| R-12 | Verify the final tag | accepted | The form is graded against one commit. Tag v1.0 and Microsoft Forms submission follow the final student verification and commit. | git rev-parse v1.0 |

R-06 separates the suggested boundary check from the optional future redesign. The reviewer suggested considering centralisation only if the layout grows. The rejection applies to adding it in this release.

## Verification

The assistant ran the local regression suite and tests/review.py on the revised source. Per-engine results are under docs/evidence/review. The student should independently inspect the labels and cursor, check focus across the breakpoint, review the size comparison and record any disagreement before final submission.
