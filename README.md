# Nuray Mukhambet: personal website (TSIS #01)

Professional, trilingual (**Қазақша / Русский / English**) personal website of Nuray Mukhambet, 3rd-year Information Systems student at KBTU. Built through a documented vibe-coding workflow for the KBTU *Software Engineering* course, TSIS #01.

- **Live site:** https://nuray-mukhambet.freedev.app (InfinityFree, HTTPS)
- **Vibe-coding platform:** bolt.new, project "Personal Website Planning": https://bolt.new/p/73308509 (preview: https://personal-website-pla-yf6e.bolt.host)
- **Release:** `v1.1.0` (professional redesign; earlier: `v1.0.1`, `v1.0.0`)

## Features
- 5 pages (Home with positioning, key facts, focus areas, projects, experience preview and future plans; Education; Experience (`activities.html`); Projects as case studies; Contact) + custom 404
- Self-hosted fonts (Inter, Noto Serif; SIL OFL, licences in `fonts/`), Kazakh glyphs included
- Language switch on every page, in place (no reload), remembered in `localStorage`, shareable `?lang=kk|ru|en`
- Translated titles, meta descriptions, `aria-label`s, `alt` text and validation messages (157 keys × 3 languages)
- Responsive 320-1920 px, accessible (skip link, focus styles, labelled controls, WCAG 2.1 AA, 0 axe-core violations), works without JavaScript, respects reduced motion
- Contact form with localized validation that opens the visitor's mail app, no server; the site sets no analytics, tracking or advertising cookies

## Structure
```
*.html                pages (generated from one template by tools/build_pages.py)
css/style.css         styles (CSS variables, mobile-first)
js/i18n.js            language engine
js/main.js            menu, active link, reveal animation
js/contact.js         form validation + mailto
js/i18n/{kk,ru,en}.js content dictionaries
assets/               photo
.htaccess             HTTPS redirect, 404, UTF-8, security + cache headers
docs/                 requirements, privacy review, design, UML (Mermaid), wireframes, testing, AI workflow, deployment, AI evidence
tests/                Playwright + axe-core test suite (19 tests)
tools/                page generator
AGENTS.md             instructions for AI coding agents
```

## Commands
```bash
# local preview
python3 -m http.server 5173            # then open http://localhost:5173

# regenerate pages after changing the shared header/footer
python3 tools/build_pages.py .

# tests (Node 18+)
cd tests && npm install && npx playwright install chromium && node run-tests.js .. local
```

## Deployment
Zip everything except `docs/`, `tests/`, `tools/`, `package.json`, `*.md`, `LICENSE`, then InfinityFree → File Manager → `htdocs` → *Upload & Extract*. Check the public URL afterwards (all pages, three languages, form, 404).

## Development history
1. bolt.new v1 (first usable output), commits "Initial bolt.new version …". Note: the v1 HTML was exported from bolt.host, which rewrote links to extensionless URLs (`/education`); this caused 404s on InfinityFree (defect D-01).
2. Docs, diagrams, wireframes, tests, AI evidence.
3. bolt.new v3 (debugging exchange), fixes for failed tests and confirmed content.
4. Refactoring + agentic-review fixes + author translation review → `v1.0.0`.

## Licence
Code: MIT (see `LICENSE`). Photo and personal text © Nuray Mukhambet. No third-party assets or libraries are shipped.
