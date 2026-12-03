# T3. Software Design and UML

## 3.1 Sitemap (v1.1.0)
```
/ (index.html) ── Home: positioning, key facts, focus areas, recent projects, experience preview, future plan
├── education.html ── KBTU (degree, school, dates), NIS, completed coursework
├── activities.html ── "Experience": work, volunteering, honours, beyond work (hobbies)
├── projects.html ── case studies (overview, role, stack, link) and skills
├── contact.html ── email, GitHub, contact form, privacy statement
└── 404.html ── error page (served by .htaccess ErrorDocument)
Every page: header (NM mark + name, nav, language switcher KK|RU|EN), main, footer (name, email, contact, privacy, GitHub).
```
Diagram source: `docs/diagrams/sitemap.mmd`. The file name `activities.html` is kept so that links and tests stay stable; its navigation label is "Experience".

## 3.2 Low-fidelity wireframes
Iteration 1 wireframes (`docs/wireframes/wireframe-desktop.png`, `wireframe-mobile.png`) were used for the first version. After the teacher's feedback the layout was redesigned; the v1.1.0 wireframes are `docs/wireframes/wireframe-v1.1-desktop.png` and `wireframe-v1.1-mobile.png` (rendered from `wireframes-v1.1.html`). Desktop is > 760 px, mobile is ≤ 760 px.

```
DESKTOP (v1.1.0)                                   MOBILE (v1.1.0)
+--------------------------------------------+     +--------------------+
| [NM] Nuray Mukhambet  Home Edu Exp Proj Contact [Қаз|Рус|Eng] | | [NM]  [≡] [Қаз|Рус|Eng] |
+--------------------------------------------+     +--------------------+
| EYEBROW                          [portrait] |     | EYEBROW            |
| Name (serif)                                |     | Name (serif)       |
| Positioning + intro + future plan           |     | Positioning, intro |
| [View case studies] [Get in touch]          |     | [buttons]          |
+--------------------------------------------+     | [portrait]         |
| 2024-2028 | 3 projects | IELTS 7.5 | 2023   |     | facts 2 x 2        |
+--------------------------------------------+     +--------------------+
| Focus areas: 01 | 02 | 03                   |     | 01 / 02 / 03       |
| Recent projects (rows: title, type, text)   |     | project rows       |
| Work and leadership (rows)                  |     | experience rows    |
| [dark band] Let's talk        [Contact me]  |     | Let's talk         |
| footer: name · email · Contact · Privacy · GitHub | | footer        |
+--------------------------------------------+     +--------------------+
```

## 3.3 Architecture
- **Type:** static multi-page website (HTML5 + CSS3 + vanilla JavaScript ES2017). No framework, no build step, no backend, no database. Deployable by copying the `site/` folder to InfinityFree `htdocs/`.
- **Pages:** each page is a semantic HTML file (`header`, `nav`, `main`, `section`, `footer`) with the same header/footer markup. English text is written in the HTML as a no-JS fallback.
- **Content layer:** `js/i18n/en.js`, `ru.js`, `kk.js`, each defines `window.I18N.<lang> = { key: "text" }` with identical keys (content separated from presentation).
- **Logic layer:** `js/i18n.js` (language engine), `js/main.js` (mobile menu, active nav link, scroll animations, current year), `js/contact.js` (form validation + mailto).
- **Presentation layer:** `css/style.css` with CSS custom properties (colours, spacing, fonts), mobile-first media queries; self-hosted fonts in `fonts/` (Inter for text, Noto Serif for headings; Kazakh letters are a separate small subset loaded only when needed through `unicode-range`).
- **Server config:** `.htaccess` → force HTTPS, `ErrorDocument 404 /404.html`, UTF-8 default charset, basic security headers.

## 3.4 Navigation
A single top navigation bar with 5 links appears on every page; the current page is marked with `aria-current="page"`. On screens of 760 px or less the links collapse behind a menu button (`aria-expanded`, `aria-controls`). On desktop every page is 1 click from every other page; on mobile it takes 2 taps (open menu, choose link). The footer repeats GitHub and email links.

## 3.5 Language-switching mechanism
1. On load, `i18n.js` resolves language: `?lang=` URL parameter → `localStorage.lang` → browser `navigator.language` (kk/ru) → default `en`.
2. It sets `<html lang>`, replaces `textContent` of every element with `data-i18n="key"`, attribute values with `data-i18n-attr="placeholder:key"`, `document.title` (`data-i18n-title`) and meta description.
3. Language buttons (`button[data-lang]`) call `setLanguage(lang)`, which saves to localStorage, re-renders in place (no reload, user stays on the same page/scroll position) and updates `aria-pressed`.
4. Missing keys fall back to English and log a console warning (graceful failure).
Text is inserted with `textContent` (never `innerHTML`) to avoid script injection.

## 3.6 Storage approach
No server storage. The only client storage is `localStorage["lang"]`. Contact-form data is never stored; it is passed to the visitor's mail client via a `mailto:` URL with `encodeURIComponent`.

## 3.7 UML diagrams (editable Mermaid source in `docs/diagrams/`)
**Sequence diagram, switching language** (`sequence-language.mmd`)
```mermaid
sequenceDiagram
    actor V as Visitor
    participant B as Browser (page)
    participant I as i18n.js
    participant D as Dictionary (kk.js/ru.js/en.js)
    participant S as localStorage
    V->>B: Opens education.html
    B->>I: DOMContentLoaded → init()
    I->>S: getItem("lang")
    S-->>I: "ru"
    I->>D: I18N["ru"]
    D-->>I: key → text map
    I->>B: set html lang, textContent, title
    V->>B: Clicks "Қазақша"
    B->>I: setLanguage("kk")
    I->>S: setItem("lang","kk")
    I->>D: I18N["kk"]
    I->>B: re-render all [data-i18n] in place
    B-->>V: Same page now in Kazakh
```

**Component / class diagram** (`components.mmd`)
```mermaid
classDiagram
    class Page {
      +header
      +nav
      +main
      +footer
      +data-i18n attributes
    }
    class I18n {
      -current: string
      -supported: [kk, ru, en]
      +init()
      +resolveLanguage(): string
      +setLanguage(lang)
      +t(key): string
      +render()
    }
    class Dictionary {
      +kk: Map
      +ru: Map
      +en: Map
    }
    class Main {
      +initMenu()
      +markActiveLink()
      +initReveal()
    }
    class ContactForm {
      +validate(): bool
      +showError(field, key)
      +buildMailto(): string
      +submit(e)
    }
    class StyleSheet
    class Htaccess {
      +forceHttps
      +errorDocument404
    }
    Page --> I18n : uses
    Page --> Main : uses
    Page --> StyleSheet : styled by
    I18n --> Dictionary : reads
    ContactForm --> I18n : t() for messages
    Htaccess ..> Page : serves
```

## 3.8 Design decisions and trade-offs
| ID | Decision | Alternatives | Trade-off |
|---|---|---|---|
| DD-01 | Client-side i18n with one dictionary file per language and `data-i18n` keys | (a) Three copies of every page in `/kk/ /ru/ /en/`; (b) PHP-based i18n | + one HTML structure, consistent across languages, easy to add a language, instant switch without reload. − Search engines and no-JS users see the English fallback only; text is not in the HTML source for KK/RU. |
| DD-02 | Plain HTML/CSS/JS, no framework, no build step | React/Vite (bolt default), Bootstrap/Tailwind | + tiny pages, upload directly to InfinityFree, no dependencies to audit. − Header/footer markup repeated on 6 pages (accepted; documented in AGENTS.md). |
| DD-03 | Contact form opens `mailto:` instead of server-side sending | PHP `mail()` (disabled on InfinityFree free plan), third-party form service (Formspree) | + no secrets, no third-party data processor, no spam endpoint. − Requires a mail client on the visitor's device; email address is visible. |
| DD-04 | No authentication | Login area for private photos | + no attack surface; brief says cosmetic login gets no credit and no sensitive content needs protection. − No private area. |
| DD-05 | Self-hosted open-licence fonts (Inter + Noto Serif) instead of the system font stack (v1.1.0) | System fonts; Google Fonts CDN | + consistent professional typography on every device, Kazakh glyphs guaranteed, no third-party request (privacy statement stays true). − About 130 KB of font files (subset; Kazakh glyphs only about 9 KB), still within the 500 KB page budget. |
| DD-06 | Keep `activities.html` as the file name but label the page "Experience" (v1.1.0) | Rename to `experience.html` | + no broken links, bookmarks or tests; − file name and label differ (documented here and in AGENTS.md). |

## 3.9 Reuse and licences
| Component | Source | Licence |
|---|---|---|
| Own HTML/CSS/JS (generated with bolt.new, edited by author) | this repo | MIT (see LICENSE) |
| Inter (variable, Latin/Cyrillic + Kazakh subset) | @fontsource-variable/inter (rsms/inter) | SIL OFL 1.1 (`fonts/Inter-OFL.txt`) |
| Noto Serif (variable, Latin/Cyrillic + Kazakh subset) | @fontsource-variable/noto-serif (Google Noto) | SIL OFL 1.1 (`fonts/NotoSerif-OFL.txt`) |
| Inline SVG icons (GitHub, mail, arrow) | drawn as simple paths for this site; GitHub mark shape follows GitHub logo guidelines for linking to profile | used only as link icon |
| Mermaid (for rendering diagrams in docs only) | mermaid-js | MIT |
No npm runtime dependencies ship to production.
