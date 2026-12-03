# T6. Testing, security and quality

## 6.1 Test approach
- **Automated:** `tests/run-tests.js` (Playwright/Chromium + axe-core 4.10), 19 tests, run against an Apache-like static server (no extensionless rewrites, custom 404) so results match InfinityFree. HTML validated with `html-validate` (recommended rules), JS syntax with `node --check`.
- **Deployed-site checks:** executed in Chrome on https://nuray-mukhambet.freedev.app (status of every page/asset, language switching, form validation, nested 404, HTTPS, UTF-8, Kazakh characters), screenshots in `docs/ai-evidence/screenshots/1x_*`.
- **Manual user testing:** classmate Kairat Daniyarbekov, iPhone 15 / Safari, 9-step checklist, two rounds (prototype and final) plus a third check of the redesigned v1.1.0.
- **Browser compatibility:** Chromium (automated), Chrome desktop (deployed), Safari iOS (manual tester). Firefox and Edge were not tested (no Firefox/WebKit engine in the test environment; Edge was not available to the author), so NFR-08 is recorded as partially verified.

## 6.2 Test results across releases
| ID | Test | v1 (bolt) | v3 (bolt debug) | Final (local) | Final (deployed) |
|---|---|---|---|---|---|
| T-01 | Navigation links resolve on every page | FAIL (/education 404) | PASS | PASS | PASS (all 5 pages + 9 assets = 200) |
| T-02 | Language switch on all pages updates lang/title/aria-pressed | PASS | PASS | PASS | PASS (Рус on Education, screenshot 11) |
| T-03 | Language persists between pages | PASS | PASS | PASS | PASS |
| T-04 | `?lang=ru` selects Russian | PASS | PASS | PASS | PASS |
| T-05 | Key parity KK/RU/EN, no empty/undefined keys | PASS (78 keys) | PASS | PASS (111 keys; 157 in v1.1.0) | n/a (static) |
| T-06 | No horizontal scroll 320-1920 px (Kazakh) | PASS | PASS | PASS | PASS (manual, iPhone) |
| T-07 | Mobile menu: hidden, opens (aria-expanded), Escape closes | FAIL (Escape) | PASS | PASS | PASS (manual) |
| T-08 | 3 localized validation errors + aria-invalid in KK/RU/EN | FAIL (no aria-invalid) | FAIL (only first field validated, regression) | PASS | PASS (screenshot 12) |
| T-09 | Valid form → exact mailto URL captured (recipient, decoded subject and body), status message, no HTML injection | PASS* | PASS* | PASS | PASS (manual) |
| T-10 | axe-core WCAG 2.1 A/AA: 0 violations on 6 pages | PASS | PASS | PASS | - |
| T-11 | Skip link is first focus target, visible focus | PASS | PASS | PASS | - |
| T-12 | `rel="noopener noreferrer"`, all images have alt | FAIL (no noreferrer) | PASS | PASS | - |
| T-13 | Unknown URL → HTTP 404 custom page | PASS | PASS | PASS | PASS |
| T-14 | Page < 500 KB, UTF-8, no JS errors | PASS | PASS | PASS (max ≈ 150 KB; v1.1.0 max ≈ 312 KB with all fonts) | PASS (UTF-8) |
| T-15 | prefers-reduced-motion shows content | PASS | PASS | PASS | - |
| T-16 | Content visible without JavaScript | FAIL (opacity 0) | PASS | PASS | - |
| T-17 | Header/nav/footer identical on all pages | - | - | PASS | - |
| T-18 | In-place language switch (no reload, scroll kept, clean URL) | - | - | PASS | PASS |
| T-19 | Nested missing URL → styled 404, working Home link, language switcher | - | FAIL (relative link) | PASS | PASS (screenshot 13) |
| **Total** | | **11/16** | **15/16 (+T-19 fail)** | **19/19** | all executed checks pass |

\* In v1 and v3, T-09 only checked that the email address appeared in the status message (weak oracle, found by an independent AI review, see T7 7.3). Since v1.0.1 the test captures the real `mailto:` navigation through the Chrome DevTools Protocol and checks recipient, subject and body.

**Regression run for v1.1.0 (3 Dec 2026):** after the professional redesign the full suite was run again on the new pages: 19/19 PASS, 0 axe-core violations, html-validate 0 errors (`tests/results-v1.1.json`). The same suite run against the deployed site (https://nuray-mukhambet.freedev.app, 3 Dec 2026) gave 18/19: T-16 (page without JavaScript) cannot be checked there, because InfinityFree's own browser check needs JavaScript before any page is served (see 8.3); T-16 passes locally.

Additional automated checks (final): `html-validate` 0 errors on 6 pages; `node --check` OK for 7 JS files.

## 6.3 Requirements traceability
| AC | Requirement(s) | Tests | Result |
|---|---|---|---|
| AC-01 Home shows name, photo + alt, intro, links | FR-01 | T-01, T-12, manual MT-01/02 | Pass |
| AC-02 Switch language changes all text, title, lang | FR-02, FR-13 | T-02, T-05, T-18 | Pass |
| AC-03 Language remembered across pages/reloads | FR-03 | T-03, T-04 | Pass |
| AC-04 Education shows KBTU, SITE, major, year, NIS, ≥6 subjects with descriptions | FR-04, FR-05 | T-05 (keys), manual content check vs content inventory | Pass (after v3 + author fixes) |
| AC-05 Projects show description, role, tech, safe links in new tab | FR-07, NFR-05 | T-12, manual | Pass |
| AC-06 Invalid form → localized error, nothing sent | FR-08 | T-08 | Pass |
| AC-07 Valid form → mail app to n_mukhambet@kbtu.kz + confirmation | FR-09, FR-10 | T-09 | Pass |
| AC-08 375 px: no horizontal scroll, menu button, readable | NFR-01, FR-11 | T-06, T-07, manual (iPhone 15) | Pass |
| AC-09 Keyboard: skip link, visible focus, labelled controls | NFR-03 | T-10, T-11 | Pass |
| AC-10 Unknown URL → helpful 404 | FR-12 | T-13, T-19 | Pass |
| - | NFR-04 Privacy | content check against T2 classification | Pass |
| - | NFR-06 Performance | T-14 | Pass |
| - | NFR-07 Maintainability | T-05, T-17, readable code | Pass |
| - | NFR-08 Compatibility / reduced motion | T-15, T-16, manual Safari | Partially verified (Chromium, Chrome, Safari iOS; Firefox and Edge not tested) |
| - | NFR-09 Encoding | T-14, deployed screenshots | Pass |

## 6.4 Defect log
| ID | Found by | Description | Root cause | Fix | Verified |
|---|---|---|---|---|---|
| D-01 | T-01, deployed check, manual MT-01 | All pages except Home → 404 on InfinityFree | Code exported from bolt.host whose Netlify "pretty URLs" rewrote links to `/education` | Export unmodified source; `.html` links | T-01 local + deployed |
| D-02 | T-16 | Content invisible without JS | `.reveal{opacity:0}` always applied | Hide only under `html.js` | T-16 |
| D-03 | T-07 | Escape does not close menu | Missing handler | keydown handler, focus returns to button | T-07 |
| D-04 | T-08 | No aria-invalid/aria-describedby | Missing attributes | Added | T-08 |
| D-05 | T-12 | `noreferrer` missing | Generated as `rel="noopener"` | Added | T-12 |
| D-06 | Author review | localStorage without try/catch | - | Wrapped | Code review |
| D-07 | T-08 (v3) | Only first invalid field shows error | `fields.every(validate)` short-circuits (regression introduced by AI fix) | `FIELDS.map(validate)` | T-08 |
| D-08 | Agentic review R2, T-19 | 404 Home link relative → broken on nested URLs | bolt kept it relative in v3 | `href="/"`, absolute assets in 404 | T-19 local + deployed |
| D-09 | Agentic review R1 | 404 page had no language switcher / navigation | - | Shared header added | T-19 |
| D-10 | Deployed check | Browser served old cached JS after redeploy | No cache headers | `Cache-Control: no-cache` for html/css/js | Hard reload + headers |
| D-11 | Author review | Wrong school name, Kazakh grammar errors | AI repeated input / machine translation | Corrected (T5) | Manual |
| D-13 | Independent AI review | Logo `aria-label` stayed English after switching language | Hard-coded attribute | New key `nav.brand` via `data-i18n-attr` | T-05, manual |
| D-14 | Independent AI review | "Message from" / "From:" in the generated email not translated | Strings in JS | Keys `contact.mailSubject`, `contact.mailFrom` | T-09 |
| D-15 | Independent AI review | T-09 could pass without a real mailto URL; T-14 summed sizes before all bodies loaded | Weak test oracles | CDP navigation capture; `Promise.all` over bodies | Test rerun 19/19 |
| D-12 | bolt Publish | Preview and publish failed (no package.json) | Generator omitted it | Added preview/build script (dev only) | bolt publish OK |
| D-16 | bolt.new design review (03_AI_Evidence, exchange 7) | Keyboard focus ring `#e1a82b` had only about 2:1 contrast against white (below the 3:1 non-text contrast guideline) | Colour chosen for looks, not checked | Focus colour `#a46100` (4.90:1) | T-11, manual |

## 6.5 Manual user testing
**Round 1, prototype v1 (30 Nov 2026), Kairat Daniyarbekov, iPhone 15 / Safari:** (1) every page except Home showed "not found" → D-01; (2) suggested putting all information on the Home page with scroll buttons → partly accepted: Home now has an overview with 4 section cards (pages kept separate for per-page titles and languages); (3) asked for more detailed information → subject descriptions, roles in projects, olympiad level, UNICEF details added.

**Round 2, final release v1.0.1 (1 Dec 2026), same tester and device:** all 9 checklist steps passed. Tester's feedback: "Everything is good and works correctly" (navigation from every page, three languages, form validation and mail app, external links, 404). No new defects.

**Round 3, redesigned release v1.1.0 (3 Dec 2026), same tester, on the deployed site:** checked the new version after the professional redesign. Tester's feedback (translated): "Everything works well, and it is great that the design has changed a bit." No new defects.

## 6.6 Security and dependability review
| Area | Status |
|---|---|
| HTTPS | Served over HTTPS (freedev.app is on the HSTS preload list; `.htaccess` also redirects HTTP → `https://nuray-mukhambet.freedev.app`, using a fixed host instead of the Host header, review R5) |
| Input validation | Required fields, email pattern, max lengths (100/254/2000), client-side only, acceptable because no data reaches a server; values URL-encoded into `mailto:` |
| XSS | All text inserted with `textContent`/`setAttribute`; no `innerHTML`, no `eval`; T-09 injects `<script>` into the name field without effect |
| Secrets | None in the repository (no keys, no FTP credentials); hosting password never committed or submitted |
| Authentication | Not implemented (no protected content), no attack surface |
| Headers | `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `X-Frame-Options: SAMEORIGIN`, `Permissions-Policy`, `Options -Indexes` |
| Graceful failure | No-JS → English content and visible navigation; blocked localStorage → language not remembered but site works; missing translation key → English fallback + console warning; old browsers without IntersectionObserver → content shown immediately; unknown URL → styled 404 |
| Backup | Source in GitHub (public) + bolt.new project + GitHub releases v1.0.1 (with `site-v1.0.1.zip`) and v1.1.0 (tag of the final commit) |
| Privacy | No analytics, tracking scripts or advertising cookies from the site; only `localStorage["lang"]`. InfinityFree's browser check may set an essential security cookie (outside the site's control) |
