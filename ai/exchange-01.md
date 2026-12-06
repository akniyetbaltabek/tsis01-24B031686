---
id: 1
date: 2026-12-06
tool: ChatGPT
model: null
stage: planning
---
## Prompt summary

Review the existing requirements and design, plan two iterations and identify grading risks. ChatGPT also assisted with the earlier requirements, privacy and design documents. This exchange reviews that work. The model name was not recorded.

## Exact prompt

I am developing a personal portfolio website for my Software Engineering course at KBTU.

I have already prepared the requirements, content inventory, privacy assessment and software design with AI assistance. These documents are attached in Project_Context.zip.

Please review my project documentation and the assignment instructions before implementation.

The website must support English, Russian and Kazakh, work on desktop and mobile devices, and be deployed on InfinityFree using HTTPS.

I plan to use HTML, CSS and vanilla JavaScript without external frameworks.

Please provide:
1. A short review of the requirements.
2. A development plan divided into two iterations.
3. Potential implementation risks.
4. Recommendations for accessibility, multilingual support and maintainability.
5. Any missing requirements that could affect automated grading.

Keep your response concise. Do not generate website code yet.

## Complete response

## 1. Requirements Review

The project documentation is well structured and meets the minimum requirements for the planning and design stages.

| Requirement                 | Minimum       | Current |
| --------------------------- | ------------- | ------- |
| Functional requirements     | 8             | 8       |
| Non-functional requirements | 6             | 7       |
| User stories                | 6             | 8       |
| Acceptance criteria         | One per story | 9       |
| Development iterations      | 2             | 2       |

The proposed single-page architecture using HTML, CSS and vanilla JavaScript is suitable for InfinityFree. The separation of content, presentation and application logic is clear. The privacy assessment also addresses the main risks.

## 2. Development Plan

### Iteration 1 — Functional prototype

- Create the HTML structure with all eight required sections.
- Implement responsive navigation and CSS styling.
- Add English content and the GitHub contact link.
- Include the required automated grading markers.
- Test navigation, content accuracy and basic accessibility.
- Save the initial coding prompt and first usable output.

### Iteration 2 — Multilingual support and deployment

- Implement Kazakh, Russian and English language switching.
- Save language preferences using localStorage.
- Handle unavailable storage and invalid language values.
- Test responsiveness, accessibility and browser compatibility.
- Execute at least 12 documented tests.
- Deploy to InfinityFree using a free subdomain and HTTPS.
- Verify the deployed website and prepare release `v1.0`.

## 3. Potential Implementation Risks

| Risk                                          | Mitigation                                                 |
| --------------------------------------------- | ---------------------------------------------------------- |
| Long Kazakh or Russian text breaks the layout | Test all languages at 375 px and 1440 px.                  |
| Incomplete translations                       | Compare translation keys across all languages.             |
| Unavailable localStorage                      | Use English as a fallback and allow manual switching.      |
| Incorrect automated grading selectors         | Preserve the exact required attribute names.               |
| Deployment errors                             | Check file paths, filename case and HTTPS after uploading. |
| Exposure of personal information              | Review website content, screenshots and Git history.       |

## 4. Recommendations

**Accessibility**

- Use semantic HTML, keyboard-accessible controls and visible focus indicators.
- Maintain a minimum text contrast ratio of 4.5:1.
- Provide appropriate alternative text for images.
- Use a skip link and accessible mobile navigation.

**Multilingual support**

- Store all translations in `content.js`.
- Update the document language, title, description and accessible labels when switching languages.
- Preserve the current section and keyboard focus.
- Manually review all translations for accuracy.

**Maintainability**

- Keep the proposed four-file architecture.
- Avoid duplicated layouts and unnecessary dependencies.
- Use consistent naming conventions and meaningful Git commits.
- Maintain the planned 1 MB asset size limit.

## 5. Missing Requirements and Automated Grading

Most automated grading requirements are already covered in the design. However, explicitly include them in the testing checklist.

| Check               | Required value                                                                            |
| ------------------- | ----------------------------------------------------------------------------------------- |
| Language selectors  | `lang-kk`, `lang-ru`, `lang-en`                                                           |
| Mobile menu test ID | `menu`                                                                                    |
| Document language   | `kk`, `ru`, `en`                                                                          |
| Section markers     | `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy` |
| Mobile width        | No horizontal scrolling at 375 px                                                         |
| Metadata            | UTF-8, viewport and meaningful title                                                      |
| Deployment          | HTTPS without broken links or missing assets                                              |

**Additional gaps to address**

- Add genuine achievements to the content inventory, as explicitly required by the assignment.
- Confirm the official name of your previous high school.
- Map every acceptance criterion to at least one executed test in `docs/tests.csv`.
- Conduct manual testing with at least one other person.
- Record at least six genuine AI exchanges and the required review decisions.
- Complete `submission.json`, supervision records and all five submission files.
- Submit the exact 40-character commit SHA associated with `v1.0`.

**Conclusion:** The project is ready for implementation. No major architectural changes are necessary. The main priorities are completing the missing content, preserving automated grading markers and collecting verifiable development evidence.

## Output used

The implementation brief keeps the English prototype and the multilingual release as separate iterations. It includes the exact section markers and a 375 px layout check.

## Problems found

The inventory did not explicitly identify an achievement. The official school name in translation still needs confirmation. A planning review cannot establish that any website tests passed.

## Changes made

The coding brief uses the Smart Campus booking checks as a concrete achievement and identifies Opto-market as team work. It requests a separate prototype archive so later edits can be compared with the first output.

## Verification sources

- Lesson 14, TSIS 01, tasks T1 to T8 and required website content.
- TSIS 01 Submission Guide, file formats and automated browser checks.
- Repository at a423228, especially docs/requirements.csv, docs/02_content_privacy.md and docs/03_design.md.
