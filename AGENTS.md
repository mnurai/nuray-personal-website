# AGENTS.md, instructions for AI coding agents

This file tells any AI assistant (bolt.new, Claude, Copilot, …) how to work on this repository.

## Scope
Static, trilingual (Kazakh `kk`, Russian `ru`, English `en`) personal website of **Nuray Mukhambet** (KBTU, Information Systems).
Pages: `index.html` (home: positioning, key facts, projects, experience preview, future plans), `education.html`, `activities.html` (labelled "Experience"), `projects.html` (case studies), `contact.html`, `404.html`.
Fonts: `fonts/` holds self-hosted Inter and Noto Serif subsets with their OFL licences; never load fonts from a CDN.
Out of scope: backend, database, authentication, analytics, cookies, CSS/JS frameworks, build tools.

## Repository map
```
index.html … contact.html, 404.html   pages (semantic HTML, English fallback text)
css/style.css                          all styles; CSS custom properties in :root; mobile-first
js/i18n/{kk,ru,en}.js                  content dictionaries: window.I18N.<lang> = { nested keys }
js/i18n.js                             language engine (resolve, render, switch, t())
js/main.js                             mobile menu, active nav link, reveal animation, footer year
js/contact.js                          contact form validation + mailto
assets/                                images (compressed, < 150 KB each)
.htaccess                              HTTPS redirect, ErrorDocument 404, UTF-8
docs/                                  requirements, design, diagrams (Mermaid), wireframes
tests/run-tests.js                     automated Playwright + axe-core test suite (19 tests)
tools/build_pages.py                   generates all pages from one header/footer template
```

## Commands
| Task | Command |
|---|---|
| Local preview | `python3 -m http.server 5173` |
| Regenerate pages | `python3 tools/build_pages.py .` (never edit the shared header in one page only) |
| Run tests | `cd tests && npm install && node run-tests.js .. local` |
| Syntax check | `for f in js/*.js js/i18n/*.js; do node --check $f; done` |
| Deploy | Zip everything except `docs/`, `tests/`, `tools/`, `package.json`, `*.md`, `LICENSE`; InfinityFree File Manager → htdocs → Upload & Extract |

## Conventions
- **Content never lives in JS logic or CSS.** Every visible string has a key in all three dictionaries; keys are identical across `kk.js`, `ru.js`, `en.js`. HTML keeps the English text as no-JS fallback.
- Mark translatable elements with `data-i18n="section.key"`; attributes with `data-i18n-attr="attr:key"` (space-separated pairs).
- Insert text only with `textContent` / `setAttribute`, never `innerHTML` with dictionary or user data.
- Internal links are **relative with `.html`** (`education.html`), because Apache on InfinityFree has no extensionless rewrites.
- External links: `target="_blank" rel="noopener noreferrer"`.
- Readable, commented code (no minified source). 2-space indent. ES2017, no dependencies.
- Respect `prefers-reduced-motion`; content must be visible without JavaScript.
- Do not invent facts. Only facts listed in `docs/content_facts.md` / `docs/T2_content_privacy.md` may be published. Never publish phone, address, student ID, grades or documents.

## Acceptance criteria (must stay green)
AC-01 … AC-10 in `docs/T1_requirements.md`. Run `tests/run-tests.js`, all tests must pass before a commit to `main`.
