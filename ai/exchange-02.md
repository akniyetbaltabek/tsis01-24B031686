---
id: 2
date: 2026-12-06
tool: ChatGPT
model: null
stage: implementation
---
## Prompt summary

Generate the first English portfolio prototype from the project documents. Keep the four source files separate and prepare the interface for later translation. The model name was not recorded.

## Exact prompt

Build iteration 1 of my personal portfolio using the attached Project_Context.zip and both course PDFs. Follow the requirements, wireframes and architecture. Generate the first usable English prototype now.

Deliver a downloadable file named TSIS_Prototype.zip containing exactly src/index.html, src/styles.css, src/content.js and src/app.js. Use plain UTF-8 HTML, CSS and JavaScript with relative paths. It must work on a local static server and when the contents of src are uploaded to InfinityFree htdocs. No build tools, external dependencies, analytics, login, contact form or photos.

Design an original, understated portfolio with a numbered desktop section index, strong typography, generous spacing, a restrained accent colour and a compact mobile menu. Give projects enough room to explain what I did. Avoid generic marketing copy, invented metrics and placeholder text.

Use these facts in concise first-person English:
- Akniyet Baltabek, third-year Information Systems student at Kazakh-British Technical University (KBTU). My goal is to become a software engineer.
- Previous school, as supplied in Russian: Атырауская областная национальная гимназия для одаренных детей. Use a descriptive English translation without claiming it is an official English name.
- Selected coursework includes algorithms and data structures (graph traversal), databases (SQL joins and transactions), object-oriented programming (Java classes) and networking (VLANs).
- I enjoy video games, playing musical instruments and cooking. My experience includes independent election observation, social work at a public service centre and working as a crew member at the I'M fast-food restaurant.
- Smart Campus Room Availability Checker: I worked on checking booking intervals, explaining why a room is unavailable and testing edge cases in TypeScript. Present this as a practical achievement.
- Opto-market was a team project. I worked on product filtering and product form validation in an Angular and Django application.
- Professional contact: https://github.com/akniyetbaltabek
- Do not invent awards, dates, employers, project links or qualifications. Omit student ID, grades, private contact details and other people's information.

Give each section an id and matching data-section value: intro, education, subjects, activities, projects, plans, contact, privacy. Provide direct anchor navigation, a skip link, visible keyboard focus, accessible menu controls with data-testid="menu", Escape handling and reduced-motion support. Avoid horizontal overflow at 375 px. Include charset, viewport, lang="en", title and description. Keep English readable without JavaScript.

Prepare data-testid="lang-kk", "lang-ru" and "lang-en" buttons. Only English is available in iteration 1. Clearly disable unavailable options and identify English as selected. Keep strings organised for translation in iteration 2. Describe actual privacy behaviour for this version. Do not claim language storage is active yet.

Keep the total under 1 MB. Check the output if possible. Return the ZIP, a concise summary, actual checks performed and remaining limitations. Do not claim tests or deployment that did not occur. Do not create a final release or change my repository.

## Complete response

TSIS_Prototype.zip

### Iteration 1 completed

The English prototype includes all eight sections, numbered desktop navigation, a compact mobile menu, accessible keyboard controls and translation-ready content.

The archive contains exactly the four requested files.

- `src/index.html`
- `src/styles.css`
- `src/content.js`
- `src/app.js`

### Checks performed

| Check                                   | Result |
| --------------------------------------- | ------ |
| Local static server                     | Passed |
| All eight navigation links              | Passed |
| Desktop layout at 1440 px               | Passed |
| Mobile layouts at 375 and 320 px        | Passed |
| No horizontal overflow                  | Passed |
| Keyboard navigation and Escape handling | Passed |
| English content without JavaScript      | Passed |
| Required grading markers                | Passed |
| UTF-8 encoding and ZIP integrity        | Passed |

Tests were performed using headless Chromium. Total uncompressed size is **21,163 bytes**, well below 1 MB.

### Remaining limitations

- Kazakh and Russian are disabled until iteration 2.
- Language preference storage is not implemented yet.
- InfinityFree deployment, HTTPS verification and cross-browser testing remain pending.

No repository changes or final release were made.

## Output used

The original attachment is preserved at docs/evidence/TSIS_Prototype.zip. Its four files form the first version of src. The original prompt is also stored in docs/evidence/initial-prompt.txt.

## Problems found

The script selects English on startup. The other two language buttons are disabled by design. FR-07 and FR-08 remain open. The browser results above were reported by the generating assistant. They do not establish independent manual testing or hosted behaviour.

## Changes made

Keep the first output unchanged for comparison. Use a separate iteration to add translations, language persistence and storage error handling. No source edits were made during this exchange.

## Verification sources

- docs/03_design.md and docs/requirements.csv define the expected files, sections and language behaviour.
- Archive inspection confirmed four files, 21,163 uncompressed bytes and a successful ZIP integrity check.
- Static inspection found the eight section markers, three language selectors and menu selector. Both JavaScript files passed node --check.
- Original ZIP SHA-256 is 065e78a2aa4e3b8a123e7ac3a5e8a9ed3f5f0dde8fd79a9bd1c7691b7ecdf15f.
