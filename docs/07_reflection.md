# Reflection

## From first prompt to launch

The goal of this project was to develop and publish
a personal portfolio website in Kazakh, Russian and
English. Before generating the first version, I
defined the functional and non-functional requirements,
user stories, acceptance criteria and project scope.
I also prepared a content inventory, wireframes,
a sitemap and UML diagrams.

ChatGPT helped me generate the initial English
prototype. The website was then expanded to support
three languages, responsive layouts and accessible
navigation. I separated the translated content from
the application logic to make future changes easier.

I chose HTML, CSS and JavaScript because the website
did not require a database, authentication or a
complex framework. This decision reduced the number
of dependencies and simplified deployment.

## What I verified

Testing was an important part of the development
process. The initial browser audit identified
problems with keyboard focus and language
initialization. These problems showed that a website
can appear correct during normal use but still fail
under unusual conditions.

After correcting the defects, the expanded automated
regression suite passed all 123 checks across
Chromium, Firefox and WebKit. Refactoring improved
the organization of the JavaScript code while
preserving its functionality. The recorded visual
comparisons also showed that the refactored version
maintained the original appearance.

The agentic code review provided additional
recommendations concerning accessibility, code
quality, security and documentation. Some suggestions
were accepted, while others were corrected or
rejected according to the requirements and the
current project scope.

I published the website using InfinityFree and
verified its public availability. I checked the
three languages on desktop and simulated mobile
screens, navigation and the secure HTTPS connection.
I also reviewed the translations. A friend tested
the published website and reported smooth language
switching without noticeable errors.

## Remaining limitations

The website is intentionally static and does not
provide authentication, a contact form or a database.
The selected language is stored locally in the
browser. If browser storage is unavailable, the
preference may not persist after reloading.

Although automated browser testing and mobile
emulation provided useful results, they cannot
represent every real device or browser configuration.
Dedicated screen reader testing was not performed.
The independent usability evaluation involved only
one participant.

Free hosting also introduces limitations related
to service availability and resource usage.

## Next improvement

My next improvement would be to perform additional
accessibility and usability testing on physical
mobile devices with more participants. Their
feedback could help identify problems that were
not covered by the existing automated tests.

This project demonstrated the importance of
connecting requirements, design, implementation,
testing and deployment. AI assistance was useful
for development and problem solving, but its
suggestions still required verification. Maintaining
a Git history and preserving testing evidence made
the development process more transparent and easier
to review.
