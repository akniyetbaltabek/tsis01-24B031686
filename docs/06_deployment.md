# Deployment and launch

## Hosting platform

InfinityFree free hosting with a free subdomain.

## Public URL

https://akniyetbaltabek.freedev.app

## Release tag

v1.0 (final release designation; tag and exact SHA to be obtained after the final commit).

Source revision: 050c3e5. Deployment evidence commit: a544764.

## Launch date

6 December 2026.

## Deployment procedure

The hosting account and free subdomain were created
through InfinityFree. The four website files were
uploaded from src to htdocs using File Manager:

- index.html
- styles.css
- app.js
- content.js

No build process, database or backend was required.

## Screenshots

| ID | Evidence | Description |
|---|---|---|
| 09 | evidence/09-deployment-upload.webp | Files uploaded to htdocs |
| 10 | evidence/10-deployed-desktop-en.webp | English desktop version |
| 11 | evidence/11-deployed-desktop-kk.webp | Kazakh desktop version |
| 12 | evidence/12-deployed-desktop-ru.webp | Russian desktop version |
| 13 | evidence/13-deployed-mobile-kk.webp | Kazakh mobile layout |
| 14 | evidence/14-deployed-mobile-ru-menu.webp | Russian mobile menu |
| 15 | evidence/15-deployed-mobile-projects-en.webp | English mobile navigation |
| 16 | evidence/16-deployed-https.webp | Secure HTTPS connection |

## Checks on hosted site

The student manually opened the public website in
Chrome on Windows and checked the desktop versions
in Kazakh, Russian and English.

Mobile layouts were inspected using Chrome DevTools
at 375 x 812 CSS pixels in all three languages.

The mobile menu opened correctly and navigation to
the Projects section was demonstrated.

Chrome reported a secure connection. The student
also confirmed that section navigation, the GitHub
profile link and the return-to-top link worked.

No deployment-blocking defects were reported.

## Hosting limitations

InfinityFree applies free hosting resource limits.
New domains may require DNS propagation time.

Hosted mobile checks used browser emulation.
Physical-device testing is not established by these screenshots. Independent visitor feedback is documented in 04_testing.md.

The website does not require authentication,
a database or a contact form.
