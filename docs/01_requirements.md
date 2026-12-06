# Requirements baseline

6 December 2026 | Planning before implementation | Starting commit 2b9e936

## Target audience and user goals

A recruiter should be able to find a concrete example of my work and reach my GitHub profile. A lecturer should be able to connect coursework to projects. Classmates should be able to read about my interests on a phone in their preferred language.

## Scope

One public page will cover introduction, education, subjects, activities, projects, plans, contact and privacy. Smart Campus can illustrate booking rules and testing. Opto-market can illustrate work on a team project. Each description will distinguish my contribution from the work of the team.

## Constraints and exclusions

Use semantic HTML, CSS and JavaScript, UTF-8, a public GitHub repository and free InfinityFree hosting over HTTPS. Keep the release in src. Provide Kazakh, Russian and English. Exclude accounts, a database, contact forms, analytics, photographs and paid services. GitHub provides the professional contact route.

## Risks

| Risk | Response |
|---|---|
| Long translations obscure navigation | Check each language at 375 px and allow wrapping. |
| A translation exaggerates my role | Compare all versions with my own project records before release. |
| Personal data enters Git history | Review staged changes and crop screenshots before committing. |
| Storage is blocked | Handle storage errors and keep switching available in memory. |
| Hosting behaves differently from local files | Check HTTPS, filename case, links and characters on the public URL before tagging. |

## Prioritized backlog and iterations

Within each iteration, work from top to bottom. Medium priority indicates the order of work. All listed requirements remain in the release scope.

| Order | Iteration | Work and exit evidence |
|---|---|---|
| 1 | 1 | Check public content, draw the sitemap, both wireframes and UML models. Review privacy and architecture against NFR-04, 05 and 07. |
| 2 | 1 | Build a local prototype for FR-01 through FR-06. Save the exact first coding prompt and first usable output. Walk through all eight sections and record defects. |
| 3 | 2 | Complete FR-07 and FR-08. Check translation coverage, storage failure, screen widths, navigation and keyboard access against NFR-01 through 03. |
| 4 | 2 | Measure asset size for NFR-06. Review code, run at least 12 tests, invite another tester, fix defects and repeat affected tests. |
| 5 | 2 | Publish to InfinityFree, retest all languages on desktop and mobile, collect evidence and prepare the release. |

These are planned activities. Record actual results in tests.csv and supervision outcomes in 08_checkpoints.md. No teacher approval was reported at baseline.

## Requirements and acceptance criteria

The IDs below match requirements.csv. Each acceptance criterion needs a corresponding result in tests.csv.


- **FR-01** Introduce the student and show a career goal.
- **US-01** As a recruiter, I want to understand the student’s direction.
- **AC-01** Given the home page, When I read the introduction and plans, Then I can identify the student, major and intended career.

- **FR-02** Provide direct navigation to all eight sections.
- **US-02** As a visitor, I want to jump to any section.
- **AC-02** Given the navigation, When I follow each link, Then the matching section heading is visible.

- **FR-03** Show the previous school, KBTU degree programme and selected subjects.
- **US-03** As a lecturer, I want to see what the student has studied.
- **AC-03** Given the education and subjects sections, When I read them, Then I see the school, university, major and a learning example for each listed subject.

- **FR-04** Describe projects and the student’s contribution.
- **US-04** As a recruiter, I want to judge practical skills.
- **AC-04** Given the projects section, When I read two examples, Then each describes a problem and a specific contribution.

- **FR-05** Present hobbies, work and election observation.
- **US-05** As a classmate, I want to learn about interests outside university.
- **AC-05** Given the activities section, When I read it, Then I find three hobbies and the three reported roles.

- **FR-06** Offer an HTTPS GitHub profile link and a privacy statement.
- **US-06** As a visitor, I want to find a professional contact and understand data use.
- **AC-06** Given the contact and privacy sections, When I follow the profile link and read the notice, Then the intended profile opens and the notice explains local storage and external links.

- **FR-07** Switch all content and metadata between Kazakh, Russian and English in place.
- **US-07** As a multilingual reader, I want to change language without losing my place.
- **AC-07** Given a selected section, When I choose KK, RU and EN in turn, Then the same section remains available and the text, controls, title, description and HTML language match each choice.

- **FR-08** Remember a supported language locally and recover when storage is unavailable.
- **US-08** As a returning visitor, I want to reuse my preferred language.
- **AC-08** Given working storage, When I select Russian and reload, Then the page opens in Russian.
- **AC-09** Given blocked storage or an invalid saved value, When I open the site, Then a supported default loads and all language controls still work.

- **NFR-01** At 375 and 1440 CSS pixels, all sections fit without horizontal scrolling in each language.
- **NFR-02** A visitor can reach any section from the navigation in at most two actions.
- **NFR-03** All controls work by keyboard with visible focus. Normal text has at least 4.5 to 1 contrast. Images have appropriate alt attributes.
- **NFR-04** The site stores only a language preference locally. It has no tracking scripts or private identifiers in displayed content.
- **NFR-05** Use HTTPS for the release and external links. Keep credentials out of every commit and accept only kk, ru or en as language values.
- **NFR-06** Keep the combined uncompressed HTML, CSS, JavaScript and local assets below 1 MB for the first load.
- **NFR-07** Keep translated strings in one identifiable content file and share layout and styles across languages.
