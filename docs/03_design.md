# Portfolio design

This plan follows the requirements and privacy inventory at commit `4cf1981`. The drawings describe intended behaviour before implementation. They are not test evidence.

## Sitemap and wireframes

All eight destinations are sections of the same document. Each section has a matching ID and data-section value. The GitHub profile is the only external destination.

![Section map](diagrams/sitemap.svg)

The desktop layout uses a narrow section index beside the reading column. On a phone the index opens below the header. The three language buttons stay visible. The sketches show the full reading order with shortened text.

![Desktop layout](diagrams/desktop.svg)

![Mobile layout](diagrams/mobile.svg)

## UML diagrams

The [sequence diagram](diagrams/language.puml) follows a visitor changing language in Projects. The page updates before it attempts to save the choice. A failed write therefore cannot undo the translation.

![Language change](diagrams/language.svg)

The [component diagram](diagrams/components.puml) shows the files served from InfinityFree and the browser services they use. Both UML sources can be edited in PlantUML.

![Components](diagrams/components.svg)

## Architecture and page structure

Upload the contents of src to htdocs. InfinityFree serves four static files over HTTPS. The browser does the following work.

| File | Responsibility |
|---|---|
| index.html | Provide UTF-8, viewport, title, description, a skip link, header, navigation, main sections and a readable English fallback. |
| styles.css | Control the two layouts, text wrapping, focus indicators, contrast and reduced motion. |
| content.js | Hold matching kk, ru and en keys for content, metadata, navigation and accessible labels. |
| app.js | Handle the menu, locale selection, text updates and optional preference storage. |

Load content.js before app.js using deferred scripts. Keep the eight section elements in place when translating. Insert text using textContent. Keep the GitHub destination fixed. No server application, database or build step is planned.

## Navigation

Use ordinary fragment links from #intro to #privacy (FR-02). On narrow screens a button with data-testid="menu" controls the section index. Keep aria-expanded consistent with visibility. Escape closes the menu and returns focus to its button. Selecting a link closes the menu and brings the target heading into view. Allow space above headings for the header. Keep the index usable if scripts fail.

## Language switching

Use buttons with data-testid values lang-kk, lang-ru and lang-en. Mark the current choice with aria-pressed. On selection, keep the current section and keyboard focus, update visible strings, accessible labels, the title, description and document language (FR-07). Keep fragment IDs independent of translated headings. Check long Kazakh and Russian labels at 375 pixels.

## Storage

Read portfolio.lang inside a guarded localStorage call. Accept only kk, ru or en. Use English on first visit, invalid input or failed reads. If a write fails, retain the current selection in memory (FR-08). A reload may then restore the default. Explain how to remove the preference in Privacy. No login, analytics or contact form is planned.

## Design decisions and trade-offs

| Choice | Benefit | Cost and response |
|---|---|---|
| One page with stable anchors | Visitors can share a section and switch language without a new request. | A long page takes more scrolling. Keep the section index within reach. |
| One local translation file | The three versions share layout and terminology. Switching requires no network request. | Each visitor downloads all languages. Measure the complete release against the 1 MB budget and compare translation keys. |
| GitHub profile for contact | Visitors can inspect work without submitting personal data to the site. | There is no direct message form. Label the external destination clearly. |

## Reused components

The course template supplies the repository structure. The proposed interface uses native browser controls, system fonts and original styling. No third-party UI package, photograph or icon is planned. Record any later additions and their licences in LICENSES.md.
