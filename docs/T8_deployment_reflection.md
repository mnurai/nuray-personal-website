# T8. Deployment, launch evidence and reflection

## 8.1 Deployment record
| Item | Value |
|---|---|
| Hosting | InfinityFree free plan, account `if0_43565964` (no paid services, no custom domain) |
| Public URL | https://nuray-mukhambet.freedev.app |
| HTTPS | Yes, certificate active; `.freedev.app` is HSTS-preloaded; `.htaccess` redirects HTTP to the HTTPS host |
| Upload method | InfinityFree File Manager → *Upload & Extract* of the release zip into `htdocs/` |
| Prototype deploy | 29 Nov 2026 (bolt v1), revealed D-01 (navigation 404) |
| Launch date | 1 Dec 2026 (v1.1.0 redeployed on 3 Dec 2026) |
| Release tags | `v1.0.0` (first launch), `v1.0.1` (fixes from the independent review, 1 Dec 2026) and `v1.1.0` (professional redesign after the teacher's feedback, 3 Dec 2026, final) |
| Final commit | the latest commit on main (see 04_Demo.txt); the deployed site equals release tag `v1.1.0` |
| Repository | https://github.com/mnurai/nuray-personal-website |
| bolt.new project | "Personal Website Planning", https://bolt.new/p/73308509 (internal id sb1-tocwrfmf), preview https://personal-website-pla-yf6e.bolt.host |

## 8.2 Checks on the public URL
**Release v1.1.0 (3 Dec 2026):** the automated suite was run against https://nuray-mukhambet.freedev.app: 18/19 passed (all pages and assets 200, three languages, persistence, `?lang=`, responsive 320-1920 px, mobile menu, localized validation, exact `mailto:` URL, 0 axe-core violations, custom 404 also on nested URLs). T-16 (no JavaScript) cannot run on the host because its browser check needs JavaScript. The browser loaded all six font files (Inter and Noto Serif, Latin, Cyrillic and Kazakh subsets) with no 4xx responses. Screenshots of the live site are in section 8.5 of the report.

**Release v1.0.1 (1 Dec 2026, Chrome desktop + iPhone 15 Safari):**
- All 5 pages, CSS, 4 scripts, 3 dictionaries, photo and favicon return HTTP 200; `/no-such-page` and `/a/b/missing-page` return 404 with the styled custom page.
- Language switching on every page (Қаз/Рус/Eng), persistence between pages, `?lang=` links; Kazakh letters render correctly; `document.characterSet = UTF-8`.
- Contact form: localized errors in all three languages; valid input opens the mail app.
- Navigation from every page, mobile menu on iPhone (manual test).
- Screenshots: `docs/ai-evidence/screenshots/10_*` - `14_*`.

## 8.3 Hosting limitations
- PHP `mail()` is disabled on the free plan → the contact form uses `mailto:` (needs a mail app on the visitor's device).
- InfinityFree injects a JavaScript browser check for non-browser clients, so command-line tools (curl) cannot test the live site; tests were run in a real browser.
- Free hosting has daily hit limits and no SLA; this project was deployed with the File Manager (FTP is also available but was not used; no CI/CD).
- Some InfinityFree default files (`index2.html`, placeholder file) remain in `htdocs/`; they are not linked from the site.

## 8.4 Reflection
When I wrote my first prompt, I thought vibe coding would mostly be about describing the website well. The first prompt to bolt.new was long and specific: requirement IDs, the file structure, the hosting limits of InfinityFree and every fact about me. Because of this context, the first generated version already had six pages, three languages and a working contact form. However, the first version was far from "done": the JavaScript and CSS were minified on one line, subject descriptions were missing, the Kazakh text had grammatical mistakes, and the school name was wrong because I had given the AI the wrong name myself. The AI repeated my mistake confidently, which taught me that a model does not check facts it is given.

The biggest lesson came from deployment. On InfinityFree every page except Home showed "Page not found", and my classmate found the same problem on his iPhone. At first I blamed the generated code and asked bolt to fix the links. Later I discovered that the links in bolt's source were correct: I had exported the code from bolt's own hosting, which rewrites `education.html` to `/education`. The defect was in my export process, not in the AI. Without testing on the real host I would never have found it.

Between the first prompt and the launch, the project changed in three ways. First, quality: 16 automated tests (later 19) turned vague "fix bugs" requests into precise ones, and the site went from 11/16 to 19/19 passing tests and zero axe-core accessibility violations. Second, content: every claim was checked against my own content inventory, translations were corrected by hand, and the home page got an overview section because my tester wanted the main information on the first page. Third, maintainability: the code was refactored into readable, commented files, the language now switches without reloading the page, and all pages are generated from one header template so that navigation cannot drift.

The agentic code review was useful but not sufficient. I accepted six suggestions (for example the 404 page without a language switcher and the Host-header redirect), corrected two (I did not add `role="alert"` to every error, because screen readers would read all errors at once), and rejected one about pinning a preview tool that is never deployed. The reviewer also missed a real regression that the AI had introduced: the form only validated the first invalid field. My tests caught it.

The launch was not the end. At the launch review my teacher said the site looked like a high school student's page. He was right: everything was correct, but the structure read like a questionnaire, my work at Bridge of Sales was the third bullet under "Activities", and subjects were described like a textbook. In the third iteration I kept every fact and changed how they are presented: a clear business-analyst positioning, experience first, projects as case studies. A design review by bolt.new gave me a palette, serif headings and a better focus colour, but it also suggested putting my SAT score in the key facts and showing my "availability", which I rejected.

Remaining limitations: the form depends on the visitor's mail app, there is no automated testing in Firefox and Safari engines, and the free hosting has limits. My next improvement would be a server-side contact form on a host that allows email, plus a small automated deployment so that the release on InfinityFree always matches the tagged commit.
