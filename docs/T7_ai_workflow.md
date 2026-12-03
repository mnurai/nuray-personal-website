# T7. Repository, AI workflow and agentic code review

## 7.1 AI-use record
| # | Phase | Tool / model | Date | Prompt summary | Output used | Problems found | Changes made | Verification |
|---|---|---|---|---|---|---|---|---|
| 1 | Planning | bolt.new, Plan mode ("Standard") | 29 Nov 2026 | Requirements + design + constraints; asked for file structure, order, risks, InfinityFree limits | File structure, risk list, `?lang=` precedence rule, mailto fallback idea | Suggested OG/canonical tags (not required) | Adopted precedence rule and in-page success message + raw email | Compared with T1/T3; decisions recorded in prompt 2 |
| 2 | Implementation | bolt.new, Build mode | 29 Nov 2026 | Exact build prompt with all content facts and constraints | First usable version (v1) | No package.json (publish failed), minified code, no subject descriptions, Kazakh errors | package.json added in terminal; later fixes | 16 automated tests → 11/16 |
| 3 | Testing | Claude in Cowork, claude-opus-5-5 | 29 Nov 2026 | Write Playwright + axe test suite mapped to ACs, Apache-like server, run on v1 | `tests/run-tests.js` (16 → 19 tests) | Test for in-place switch needed instant scroll | Adjusted T-18 | Ran on v1, v3, final, deployed |
| 4 | Debugging | bolt.new, Build mode | 1 Dec 2026 | Failing tests + manual tester findings + owner-confirmed content corrections | v3: .html links, no-JS fallback, Escape, aria-invalid, noreferrer, try/catch, overview, subject descriptions | Introduced `every()` regression; kept 404 link relative | Fixed in exchange 6 | 15/16 tests |
| 5 | Review | bolt.new, Plan mode (agentic review) | 1 Dec 2026 | Review against FR/NFR, security, a11y, maintainability; severity, file, evidence, fix; flag fabricated content | 9 findings (R1-R9) + content check | Missed the `every()` validation regression (D-07) | Decisions below | Each finding reproduced by the author |
| 6 | Refactoring | Claude in Cowork, claude-opus-5-5 | 1 Dec 2026 | Readable code, in-place i18n engine, page generator, apply accepted review fixes, translation corrections | Final code | Browser cache served old JS after deploy | Cache-Control headers | 19/19 tests + deployed checks |
| 7 | Documentation | Claude in Cowork, claude-opus-5-5 | 29 Nov - 1 Dec 2026 | Draft T1-T8 documents, diagrams and report from facts provided by the author | Draft documents | Generic phrases, facts needing confirmation (school name) | Author confirmed facts and edited | Checked against content inventory |
| 8 | Independent review | Another AI assistant (chosen by the author) | 1 Dec 2026 | Review the whole submission package | 8 findings (7.3) + a second round of 6 findings (UML images, browser coverage, exact prompts, consistency) | One finding concerned the evidence itself | All accepted → v1.0.1 and final documents | Each finding reproduced; 19/19 tests |
| 9 | Applying reviews | Claude in Cowork · claude-opus-5-5 | 1-2 Dec 2026 | Student's exact messages with the reviewers' findings (03_AI_Evidence, exchanges 7 and 8) | Fixes in code, tests and documents | Diagram images missing in the report (placeholder text), table artefacts after removing dashes | Fixed and re-checked | 19/19 tests; PDFs re-read page by page |
| 10 | Redesign (content + visuals) | Claude in Chrome · claude-opus-5-5 | 3 Dec 2026 | Teacher's feedback ("more professional, not as a high school student"); student's exact message (03_AI_Evidence, exchange 9) | New structure and texts in KK/RU/EN, case studies, experience timeline, self-hosted Inter, draft v1.1.0 | Two sentences claimed more than the facts ("I reply to every message", hobbies "keep me balanced"); IELTS label "professional working English" was an interpretation | Removed / reworded to neutral facts | 19/19 tests, axe 0, html-validate 0, screenshots in 3 languages |
| 11 | Design review | bolt.new, Plan mode ("Standard") | 3 Dec 2026 | Senior product designer review: why it looks student-like, information architecture, fonts, palette with contrast, components, tone of voice; only owner facts | Redesign spec (screenshots `20_*`, `21_*`) | Suggested SAT in the key facts, a footer language switcher and "availability" on Contact | Decisions in 7.4 | Each point compared with the draft and the facts |
| 12 | Applying the design review + documents | Claude in Chrome · claude-opus-5-5 | 3 Dec 2026 | Student's exact message (03_AI_Evidence, exchange 11) with the bolt spec | Palette, Noto Serif headings, focus colour, experience preview, footer privacy link, docs and PDFs | Low-contrast focus ring (D-16) | Fixed | 19/19 tests, axe 0, Kazakh glyphs checked in screenshots |

Context engineering used in every bolt prompt: requirement IDs, repository map (file names and responsibilities), constraints (InfinityFree, no framework, UTF-8), exact content facts, "do not invent" rule, and test IDs with observed failures instead of vague "fix bugs" requests. bolt.new free tokens were limited (≈198K at the start); planning and review were run in Plan mode, and refactoring was done outside bolt to save tokens.

## 7.2 Agentic code review, findings and decisions
Reviewer: bolt.new agent (Plan mode) on Version 3. Every finding was reproduced by the author before deciding.

| # | Finding (severity) | Decision | Reason / evidence |
|---|---|---|---|
| R1 | 404 page has no language selector, navigation or skip link (Medium) | **Accepted** | Requirement FR-02 "every page". 404 now uses the shared header; T-19 checks the language buttons on a nested 404. |
| R2 | 404 "Back to home" uses relative `index.html`; breaks on nested URLs like `/foo/bar` (Medium) | **Accepted** | Reproduced: on `/a/b/missing-page` the link pointed to `/a/b/index.html` (404). Changed to `href="/"`; T-19 passes locally and on the deployed site. (In exchange 4 bolt had itself decided to keep this link relative, this review corrected its own earlier decision.) |
| R3 | If IntersectionObserver is unavailable, `html.js .reveal` content stays hidden; optional chaining breaks old browsers (Medium) | **Accepted** | Added feature detection that reveals all sections immediately; removed optional chaining (ES2017). |
| R4 | Validation errors not announced: add `role="alert"`/`aria-live` to each error span and focus the first invalid input (Low) | **Corrected** | Putting `role="alert"` on three spans makes screen readers read all errors at once and again on every keystroke. Implemented the second half only: focus moves to the first invalid field, whose error is announced through `aria-describedby`; the form status stays a single polite live region. axe-core: 0 violations. |
| R5 | HTTPS redirect builds the target from `%{HTTP_HOST}` (Host-header trust) (Medium, deployment-dependent) | **Accepted** | Redirect now targets the fixed host `https://nuray-mukhambet.freedev.app`, with an extra `X-Forwarded-Proto` condition to avoid redirect loops behind the host's proxy. |
| R6 | Language selector `aria-label` always English (Low) | **Accepted** | New key `a11y.langLabel` in all three languages; group has `role="group"`. |
| R7 | `og:image` points to bolt's default image (Low) | **Accepted** | Tag was injected by bolt and unrelated to the site; removed (also removes an external request). |
| R8 | Duplicated header/footer markup can drift (Low) | **Corrected** | Instead of a runtime include (would need JS or PHP and break the no-JS fallback), pages are generated from one template by `tools/build_pages.py`, and test T-17 fails if any page's header/footer differs. |
| R9 | Preview server `npx --yes serve` not pinned (Low) | **Rejected** | `package.json` is only for bolt's preview and is not deployed or used in production; the documented local preview is `python3 -m http.server`, which needs no download. Pinning would add a dependency without improving the shipped site. |
| - | Content check: subject descriptions are summaries, not official syllabi; © year not owner-confirmed | **Accepted (partly)** | Descriptions rewritten to be specific and checked by the author against her courses; the year is now generated by JS. |
| - | **Missed by the agent:** `fields.every(validate)` stops at the first invalid field (found by T-08) | Author finding | Shows why agent reviews must be combined with tests. Fixed with `FIELDS.map(validate)`. |

Summary: 6 accepted, 2 corrected, 1 rejected (+ 1 important defect the agent missed).

## 7.3 Independent second review (another AI assistant, after release v1.0.0)
To check the work with a reviewer that had not produced it, the author asked a different AI assistant to review the submission package. Findings and decisions:

| Finding | Decision | Action |
|---|---|---|
| Logo `aria-label="Nuray Mukhambet, home"` stays English after switching language (medium) | Accepted | Translated through `nav.brand` (D-13) |
| "Message from" / "From:" in the generated email are not translated (low) | Accepted | `contact.mailSubject`, `contact.mailFrom` (D-14) |
| T-09 can pass because the email address is in the status message even if no mailto URL is produced (medium) | Accepted | T-09 now captures the real navigation and checks recipient, subject and body (D-15) |
| T-14 may sum page weight before all response bodies are read (low) | Accepted | Waits for all bodies with `Promise.all` |
| No `package-lock.json` for test dependencies (low) | Accepted | `tests/package-lock.json` committed |
| Report mentions `site-v1.0.0.zip`, which is not in the submission archive (low) | Accepted | Release zip `site-v1.0.1.zip` attached to the GitHub release; the report now names it correctly |
| "The site uses no cookies" is too absolute, because the host's browser check may set a cookie | Accepted | Privacy statement in all three languages and all documents changed to: the site itself uses no analytics, tracking or advertising cookies; the hosting provider may use essential technical cookies for security |
| AI Evidence for Claude exchanges gave a summary instead of the complete response | Accepted | 03_AI_Evidence now contains the complete session transcript for exchanges 3 and 6 |

All findings were verified by the author before being applied; the result is release v1.0.1 (19/19 tests).

## 7.4 Design review by bolt.new (Plan mode, 3 Dec 2026), findings and decisions
Reviewer: bolt.new agent in Plan mode (no code changes), prompt and complete response as screenshots in `docs/ai-evidence/screenshots/20_*` and `21_*`. Every point was compared with the v1.1.0 draft and with the owner-confirmed facts before deciding.

| # | Suggestion | Decision | Reason / evidence |
|---|---|---|---|
| G1 | Palette: ink #16232E (15.98:1), muted #53616D (6.37:1), petrol accent #0B5C73 (7.52:1), soft background #F4F7F8 | **Accepted** | Same direction as the draft, slightly stronger contrast; values copied into `:root` |
| G2 | Gold focus/highlight #A46100 (4.90:1) | **Accepted** | The draft's focus ring #E1A82B had only about 2:1 contrast on white (defect D-16) |
| G3 | Serif headings (Noto Serif) for an editorial, professional look; self-host WOFF2 with Kazakh letters | **Accepted** | Headings now use Noto Serif; Kazakh letters are a 5 KB subset; checked in the Kazakh screenshots |
| G4 | Home: experience preview, short goal statement, footer privacy link | **Accepted** | "Work and leadership" section on Home; the 2028 business-analyst plan added to the intro; Privacy link in the footer |
| G5 | Body font Noto Sans and a fixed px type scale | **Corrected** | Kept Inter for body text (already self-hosted with Kazakh glyphs, smaller); used the suggested sizes as `clamp()` ranges so they scale between mobile and desktop |
| G6 | Key-facts strip with SAT 1510 | **Corrected** | SAT is a school-level test and works against the teacher's remark; the strip shows the degree, projects, IELTS and the UNICEF award, and SAT stays on the Experience page under honours |
| G7 | Language switcher repeated in the footer | **Rejected** | The header switcher is on every page already; a second control adds noise and would change the shared footer checked by T-17 |
| G8 | Contact page should show "availability" | **Rejected** | Availability is not an owner-confirmed fact; the do-not-invent rule (R-03) applies |

Summary: 4 accepted, 2 corrected, 2 rejected. Like the code review in 7.2, the design review was useful for things the tests do not see (visual hierarchy, contrast of the focus ring) but also proposed content that would have broken the factual baseline.

