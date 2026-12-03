# T4. Vibe-coded implementation

## 4.1 Tools
| Tool | Used for | Model (when visible) |
|---|---|---|
| bolt.new (free plan) | Planning, first implementation, debugging, agentic code review | "Standard" model setting; the underlying model name is not shown in the bolt UI |
| Claude in Cowork (Anthropic) | Test-suite generation, refactoring, translation review support, documentation drafting | claude-opus-5-5 |
| GitHub (web interface) | Repository, commits, release tag | - |
| InfinityFree File Manager | Deployment (Upload & Extract) | - |

## 4.2 Initial prompt and first usable output
The exact initial build prompt is reproduced in `docs/ai-evidence/02_implementation.txt` (and in 03_AI_Evidence.pdf, exchange 2). It was preceded by a planning prompt (exchange 1) containing the requirements and design from T1-T3 (context engineering: scope, constraints, file map, requirement IDs, content facts).

The first usable output (bolt.new "Version 1", 29 Nov 2026 19:34) contained 6 HTML pages, `css/style.css`, `js/i18n.js`, `js/main.js`, `js/contact.js`, three dictionaries, `.htaccess`, `favicon.svg`. It is preserved in the first five commits of the repository.

**Important note on the first commits.** Because the GitHub integration of bolt would have required write access to *all* of the author's repositories, the code was exported from bolt's public hosting (bolt.host). Later it turned out that bolt.host (a Netlify-based host) post-processes HTML with "pretty URLs": it rewrote `href="education.html"` into `href='/education'`. The v1 HTML in the repository therefore contains these rewritten links, which broke navigation on InfinityFree (defect D-01). The real bolt source used `.html` links. From v3 on, the HTML was exported unmodified (copied as `.txt` files, which the host does not rewrite). Lesson: export source from the editor, not from a deployed build.

## 4.3 Repository
- GitHub: https://github.com/mnurai/nuray-personal-website (public, MIT licence for code)
- Vibe-coding platform project: bolt.new project "Personal Website Planning", https://bolt.new/p/73308509 (internal id sb1-tocwrfmf), published preview https://personal-website-pla-yf6e.bolt.host
- `README.md` (overview, structure, commands, deployment), `AGENTS.md` (scope, repository map, commands, conventions, acceptance criteria), instructions for any AI agent.
- Meaningful commits in four stages: bolt v1 → docs/tests/evidence → bolt v3 (debugging) → refactoring + translation review → release `v1.0.0`.

## 4.4 Inspection of generated code (what was removed or changed)
| Found in generated code | Action |
|---|---|
| All JS and CSS minified on one line despite "keep code commented" | Rewritten as readable, commented code (exchange 6) |
| Bolt-injected `og:image` / `twitter:image` pointing to `https://bolt.new/static/og_default.png` | Removed (external asset unrelated to the site; review R7) |
| `.bolt/` folder, `package-lock.json`, `dist/` build output, preview-only `package.json` | Not shipped to production; only static files are deployed |
| Wrong school name "School of Information Systems and Engineering" (came from the author's own first answer, repeated by AI) | Corrected to "School of Information Technology and Engineering (SITE)" |
| Vague content "olympiads in the History of Kazakhstan", "working as an assistant" | Replaced by owner-confirmed facts (1st place regional 2023; assistant to the CEO, Bridge of Sales) |
| Generic subject descriptions ("Core concepts for writing programs") | Rewritten to be specific to the course content |
| Kazakh grammar errors ("Мухамбеттың"), school-level term "Сыныптан тыс" | Corrected by the author (see T5) |
| `every()` validation stopped at the first invalid field (regression in v3) | Fixed: all fields validated, focus moves to first error |
| No secrets, API keys, trackers or unnecessary packages were found | - |

## 4.5 Final structure
```
index.html, education.html, activities.html, projects.html, contact.html, 404.html
.htaccess                 HTTPS redirect to known host, ErrorDocument 404, UTF-8, security & cache headers
favicon.svg
assets/nuray.jpg          640×800, 102 KB
css/style.css             variables, mobile-first, reduced motion, no-JS fallbacks
js/i18n.js                language engine (resolve → render → setLanguage, in-place switch)
js/main.js                menu, active link, reveal with IntersectionObserver fallback, year
js/contact.js             validation + mailto
js/i18n/{kk,ru,en}.js     157 keys each (v1.1.0)
fonts/                    Inter + Noto Serif (woff2 subsets) and their OFL licences
tools/build_pages.py      generates the 6 pages from one header/footer template
tests/run-tests.js        19 automated tests (Playwright + axe-core)
docs/                     T1-T8 documents, diagrams, wireframes, AI evidence
```

# T5. Three-language experience

## 5.1 Mechanism
- Every visible string, button, validation message, `aria-label`, `alt`, page `<title>` and meta description has a key in `kk.js`, `ru.js`, `en.js` (also the logo's `aria-label` and the subject/sender lines of the generated email); test T-05 checks key parity (157 keys × 3 in v1.1.0; 111 in v1.0.1) and that every `data-i18n` key exists.
- The language switcher (Қаз / Рус / Eng) is present on **all six pages including 404**; switching re-renders the page in place (no reload, same scroll position, T-18), updates `<html lang>`, title, `aria-pressed`, and is remembered (localStorage, T-03). A shared link may use `?lang=kk|ru|en` (T-04).
- UTF-8: `<meta charset="utf-8">`, `AddDefaultCharset UTF-8` in `.htaccess`; Kazakh letters ә ғ қ ң ө ұ ү һ і verified on the deployed site (screenshots 10, 14).
- Each language button carries its own `lang` attribute so screen readers pronounce "Қазақша"/"Русский" correctly.

## 5.2 Author translation review (selected corrections to AI output)
| Key | AI output (bolt v3) | Corrected | Reason |
|---|---|---|---|
| pages.activities.description (kk) | Нұрай Мухамбет**тың** | Нұрай Мухамбет**тің** | Vowel harmony: soft stem requires -тің |
| nav.activities (kk / ru) | Қызмет / Занятия | Белсенділік / Деятельность | "Қызмет" means service/job; "Занятия" means lessons |
| activities.extra (kk) | Сыныптан тыс қызмет | Волонтерлік және жұмыс | "Сыныптан тыс" is a school-pupil term |
| education.subjectsTitle (kk / ru) | Оқылған пәндер / Изученные предметы | Өткен пәндер / Пройденные предметы | Natural academic wording |
| home.location (kk) | KBTU (Қазақ-Британ …) | ҚБТУ (Қазақстан-Британ …) | Official Kazakh name and abbreviation |
| contact.name (kk) | Аты-жөні | Атыңыз | Form asks only a name, not full name |
| projects.private (kk) | жеке репозиторийі | жабық репозиторийі | "жеке" = personal; "жабық" = private/closed |
| contact.privacy (all) | "the owner" (3rd person) | first person ("I publish…") | Consistent voice with the rest of the site |
| home.photoAlt | "in a city at night" | "Portrait … on a waterfront at night" | Describes the image accurately |
Terminology is kept consistent across pages (e.g. Білім/Образование/Education always for the same section).

## 4.6 Professional redesign (iteration 3, release v1.1.0)
After the teacher's feedback ("more professional, high-level, not as a high school student") the site was repositioned as the portfolio of an aspiring business analyst. Facts were not changed; only structure, wording and visuals.

| Area | v1.0.1 | v1.1.0 |
|---|---|---|
| Home | Name, generic interest statement, 4 overview cards, "Future plans" at the bottom | Positioning statement, intro with the 2028 career plan, key-facts strip, three focus areas, recent projects, experience preview, contact band |
| Activities | Three equal lists (achievements, volunteering and work, hobbies) | "Experience": timeline with Bridge of Sales first, UNICEF, Almaty Marathon; honours table; hobbies as one line |
| Education | Two cards and subject definitions ("limits, derivatives and integrals") | Timeline with degree and dates; coursework described as applied competences |
| Projects | Cards with description and stack | Case studies: overview, my role, stack, link; skills grouped into analysis/design and development |
| Visuals | System fonts, plain cards | Inter + Noto Serif (self-hosted), palette and focus colour from the bolt.new design review, sticky header, contact band |

Who did what: Claude drafted the new structure and texts in three languages from `docs/content_facts.md`; bolt.new (Plan mode) reviewed the design and proposed the palette, type pairing and information architecture (03_AI_Evidence, exchange 10); Claude applied the accepted points; the author checked every claim and translation.

