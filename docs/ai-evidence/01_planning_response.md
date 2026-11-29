Tool: bolt.new (Plan mode, "Standard" model setting) · Date: 2026-11-29 · Project: "Personal Website Planning" (sb1-tocwrfmf) · Tokens used: ~45K (198K → 153K monthly remaining)

Thoughts
Listed files
/home/project

Your project directory is empty, so this is a clean greenfield plan. Here is a focused review of your requirements and design.

1. File / Folder Structure

/
├── index.html (Home + future plans)
├── education.html
├── activities.html
├── projects.html
├── contact.html
├── 404.html
├── .htaccess
├── css/
│ └── style.css
├── js/
│ ├── i18n.js (language engine)
│ ├── main.js (menu, active link, reveal animations)
│ ├── contact.js (validation + mailto)
│ └── i18n/
│ ├── kk.js
│ ├── ru.js
│ └── en.js
├── assets/
│ └── (images, favicon, og-image if any)
└── robots.txt (optional)

Notes:

Keep assets/ only if you actually add images; an empty folder adds nothing. favicons and OG images count toward your 500 KB budget.
A README.md is not required by the assignment but helps the grader; optional.

2. Implementation Order

.htaccess first (HTTPS redirect, ErrorDocument 404 /404.html, AddDefaultCharset UTF-8). Verify 404 routing actually works on InfinityFree before building the page.
css/style.css with CSS variables, mobile-first layout, skip-link, focus styles, reduced-motion handling. Get the visual system right once.
index.html as the template: head meta, skip link, header with nav + language selector, main, footer. Duplicate it for the other 4 pages.
js/i18n/kk.js, ru.js, en.js with the full key set, then js/i18n.js (apply translations, read ?lang=, fallback to localStorage, then browser language, then en).
js/main.js: mobile menu toggle, active-link highlight, reveal-on-scroll.
contact.html + js/contact.js: validation in the active language, success path opens mailto:.
404.html last, once routing is confirmed.
Final pass: total page weight check, contrast check, keyboard-only walkthrough, Lighthouse/a11y quick check.

3. Risks and Gaps in Your Requirements

404 routing on InfinityFree is the biggest unknown. Free Apache hosting sometimes restricts ErrorDocument or serves its own branded 404. Test .htaccess 404 handling early; if it fails, your custom 404 may never appear and you'll need a fallback (e.g., a soft 404 link on each page). This is the single highest-risk item.
mailto: as the "success" path is weak. It depends on the visitor having a mail client configured (common on desktop, rare on mobile browsers). On failure the user gets nothing. Consider at least showing an in-page confirmation message and offering the raw email address as a fallback, not only opening the mail client.
Client-side validation is cosmetic only. Since there is no server, validation can be bypassed. Fine for an assignment, but state this assumption explicitly in your report so the grader doesn't flag it as a security gap.
?lang= and localStorage interaction is unspecified. Decide the precedence rule now (recommend: ?lang= wins for that visit and also writes to localStorage; otherwise localStorage; otherwise navigator.language; otherwise en). Without a fixed rule you'll get inconsistent behavior on shared links.
No SEO/Open Graph per language. You mention translated <title> and meta description, but og:title/og:description and <link rel="canonical"> per language are not listed. If the assignment scores SEO, add them.
Accessibility "WCAG AA basics" needs a concrete list. "Basics" is vague. Pin it to: skip link, visible focus, labeled inputs, alt text, aria-current on active nav, aria-expanded on the menu button, 4.5:1 contrast, lang attribute, reduced-motion. That list is gradable.
No favicon / touch icon mentioned. Minor, but a missing favicon shows as a 404 in dev tools and looks unfinished.
Reveal animations + reduced-motion must be paired. Make sure prefers-reduced-motion: reduce disables both the reveal and any transitions, not just the scroll trigger.
Page-weight budget (500 KB) is per page, not total — confirm that's the intent, and remember translation JS loads on every page.

4. What Will Not Work on InfinityFree Free Static Hosting

PHP mail() is disabled — you already account for this with mailto:. Good, but see the mailto: weakness above.
No server-side form handling — so no saved submissions, no spam filtering, no receipts. If the assignment expects "the form stores data," that will not work here. (A Bolt Database is available in this environment, but using it would require client-side writes to the database from the browser, which has its own security implications and would not match your "no server / static only" framing — worth confirming with your instructor before adding it.)
ErrorDocument may be restricted — see the 404 risk above.
Server-side redirects / rewrite rules beyond basic ErrorDocument and HTTPS forcing can be blocked on free plans; keep .htaccess minimal.
Large or hotlinked assets may hit bandwidth/inode limits on the free tier; keep images small and self-hosted.
No Node, no build step — your "no npm runtime" constraint already matches this, so nothing to change, just don't accidentally rely on any tooling at deploy time.
Custom domain DNS quirks — not in your requirements, but if you later point a custom domain at InfinityFree, SSL provisioning can be slow; the provided subdomain is more reliable.

Summary

Your architecture is sound and well-suited to the constraints. The two things to resolve before building are the 404 routing uncertainty on InfinityFree and the precedence rule between ?lang= and localStorage. Clarify with your instructor whether the contact form must store data anywhere — if yes, the static-only plan won't satisfy that requirement and you'd need to reconsider the stack.

Shall I refine any section, or would you like me to expand this into a fuller implementation plan you can switch to build mode to execute?
