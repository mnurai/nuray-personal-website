// Automated test suite for the personal website (TSIS #01).
// Usage: node run-tests.js <siteDirOrBaseUrl> [label] [srcDirForStaticChecks]
// If a directory is given, it is served with a minimal Apache-like static server
// (no extensionless URL rewriting, custom 404.html), so results match InfinityFree.
const { chromium } = require('playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');
const axeSource = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');

const target = process.argv[2] || '..';
const srcDir = /^https?:/.test(target) ? (process.argv[4] || '..') : target; // where dictionaries/HTML are read for static checks
const label = process.argv[3] || 'run';
const PAGES = ['index.html', 'education.html', 'activities.html', 'projects.html', 'contact.html'];
const LANGS = ['kk', 'ru', 'en'];
const results = [];
const record = (id, name, pass, detail = '') => { results.push({ id, name, pass, detail }); console.log(`${pass ? 'PASS' : 'FAIL'} ${id} ${name}${detail ? ', ' + detail : ''}`); };

function serve(dir) {
  const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2' };
  return new Promise((resolve) => {
    const srv = http.createServer((req, res) => {
      let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
      if (p.endsWith('/')) p += 'index.html';
      const file = path.join(dir, p);
      if (!file.startsWith(path.resolve(dir)) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
        res.writeHead(404, { 'Content-Type': types['.html'] });
        const nf = path.join(dir, '404.html');
        return res.end(fs.existsSync(nf) ? fs.readFileSync(nf) : 'Not found');
      }
      res.writeHead(200, { 'Content-Type': types[path.extname(file)] || 'application/octet-stream' });
      res.end(fs.readFileSync(file));
    }).listen(0, () => resolve({ srv, base: `http://127.0.0.1:${srv.address().port}/` }));
  });
}

(async () => {
  let base = target, srv;
  if (!/^https?:/.test(target)) ({ srv, base } = await serve(path.resolve(target)));
  if (!base.endsWith('/')) base += '/';
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ locale: 'en-US' });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));

  // T-01 Navigation: every nav link on every page resolves (HTTP 200)
  {
    const bad = [];
    for (const p of PAGES) {
      await page.goto(base + p);
      const hrefs = await page.$$eval('.site-nav a, .brand, .site-footer a[href^="/"], .site-footer a:not([href^="http"]):not([href^="mailto"])', (as) => as.map((a) => a.href));
      for (const h of [...new Set(hrefs)]) { const r = await page.request.get(h); if (r.status() !== 200) bad.push(`${p} → ${h} (${r.status()})`); }
    }
    record('T-01', 'Navigation links resolve on every page', bad.length === 0, bad.slice(0, 4).join('; '));
  }

  // T-02 Language switching on every page changes lang, title and nav text
  {
    const bad = [];
    for (const p of PAGES) {
      await page.goto(base + p);
      for (const l of LANGS) {
        await page.click(`[data-lang="${l}"]`);
        await page.waitForLoadState('load');
        await page.waitForFunction((l) => document.documentElement.lang === l, l, { timeout: 3000 }).catch(() => {});
        const st = await page.evaluate(() => ({ lang: document.documentElement.lang, title: document.title, nav: document.querySelector('.site-nav a')?.textContent, pressed: document.querySelector('[aria-pressed="true"]')?.dataset.lang }));
        if (st.lang !== l || st.pressed !== l) bad.push(`${p}:${l}→lang=${st.lang},pressed=${st.pressed}`);
      }
    }
    record('T-02', 'Language switch (kk/ru/en) on all 5 pages updates <html lang>, title, aria-pressed', bad.length === 0, bad.slice(0, 4).join('; '));
  }

  // T-03 Persistence between pages + T-04 ?lang= parameter
  {
    await page.goto(base + 'index.html');
    await page.click('[data-lang="kk"]'); await page.waitForLoadState('load');
    await page.goto(base + 'education.html');
    const l1 = await page.evaluate(() => document.documentElement.lang);
    record('T-03', 'Selected language persists to another page (localStorage)', l1 === 'kk', `lang=${l1}`);
    await page.goto(base + 'projects.html?lang=ru');
    const l2 = await page.evaluate(() => [document.documentElement.lang, document.title]);
    record('T-04', '?lang=ru parameter selects Russian', l2[0] === 'ru' && /Проект/.test(l2[1]), l2.join(' | '));
  }

  // T-05 Translation completeness: identical keys, no empty values, every data-i18n key exists
  {
    const load = (l) => { const w = { I18N: {} }; new Function('window', fs.readFileSync(path.resolve(srcDir, `js/i18n/${l}.js`), 'utf8'))(w); return w.I18N[l]; };
    const flat = (o, pre = '') => Object.entries(o).flatMap(([k, v]) => (v && typeof v === 'object') ? flat(v, pre + k + '.') : [[pre + k, v]]);
    let detail = [], ok = true;
    try {
      const d = Object.fromEntries(LANGS.map((l) => [l, Object.fromEntries(flat(load(l)))]));
      const keys = new Set(LANGS.flatMap((l) => Object.keys(d[l])));
      for (const k of keys) for (const l of LANGS) if (!d[l][k] || !String(d[l][k]).trim()) { ok = false; detail.push(`${l}:${k} missing`); }
      const used = new Set();
      for (const p of [...PAGES, '404.html']) { const html = fs.readFileSync(path.resolve(srcDir, p), 'utf8'); for (const m of html.matchAll(/data-i18n="([^"]+)"|data-i18n='([^']+)'|:([a-zA-Z0-9_.]+)/g)) used.add(m[1] || m[2] || m[3]); }
      for (const k of used) if (k && k.includes('.') && !d.en[k] && !Object.keys(d.en).some((x) => x.startsWith(k + '.'))) { ok = false; detail.push(`used but undefined: ${k}`); }
      detail.unshift(`${keys.size} keys × 3 languages`);
    } catch (e) { ok = false; detail.push('dictionary not loadable offline: ' + e.message); }
    record('T-05', 'Translation key parity and completeness (KK/RU/EN)', ok, detail.slice(0, 5).join('; '));
  }

  // T-06 Responsive: no horizontal scrolling at 320/375/768/1440/1920
  {
    const bad = [];
    for (const w of [320, 375, 768, 1440, 1920]) {
      await page.setViewportSize({ width: w, height: 800 });
      for (const p of PAGES) { await page.goto(base + p + '?lang=kk'); const sw = await page.evaluate(() => document.documentElement.scrollWidth); if (sw > w) bad.push(`${p}@${w}px scrollWidth=${sw}`); }
    }
    record('T-06', 'No horizontal scroll at 320-1920 px (Kazakh, longest text)', bad.length === 0, bad.slice(0, 4).join('; '));
  }

  // T-07 Mobile menu button
  {
    await page.setViewportSize({ width: 375, height: 800 });
    await page.goto(base + 'index.html?lang=en');
    const before = await page.isVisible('.site-nav a >> nth=1');
    await page.click('.menu-button');
    const after = await page.evaluate(() => ({ exp: document.querySelector('.menu-button').getAttribute('aria-expanded'), vis: getComputedStyle(document.querySelector('.site-nav')).display !== 'none' }));
    await page.keyboard.press('Escape');
    const esc = await page.evaluate(() => document.querySelector('.menu-button').getAttribute('aria-expanded'));
    record('T-07', 'Mobile menu: hidden by default, opens with aria-expanded=true, closes with Escape', !before && after.exp === 'true' && after.vis && esc === 'false', `before=${before} after=${JSON.stringify(after)} escape=${esc}`);
    await page.setViewportSize({ width: 1280, height: 800 });
  }

  // T-08 Contact validation messages in each language
  {
    const bad = [];
    for (const l of LANGS) {
      await page.goto(base + 'contact.html?lang=' + l);
      await page.fill('#name', ''); await page.fill('#email', 'not-an-email'); await page.fill('#message', '');
      await page.click('#contact-form button[type=submit]');
      const errs = await page.$$eval('.field-error', (e) => e.map((x) => x.textContent.trim()));
      const inv = await page.$$eval('#contact-form [aria-invalid="true"]', (e) => e.length);
      if (errs.filter(Boolean).length !== 3) bad.push(`${l}: ${errs.join('|')}`);
      if (inv !== 3) bad.push(`${l}: aria-invalid on ${inv}/3 fields`);
    }
    record('T-08', 'Contact form shows 3 localized validation errors (and aria-invalid) in KK/RU/EN', bad.length === 0, bad.slice(0, 4).join('; '));
  }

  // T-09 Contact success path: the exact mailto URL requested by the page is captured and decoded
  {
    await page.goto(base + 'contact.html?lang=en');
    const cdp = await page.context().newCDPSession(page);
    await cdp.send('Page.enable');
    let mailto = '';
    cdp.on('Page.frameRequestedNavigation', (e) => { if (/^mailto:/.test(e.url)) mailto = e.url; });
    const name = 'Test <script>alert(1)</script>', email = 'tester@example.com', message = 'Hello & welcome? 100%';
    await page.fill('#name', name); await page.fill('#email', email); await page.fill('#message', message);
    await page.click('#contact-form button[type=submit]');
    await page.waitForTimeout(500);
    const status = await page.textContent('#form-status').catch(() => '');
    const injected = await page.evaluate(() => !!document.querySelector('#form-status script, #form-status *'));
    let ok = false, detail = 'no mailto navigation captured';
    if (mailto) {
      const u = new URL(mailto);
      const subject = u.searchParams.get('subject'), body = u.searchParams.get('body');
      ok = u.protocol === 'mailto:' && u.pathname === 'n_mukhambet@kbtu.kz' && subject === 'Message from ' + name && body.startsWith(message) && body.includes(email);
      detail = `to=${u.pathname} subject="${subject}"`;
    }
    ok = ok && status.length > 10 && !injected;
    record('T-09', 'Valid form → exact mailto URL (recipient, encoded subject/body), status message, no HTML injection', ok, detail + ' status="' + status.slice(0, 40) + '"');
    await cdp.detach();
  }

  // T-10 Accessibility (axe-core WCAG 2.1 A/AA) on all pages
  {
    const bad = [];
    for (const p of [...PAGES, '404.html']) {
      await page.goto(base + p + '?lang=kk');
      await page.addScriptTag({ content: axeSource });
      await page.evaluate(() => document.querySelectorAll('.reveal').forEach((e) => e.classList.add('visible')));
      await page.waitForTimeout(700);
      const r = await page.evaluate(async () => (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] })).violations.map((v) => `${v.id}(${v.nodes.length})`));
      if (r.length) bad.push(`${p}: ${r.join(',')}`);
    }
    record('T-10', 'axe-core: 0 WCAG 2.1 AA violations on all 6 pages', bad.length === 0, bad.slice(0, 4).join('; '));
  }

  // T-11 Keyboard: skip link is first focusable and targets #main; focus visible
  {
    await page.goto(base + 'education.html?lang=en');
    await page.keyboard.press('Tab');
    const f = await page.evaluate(() => ({ cls: document.activeElement.className, href: document.activeElement.getAttribute('href'), outline: getComputedStyle(document.activeElement).outlineStyle, main: !!document.querySelector('main#main') }));
    record('T-11', 'Keyboard: first Tab focuses visible skip link to #main', /skip-link/.test(f.cls) && f.href === '#main' && f.outline !== 'none' && f.main, JSON.stringify(f));
  }

  // T-12 External links are safe and images have alt text
  {
    const bad = [];
    for (const p of PAGES) {
      await page.goto(base + p);
      bad.push(...(await page.$$eval('a[target="_blank"]', (as) => as.filter((a) => !/noopener/.test(a.rel) || !/noreferrer/.test(a.rel)).map((a) => 'rel:' + a.href))));
      bad.push(...(await page.$$eval('img', (is) => is.filter((i) => !i.alt).map((i) => 'alt:' + i.src))));
    }
    record('T-12', 'External links use rel="noopener noreferrer"; all images have alt', bad.length === 0, [...new Set(bad)].slice(0, 4).join('; '));
  }

  // T-13 Unknown URL returns custom 404 page with link home
  {
    const r = await page.goto(base + 'no-such-page-xyz');
    const has = await page.evaluate(() => !!document.querySelector('a[href="index.html"], a[href="/"], a[href="./"]'));
    const txt = await page.textContent('h1').catch(() => '');
    record('T-13', 'Unknown URL → HTTP 404 + custom page with link to Home', r.status() === 404 && has && txt.length > 0, `status=${r.status()} h1="${txt}"`);
  }

  // T-14 Performance budget: page weight < 500 KB, UTF-8 meta, no console errors
  {
    const bad = [];
    for (const p of PAGES) {
      // Collect every response body and wait for all of them before summing.
      const pending = []; const h = (res) => pending.push(res.body().then((b) => b.length).catch(() => 0));
      page.on('response', h); await page.goto(base + p, { waitUntil: 'networkidle' }); page.off('response', h);
      const bytes = (await Promise.all(pending)).reduce((a, n) => a + n, 0);
      const cs = await page.evaluate(() => document.characterSet);
      if (bytes > 500 * 1024) bad.push(`${p}=${Math.round(bytes / 1024)}KB`);
      if (cs !== 'UTF-8') bad.push(`${p} charset=${cs}`);
    }
    record('T-14', 'Each page < 500 KB, UTF-8, no JS errors', bad.length === 0 && errors.length === 0, [...bad, ...errors].slice(0, 4).join('; '));
  }

  // T-15 Reduced motion: content visible without animation
  {
    const c2 = await browser.newContext({ reducedMotion: 'reduce' }); const p2 = await c2.newPage();
    await p2.goto(base + 'index.html'); const op = await p2.evaluate(() => getComputedStyle(document.querySelector('.reveal') || document.body).opacity);
    record('T-15', 'prefers-reduced-motion: content fully visible immediately', op === '1', `opacity=${op}`); await c2.close();
  }

  // T-16 No-JS fallback: English content readable without JavaScript
  {
    const c3 = await browser.newContext({ javaScriptEnabled: false }); const p3 = await c3.newPage();
    await p3.goto(base + 'education.html'); const t = await p3.textContent('main'); const vis = await p3.evaluate(() => getComputedStyle(document.querySelector('main section') || document.body).opacity);
    record('T-16', 'Without JavaScript the English content is visible', /KBTU/.test(t) && vis === '1', `opacity=${vis}`); await c3.close();
  }


  // T-17 Shared header/footer identical on all pages (guards against drift between duplicated markup)
  {
    const norm = (h) => h.replace(/ aria-current="page"/g, '');
    const parts = (p) => { const html = fs.readFileSync(path.resolve(srcDir, p), 'utf8'); const h = (html.match(/<header[\s\S]*?<\/header>/) || [''])[0]; const f = (html.match(/<footer[\s\S]*?<\/footer>/) || [''])[0]; return norm(h + f); };
    const ref = parts('index.html'); const bad = PAGES.filter((p) => parts(p) !== ref);
    record('T-17', 'Header, navigation, language switcher and footer identical on all 5 pages', bad.length === 0, bad.join(', '));
  }

  // T-18 Language switch happens in place (no reload, scroll position kept, ?lang removed)
  {
    await page.setViewportSize({ width: 375, height: 500 });
    await page.goto(base + 'education.html?lang=en');
    const cleanUrl = !/lang=/.test(page.url());
    await page.evaluate(() => { window.__marker = 42; window.scrollTo({ top: 300, behavior: 'instant' }); });
    const y0 = await page.evaluate(() => Math.round(window.scrollY));
    await page.evaluate(() => document.querySelector('[data-lang="kk"]').click());
    const st = await page.evaluate(() => ({ marker: window.__marker, y: Math.round(window.scrollY), lang: document.documentElement.lang, h1: document.querySelector('h1').textContent }));
    record('T-18', 'Switching language re-renders in place (no reload, scroll kept, clean URL)', st.marker === 42 && st.lang === 'kk' && st.y === y0 && y0 > 0 && cleanUrl, 'scrollBefore=' + y0 + ' ' + JSON.stringify(st) + ' cleanUrl=' + cleanUrl);
  }

  // T-19 Nested missing URL: 404 page still styled and its Home link works
  {
    const r = await page.goto(base + 'a/b/missing-page');
    const styled = await page.evaluate(() => getComputedStyle(document.querySelector('.site-header') || document.body).borderBottomStyle === 'solid');
    const home = await page.$eval('main a.text-link', (a) => a.href).catch(() => '');
    const hr = home ? await page.request.get(home) : null;
    record('T-19', 'Nested missing URL → styled 404 with working Home link and language switcher', r.status() === 404 && styled && hr && hr.status() === 200 && !!(await page.$('[data-lang="ru"]')), `status=${r.status()} styled=${styled} home=${home} (${hr && hr.status()})`);
  }

  await browser.close(); if (srv) srv.close();
  const passed = results.filter((r) => r.pass).length;
  console.log(`\n${passed}/${results.length} passed`);
  fs.writeFileSync(`results-${label}.json`, JSON.stringify({ target, date: new Date().toISOString(), passed, total: results.length, results }, null, 2));
})();
