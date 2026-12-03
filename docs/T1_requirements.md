# T1. Requirements Baseline and Agile Plan

## 1.1 Product vision
A professional, three-language (Kazakh / Russian / English) portfolio website for **Nuray Mukhambet**, a 3rd-year Information Systems student at KBTU and aspiring business analyst. It presents her positioning, education, completed coursework, work experience, volunteering, achievements, interests, projects as case studies and future plans, and gives visitors a safe way to contact her. It is hosted for free on InfinityFree over HTTPS.

## 1.2 Target audience and user goals
| Audience | Goal |
|---|---|
| Teachers / TSIS assessor | Verify required content, languages, responsiveness and engineering evidence |
| Recruiters / internship employers | Quickly understand skills, projects and how to get in touch |
| Classmates and project teammates | See projects and GitHub profile |
| Family and friends in Kazakhstan | Read about Nuray in Kazakh or Russian |

## 1.3 Scope
**In scope:** 5 static pages (Home, Education, Activities, Projects, Contact) + 404 page; language switcher (KK/RU/EN) on every page; responsive layout (320 px - 1920 px); contact form that validates input and opens the visitor's email client; privacy statement; subtle animations; deployment to an InfinityFree subdomain with HTTPS.

**Out of scope / exclusions:** authentication and private areas (optional in brief, not implemented, no sensitive content is published); server-side database; blog/CMS; analytics/tracking cookies; custom paid domain; publishing grades, phone number, home address, student ID or documents.

## 1.4 Constraints
- Free tools only: bolt.new free plan (limited daily tokens), InfinityFree free hosting, GitHub free.
- InfinityFree free hosting disables PHP `mail()` → no server-side email.
- Individual work; deadline 06 Dec 2026 23:59.
- Static hosting via File Manager / FTP → plain HTML/CSS/JS, no build step required on the server.

## 1.5 Risks
| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R-01 | bolt.new free tokens run out | Medium | High | Short, context-rich prompts; use Plan/Discuss mode for reviews; finish locally |
| R-02 | Incorrect AI translation into Kazakh | High | Medium | Manual review of every string by author; correction exchange recorded |
| R-03 | AI invents achievements or facts | Medium | High | Provide exact facts in prompt; review every claim against content inventory |
| R-04 | InfinityFree SSL / DNS delay | Medium | Medium | Create account early; use free SSL; re-test after propagation |
| R-05 | Oversharing personal data | Low | High | Privacy classification (T2); only university email published |
| R-06 | Broken Cyrillic/Kazakh characters on host | Low | Medium | UTF-8 meta + file encoding; deployed-site check |

## 1.6 Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The Home page shows the owner's name, photo, professional positioning, key facts, focus areas, recent projects, an experience preview and future plans. | Must |
| FR-02 | Every page has a language selector (Қазақша / Русский / English) that switches all visible text without leaving the current page. | Must |
| FR-03 | The selected language is remembered between pages and visits (localStorage) and can be set by URL parameter `?lang=kk|ru|en`. | Must |
| FR-04 | The Education page presents KBTU (school, major, year of study, start year) and previous high school (NIS Taldykorgan). | Must |
| FR-05 | The Education page lists completed subjects with an accurate one-line description each. | Must |
| FR-06 | The Experience page (`activities.html`) presents work experience, volunteering (extracurricular activities), honours/achievements and hobbies. | Must |
| FR-07 | The Projects page presents projects with tech stack and safe links only (public repositories). | Must |
| FR-08 | The Contact page provides a contact form (name, email, message) with client-side validation messages in the active language. | Must |
| FR-09 | On valid submission the form opens the visitor's email client with a pre-filled message to the university email; no data is stored on the server. | Must |
| FR-10 | The Contact page shows professional links (university email, GitHub) and a short privacy statement. | Must |
| FR-11 | A main navigation menu links to all pages; on mobile it collapses into an accessible menu button. | Must |
| FR-12 | Unknown URLs show a custom 404 page with a link back to Home in all three languages. | Should |
| FR-13 | The page `<title>`, meta description and `<html lang>` change with the selected language. | Must |

## 1.7 Non-functional requirements
| ID | Category | Requirement (measurable) |
|---|---|---|
| NFR-01 | Responsiveness | Layout works without horizontal scrolling from 320 px to 1920 px width. |
| NFR-02 | Usability | On desktop any page is reachable from any other page in 1 click (on mobile: 2 taps, menu + link); language switch in 1 click. |
| NFR-03 | Accessibility | WCAG 2.1 AA basics: semantic landmarks, alt text, labels, visible focus, contrast ≥ 4.5:1, skip link; Lighthouse Accessibility ≥ 90. |
| NFR-04 | Privacy | No phone, home address, grades, student ID or documents are published; the site itself sets no analytics, tracking or advertising cookies (the host may set essential security cookies). |
| NFR-05 | Security | Site served over HTTPS; no secrets in source; form input validated and never inserted as HTML; external links use `rel="noopener noreferrer"`. |
| NFR-06 | Performance | Total page weight < 500 KB; Lighthouse Performance ≥ 85 on mobile; images compressed; no heavy frameworks. |
| NFR-07 | Maintainability | Translations stored in one file per language with identical keys; shared CSS variables; README + AGENTS.md describe conventions. |
| NFR-08 | Compatibility | Works in current Chrome, Safari (iOS) and other modern browsers; animations respect `prefers-reduced-motion`. Verification: Chromium (automated) and Chrome desktop + Safari iOS (manual); Firefox and Edge not tested, so this requirement is partially verified. |
| NFR-09 | Encoding | All files UTF-8; Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) render correctly on the deployed site. |

## 1.8 User stories and acceptance criteria
**US-01** As a visitor, I want to see who Nuray is on the first screen, so that I immediately understand the site's purpose.
- AC-01: Given I open the Home page, When it loads, Then I see her name, photo with alt text, a one-paragraph introduction and links to the other sections.

**US-02** As a Kazakh- or Russian-speaking visitor, I want to switch the language, so that I can read everything in my language.
- AC-02: Given I am on any page, When I choose "Қазақша" or "Русский", Then all navigation, headings, body text, buttons and the page title change to that language and `<html lang>` updates.
- AC-03: Given I selected a language, When I navigate to another page or reload, Then the same language stays active.

**US-03** As a teacher, I want to see Nuray's education, so that I can verify university, major and previous school.
- AC-04: Given I open Education, When the page loads, Then I see KBTU, the school, Information Systems major, 3rd year (since 2024), NIS Taldykorgan and at least 6 completed subjects with descriptions.

**US-04** As a recruiter, I want to see projects and skills, so that I can evaluate her experience.
- AC-05: Given I open Projects, When I read a project card, Then I see its description, my role, technologies and, only for public repositories, a link that opens in a new tab.

**US-05** As a visitor, I want to contact Nuray without her exposing private data, so that I can send her a message safely.
- AC-06: Given I am on Contact, When I submit the form with an empty field or invalid email, Then I see an error message in the current language next to that field and nothing is sent.
- AC-07: Given I fill all fields correctly, When I press Send, Then my email client opens with a pre-filled email to n_mukhambet@kbtu.kz and a confirmation message appears.

**US-06** As a mobile user, I want the site to work on my phone, so that I can read it comfortably.
- AC-08: Given a 375 px wide screen, When I open any page, Then there is no horizontal scrolling, the menu is behind a button, and text is readable without zooming.

**US-07** As a keyboard or screen-reader user, I want accessible navigation, so that I can use the site without a mouse.
- AC-09: Given I use Tab, When I move through the page, Then a skip link appears first, focus is always visible and all controls (menu, language buttons, form) are reachable and labelled.

**US-08** As a visitor who mistyped a URL, I want a helpful error page, so that I don't get lost.
- AC-10: Given I open a non-existent URL on the deployed site, When the server responds, Then a 404 page with a link back to Home is shown.

## 1.9 Prioritized backlog (MoSCoW) and iterations
| # | Backlog item | Linked | Priority | Iteration |
|---|---|---|---|---|
| B-01 | Page skeleton, shared header/footer, navigation | FR-11, US-01 | Must | 1 |
| B-02 | i18n engine + KK/RU/EN dictionaries | FR-02, FR-03, FR-13 | Must | 1 |
| B-03 | Home, Education, Activities, Projects content | FR-01, FR-04-FR-07 | Must | 1 |
| B-04 | Contact form with validation + mailto | FR-08-FR-10 | Must | 1 |
| B-05 | Responsive layout + mobile menu | NFR-01, US-06 | Must | 1 |
| B-06 | Translation review and fixes | NFR-09, US-02 | Must | 2 |
| B-07 | Accessibility pass (skip link, focus, contrast, reduced motion) | NFR-03, US-07 | Must | 2 |
| B-08 | 404 page, .htaccess (HTTPS redirect, error document) | FR-12, NFR-05 | Should | 2 |
| B-09 | Automated checks (i18n key parity, links, HTML validation) | NFR-07 | Should | 2 |
| B-10 | Deployment to InfinityFree + HTTPS | NFR-05 | Must | 2 |
| B-11 | Animations (fade-in on scroll) | Enhancement | Could | 2 |
| B-12 | Authentication / private photo area | optional | Won't (this release) | - |

**Iteration 1 (Prototype):** B-01 - B-05 generated with bolt.new from the requirements and design.
**Iteration 2 (Quality & Launch):** B-06 - B-11, testing, agentic review, deployment.
**Iteration 3 (Professional redesign, v1.1.0, 3 Dec 2026):** B-13 - B-16, after the teacher's feedback at the launch review.

| # | Backlog item | Linked | Priority | Iteration |
|---|---|---|---|---|
| B-13 | Reposition content as a business-analyst portfolio (hero, key facts, focus areas, experience first, projects as case studies) in KK/RU/EN | FR-01, FR-06, FR-07, US-04 | Must | 3 |
| B-14 | Visual system: self-hosted fonts with Kazakh glyphs, palette, components | NFR-03, NFR-04, NFR-09 | Must | 3 |
| B-15 | Design review by bolt.new (Plan mode) and decisions | T7 | Must | 3 |
| B-16 | Regression tests, documentation, release v1.1.0 and redeploy | NFR-07, T6, T8 | Must | 3 |

## 1.10 Supervision checkpoints
| Checkpoint | Date | Status | Content of the checkpoint | What changed afterwards |
|---|---|---|---|---|
| Checkpoint #01 Requirements approval | 29 Nov 2026 | Completed | Scope, public/private content, user stories, acceptance criteria, backlog | Authentication moved to "Won't" (no sensitive content to protect); student ID, phone, address and grades classified as omitted; ZenFlow teammates not named on the site |
| Checkpoint #02 Design approval | 29 Nov 2026 | Completed | Sitemap, wireframes, UML, architecture, multilingual plan | One dictionary per language instead of three copies of every page (DD-01); plain HTML/CSS/JS instead of a framework (DD-02); mailto form because PHP mail() is disabled (DD-03) |
| Checkpoint #03 Prototype review | 29-30 Nov 2026 | Completed | First deployed version, repository structure, identified risks | Deployed prototype showed 404 on all pages except Home (D-01), confirmed by the manual tester; Kazakh text and school name marked for correction; overview section and more detailed content added |
| Checkpoint #04 Quality review | 1 Dec 2026 | Completed | Traceability, executed tests, defects, agentic review, corrections | Debugging (v3), agentic review (6 accepted, 2 corrected, 1 rejected), regression D-07 fixed, refactoring, 19/19 tests, traceability table completed |
| Checkpoint #05 Launch review | 1 Dec 2026 | Completed | Public URL, final evidence, reflection, short demonstration | Final checks on the public URL, second manual test passed, independent AI review led to release v1.0.1 |
| Checkpoint #05 follow-up (teacher feedback) | 3 Dec 2026 | Completed | Teacher's comment on the launched site: make it more professional and high-level, "not as a high school student" | Iteration 3: content repositioned as a business-analyst portfolio, new visual system, bolt.new design review (3 accepted groups, 2 corrected, 3 rejected), release v1.1.0 |
