"""Generates the six HTML pages with one shared header/footer (avoids drift between pages).

Usage: python3 tools/build_pages.py <output-dir>
English text below is the no-JavaScript fallback; js/i18n/*.js holds all three languages.
"""
import os, sys
OUT = sys.argv[1]
GITHUB = 'https://github.com/mnurai'
EXT = 'target="_blank" rel="noopener noreferrer"'


def head(page, title, desc, extra_js='', absolute=False):
    p = '/' if absolute else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <script>document.documentElement.classList.add('js');</script>
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{p}css/style.css">
  <script src="{p}js/i18n/kk.js" defer></script>
  <script src="{p}js/i18n/ru.js" defer></script>
  <script src="{p}js/i18n/en.js" defer></script>
  <script src="{p}js/i18n.js" defer></script>
  <script src="{p}js/main.js" defer></script>{extra_js}
</head>
<body data-page="{page}">
'''


def header(absolute=False):
    p = '/' if absolute else ''
    links = [('home', 'index.html', 'Home'), ('education', 'education.html', 'Education'),
             ('activities', 'activities.html', 'Experience'), ('projects', 'projects.html', 'Projects'),
             ('contact', 'contact.html', 'Contact')]
    nav = '\n'.join(f'        <a href="{p}{href}" data-page-link="{key}" data-i18n="nav.{key}">{label}</a>' for key, href, label in links)
    return f'''  <a class="skip-link" href="#main" data-i18n="a11y.skip">Skip to content</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{p}index.html" aria-label="Nuray Mukhambet, home page" data-i18n-attr="aria-label:nav.brand"><span class="brand-mark" aria-hidden="true">NM</span><span class="brand-name" data-i18n="footer.name">Nuray Mukhambet</span></a>
      <button class="menu-button" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu" data-i18n-attr="aria-label:nav.menu"><span class="menu-icon" aria-hidden="true"></span></button>
      <nav id="site-nav" class="site-nav" aria-label="Main navigation" data-i18n-attr="aria-label:nav.label">
{nav}
      </nav>
      <div class="languages" role="group" aria-label="Choose language" data-i18n-attr="aria-label:a11y.langLabel">
        <button type="button" data-lang="kk" lang="kk" aria-label="Қазақша">Қаз</button>
        <button type="button" data-lang="ru" lang="ru" aria-label="Русский">Рус</button>
        <button type="button" data-lang="en" lang="en" aria-label="English">Eng</button>
      </div>
    </div>
  </header>
'''


def footer(absolute=False):
    p = '/' if absolute else ''
    return f'''
  <footer class="site-footer">
    <div class="container footer-inner">
      <div class="footer-id">
        <strong data-i18n="footer.name">Nuray Mukhambet</strong>
        <span data-i18n="footer.tagline">Information Systems · KBTU · Almaty</span>
      </div>
      <div class="footer-links">
        <a href="mailto:n_mukhambet@kbtu.kz">n_mukhambet@kbtu.kz</a>
        <a href="{p}contact.html" data-i18n="footer.contact">Contact</a>
        <a href="{p}contact.html#privacy-title" data-i18n="footer.privacy">Privacy</a>
        <a href="{GITHUB}" {EXT} data-i18n="footer.github">GitHub</a>
      </div>
      <p class="footer-copy">&copy; <span data-year>2026</span></p>
    </div>
  </footer>
</body>
</html>
'''


def page_header(section, title, intro=None):
    intro_html = f'\n      <p class="page-intro" data-i18n="{section}.intro">{intro}</p>' if intro else ''
    return f'''    <header class="page-header reveal">
      <p class="eyebrow" data-i18n="{section}.eyebrow">{EYEBROWS[section]}</p>
      <h1 data-i18n="{section}.title">{title}</h1>{intro_html}
    </header>
'''


EXP = [('Assistant to the CEO', 'Bridge of Sales', 'Executive support for the company’s chief executive in day-to-day work.'),
       ('Volunteer and volunteer mentor', 'UNICEF', 'Volunteering and mentoring newcomers to the team. Named Best Volunteer of the Year in 2023.'),
       ('Event volunteer', 'Almaty Marathon', 'Supported the organisation of a large city sporting event.')]
EYEBROWS = {'education': 'Academic background', 'activities': 'Experience', 'projects': 'Case studies', 'contact': 'Contact'}
pages = {}

# ---------------------------------------------------------------- Home
facts = [('2024–2028', 'Bachelor’s programme, Information Systems'), ('3', 'web projects in my portfolio'),
         ('IELTS 7.5', 'English proficiency score'), ('2023', 'UNICEF Best Volunteer of the Year')]
focus = [('Business analysis', 'Turning stakeholder needs into functional requirements, user stories and testable acceptance criteria.'),
         ('Data and systems', 'Relational data modelling, SQL and UML diagrams that make a system’s structure and behaviour clear.'),
         ('Product UI and front-end', 'Clean, accessible interfaces, designed and built in Angular and vanilla JavaScript.')]
work = [('zenflow', None, 'ZenFlow', 'Team project · UI design, Angular', 'Task planner that adapts the daily to-do list to the user’s sleep, mood and energy.'),
        ('umay', 'home.work2Title', 'UMAY website', 'Client project · sole developer', 'Corporate website for a medical company with a news section managed through an admin panel.'),
        ('portfolio', 'home.work3Title', 'Trilingual portfolio', 'Course project · AI-assisted delivery', 'This website: requirements, UML, 19 automated tests and WCAG 2.1 AA accessibility.')]

pages['index.html'] = head('home', 'Nuray Mukhambet | Information Systems, aspiring Business Analyst', 'Portfolio of Nuray Mukhambet, Information Systems student at KBTU focused on business analysis, data and product UI.') + header() + '''
  <main id="main">
    <section class="hero container reveal">
      <div class="hero-copy">
        <p class="eyebrow" data-i18n="home.eyebrow">Information Systems · KBTU · Almaty</p>
        <h1 data-i18n="home.title">Nuray Mukhambet</h1>
        <p class="lead" data-i18n="home.lead">Aspiring business analyst who connects business needs with working software.</p>
        <p class="hero-intro" data-i18n="home.intro">Third-year Information Systems student at KBTU. I combine requirements analysis, data modelling and interface design, with practical experience in front-end development and executive support. After graduating in 2028, I plan to work as a business analyst.</p>
        <div class="actions">
          <a class="button" href="projects.html" data-i18n="home.ctaPrimary">View case studies</a>
          <a class="button button-ghost" href="contact.html" data-i18n="home.ctaSecondary">Get in touch</a>
        </div>
      </div>
      <figure class="portrait-frame">
        <img class="portrait" src="assets/nuray.jpg" width="640" height="800" alt="Portrait of Nuray Mukhambet" data-i18n-attr="alt:home.photoAlt">
      </figure>
    </section>

    <section class="facts reveal" aria-label="Key facts" data-i18n-attr="aria-label:a11y.facts">
      <ul class="container facts-grid">
''' + '\n'.join(f'''        <li><strong data-i18n="home.fact{i}Value">{v}</strong><span data-i18n="home.fact{i}Label">{l}</span></li>''' for i, (v, l) in enumerate(facts, 1)) + '''
      </ul>
    </section>

    <section class="section container reveal" aria-labelledby="focus-title">
      <div class="section-head">
        <p class="eyebrow" data-i18n="home.focusEyebrow">Focus areas</p>
        <h2 id="focus-title" data-i18n="home.focusTitle">Where I add value</h2>
      </div>
      <ol class="focus-grid">
''' + '\n'.join(f'''        <li>
          <h3 data-i18n="home.focus{i}Title">{t}</h3>
          <p data-i18n="home.focus{i}Text">{x}</p>
        </li>''' for i, (t, x) in enumerate(focus, 1)) + '''
      </ol>
    </section>

    <section class="section container reveal" aria-labelledby="work-title">
      <div class="section-head section-head-row">
        <div>
          <p class="eyebrow" data-i18n="home.workEyebrow">Selected work</p>
          <h2 id="work-title" data-i18n="home.workTitle">Recent projects</h2>
        </div>
        <a class="text-link" href="projects.html" data-i18n="home.workAll">All case studies</a>
      </div>
      <ul class="work-list">
''' + '\n'.join(f'''        <li>
          <a class="work-row" href="projects.html#{anchor}">
            <span class="work-title"{f' data-i18n="{tkey}"' if tkey else ''}>{title}</span>
            <span class="work-meta" data-i18n="home.work{i}Meta">{meta}</span>
            <span class="work-text" data-i18n="home.work{i}Text">{text}</span>
          </a>
        </li>''' for i, (anchor, tkey, title, meta, text) in enumerate(work, 1)) + '''
      </ul>
    </section>

    <section class="section container reveal" aria-labelledby="exp-title">
      <div class="section-head section-head-row">
        <div>
          <p class="eyebrow" data-i18n="home.expEyebrow">Experience</p>
          <h2 id="exp-title" data-i18n="home.expTitle">Work and leadership</h2>
        </div>
        <a class="text-link" href="activities.html" data-i18n="home.expAll">Full experience</a>
      </div>
      <ul class="exp-list">
''' + '\n'.join(f'''        <li>
          <span class="exp-role" data-i18n="activities.exp{i}Role">{role}</span>
          <span class="exp-org" data-i18n="activities.exp{i}Org">{org}</span>
          <span class="exp-text" data-i18n="activities.exp{i}Text">{text}</span>
        </li>''' for i, (role, org, text) in enumerate(EXP[:2], 1)) + '''
      </ul>
    </section>

    <section class="closing reveal" aria-labelledby="closing-title">
      <div class="container closing-inner">
        <div>
          <h2 id="closing-title" data-i18n="home.closingTitle">Let’s talk</h2>
          <p data-i18n="home.closingText">Interested in my work or want to discuss a project? Send me a message.</p>
        </div>
        <a class="button button-light" href="contact.html" data-i18n="home.closingButton">Contact me</a>
      </div>
    </section>
  </main>
''' + footer()

# ---------------------------------------------------------------- Education
subjects = [('programming', 'Programming Principles', 'Algorithmic thinking and writing structured, readable code.'),
            ('calculus', 'Calculus', 'Quantitative reasoning for modelling change and analysing data.'),
            ('discrete', 'Discrete Mathematics', 'Logic, sets and graphs: the basis of data structures and process modelling.'),
            ('databases', 'Databases', 'Relational data modelling, normalisation and SQL for reliable business data.'),
            ('oop', 'Object-Oriented Programming', 'Designing maintainable systems with classes, encapsulation and inheritance.'),
            ('architecture', 'Computer Architecture', 'How processors and memory work, and how this affects software performance.')]
pages['education.html'] = head('education', 'Education | Nuray Mukhambet', 'Academic background and completed coursework of Nuray Mukhambet, Information Systems, KBTU.') + header() + '''
  <main id="main" class="container page-content">
''' + page_header('education', 'Education', 'A technical degree with a business focus: how organisations use data and software to make better decisions.') + '''
    <section class="timeline reveal" aria-label="Education">
      <article class="timeline-item">
        <p class="timeline-date" data-i18n="education.kbtuDates">2024 – 2028 (expected)</p>
        <div>
          <h2 data-i18n="education.kbtu">Kazakh-British Technical University (KBTU)</h2>
          <p class="timeline-role" data-i18n="education.kbtuDegree">Bachelor’s programme in Information Systems</p>
          <p class="muted" data-i18n="education.kbtuDetail">School of Information Technology and Engineering (SITE) · 3rd year</p>
        </div>
      </article>
      <article class="timeline-item">
        <p class="timeline-date" data-i18n="education.schoolStatus">Graduate</p>
        <div>
          <h2 data-i18n="education.school">Nazarbayev Intellectual School (NIS)</h2>
          <p class="muted" data-i18n="education.schoolDetail">Secondary education · Taldykorgan</p>
        </div>
      </article>
    </section>

    <section class="block reveal" aria-labelledby="subjects-title">
      <h2 id="subjects-title" class="block-title" data-i18n="education.subjectsTitle">Completed coursework</h2>
      <p class="muted" data-i18n="education.subjectsIntro">Core modules and what I apply from them in practice.</p>
      <ul class="subject-list">
''' + '\n'.join(f'''        <li><strong data-i18n="subjects.{k}">{n}</strong><span data-i18n="subjects.{k}Desc">{d}</span></li>''' for k, n, d in subjects) + '''
      </ul>
    </section>
  </main>
''' + footer()

# ---------------------------------------------------------------- Experience (activities)
exp = EXP
honours = [('2023', '1st place, regional History of Kazakhstan olympiad'), ('2023', 'UNICEF Best Volunteer of the Year'),
           ('7.5', 'IELTS'), ('1510', 'SAT')]
pages['activities.html'] = head('activities', 'Experience | Nuray Mukhambet', 'Professional experience, volunteering, honours and interests of Nuray Mukhambet.') + header() + '''
  <main id="main" class="container page-content">
''' + page_header('activities', 'Experience and activities', 'Professional work, leadership in volunteering and recognised achievements.') + '''
    <section class="block reveal" aria-labelledby="experience-title">
      <h2 id="experience-title" class="block-title" data-i18n="activities.experienceTitle">Experience</h2>
      <div class="timeline">
''' + '\n'.join(f'''        <article class="timeline-item">
          <p class="timeline-date" data-i18n="activities.exp{i}Org">{org}</p>
          <div>
            <h3 data-i18n="activities.exp{i}Role">{role}</h3>
            <p data-i18n="activities.exp{i}Text">{text}</p>
          </div>
        </article>''' for i, (role, org, text) in enumerate(exp, 1)) + '''
      </div>
    </section>

    <div class="split reveal">
      <section class="block" aria-labelledby="honours-title">
        <h2 id="honours-title" class="block-title" data-i18n="activities.honoursTitle">Honours and certificates</h2>
        <ul class="honours">
''' + '\n'.join(f'''          <li><span class="honour-value">{v}</span><span data-i18n="activities.achievement{i}">{t}</span></li>''' for i, (v, t) in enumerate(honours, 1)) + '''
        </ul>
      </section>
      <section class="block" aria-labelledby="hobbies-title">
        <h2 id="hobbies-title" class="block-title" data-i18n="activities.hobbiesTitle">Beyond work</h2>
        <p data-i18n="activities.hobbies">Reading, yoga and pilates.</p>
      </section>
    </div>
  </main>
''' + footer()

# ---------------------------------------------------------------- Projects
def case(num, anchor, title_html, type_key, type_txt, desc_key, desc, role_key, role, stack, link):
    return f'''      <article class="case" id="{anchor}">
        <div class="case-head">
          <p class="case-number">{num}</p>
          <p class="tag" data-i18n="projects.{type_key}">{type_txt}</p>
        </div>
        {title_html}
        <dl class="case-facts">
          <div><dt data-i18n="projects.labelProblem">Overview</dt><dd data-i18n="projects.{desc_key}">{desc}</dd></div>
          <div><dt data-i18n="projects.labelRole">My role</dt><dd data-i18n="projects.{role_key}">{role}</dd></div>
          <div><dt data-i18n="projects.labelStack">Stack</dt><dd>{stack}</dd></div>
        </dl>
        {link}
      </article>'''

def gh(repo):
    return f'<a class="text-link" href="{GITHUB}/{repo}" {EXT} data-i18n="projects.open">View code on GitHub</a>'

pages['projects.html'] = head('projects', 'Projects | Nuray Mukhambet', 'Case studies and skills of Nuray Mukhambet: ZenFlow, the UMAY website and this trilingual portfolio.') + header() + '''
  <main id="main" class="container page-content">
''' + page_header('projects', 'Projects', 'Each project shows the problem, my role and the technology used.') + '''
    <section class="cases reveal" aria-label="Projects">
''' + '\n'.join([
    case('01', 'zenflow', '<h2>ZenFlow</h2>', 'zenflowType', 'Team project', 'zenflow',
         'A full-stack web app that adapts a daily to-do list to the user’s sleep, mood and energy and prioritises tasks with the Eisenhower matrix.',
         'zenflowRole', 'UI design and the Angular front-end.', 'Angular 17 · Django REST Framework · JWT', gh('ZenFlow')),
    case('02', 'umay', '<h2 data-i18n="projects.umayTitle">UMAY website</h2>', 'umayType', 'Client project', 'umay',
         'Corporate website for a medical company, with a news section the client manages through an admin panel.',
         'umayRole', 'Sole developer: pages, news admin panel and serverless functions.', 'HTML · CSS · JavaScript · Serverless functions',
         '<p class="muted" data-i18n="projects.private">Private client repository</p>'),
    case('03', 'portfolio', '<h2 data-i18n="projects.personalTitle">Trilingual portfolio</h2>', 'personalType', 'Course project', 'personal',
         'This website in Kazakh, Russian and English: requirements, UML design, 19 automated tests and WCAG 2.1 AA accessibility.',
         'personalRole', 'Requirements, content and review of AI-generated code (bolt.new, Claude).', 'HTML · CSS · JavaScript · Playwright · axe-core',
         gh('nuray-personal-website'))]) + '''
    </section>

    <section class="block reveal" aria-labelledby="skills-title">
      <h2 id="skills-title" class="block-title" data-i18n="projects.skillsTitle">Skills</h2>
      <dl class="skills">
        <div><dt data-i18n="projects.skillsAnalysis">Analysis and design</dt><dd data-i18n="projects.skillsAnalysisList">Requirements (FR/NFR) · User stories and acceptance criteria · UML · Wireframing</dd></div>
        <div><dt data-i18n="projects.skillsDev">Development</dt><dd>HTML · CSS · JavaScript · Angular · Python · Django · SQL · Git</dd></div>
      </dl>
    </section>
  </main>
''' + footer()

# ---------------------------------------------------------------- Contact
def field(name, label, tag):
    attrs = {'name': 'type="text" autocomplete="name" maxlength="100"', 'email': 'type="email" autocomplete="email" maxlength="254"', 'message': 'rows="6" maxlength="2000"'}[name]
    control = f'<textarea id="message" name="message" {attrs} required></textarea>' if tag == 'textarea' else f'<input id="{name}" name="{name}" {attrs} required>'
    return f'''        <div class="field">
          <label for="{name}" data-i18n="contact.{name}">{label}</label>
          {control}
          <span class="field-error" id="{name}-error"></span>
        </div>'''

pages['contact.html'] = head('contact', 'Contact | Nuray Mukhambet', 'Contact Nuray Mukhambet by email or GitHub.', '\n  <script src="js/contact.js" defer></script>') + header() + '''
  <main id="main" class="container page-content">
    <section class="contact-layout reveal">
      <div>
        <p class="eyebrow" data-i18n="contact.eyebrow">Contact</p>
        <h1 data-i18n="contact.title">Get in touch</h1>
        <p class="page-intro" data-i18n="contact.intro">For collaboration, project enquiries or questions about my work, email me directly or use the form. The form opens your own email app.</p>
        <dl class="contact-list">
          <div><dt data-i18n="contact.emailLabel">Email</dt><dd><a href="mailto:n_mukhambet@kbtu.kz">n_mukhambet@kbtu.kz</a></dd></div>
          <div><dt data-i18n="contact.githubLabel">GitHub</dt><dd><a href="''' + GITHUB + '''" ''' + EXT + '''>github.com/mnurai</a></dd></div>
        </dl>
      </div>

      <form id="contact-form" class="form-card" action="mailto:n_mukhambet@kbtu.kz" method="post" enctype="text/plain" novalidate>
''' + '\n'.join([field('name', 'Name', 'input'), field('email', 'Email', 'input'), field('message', 'Message', 'textarea')]) + '''
        <button class="button" type="submit" data-i18n="contact.send">Open email app</button>
        <p id="form-status" class="form-status" role="status" aria-live="polite"></p>
      </form>
    </section>

    <section class="privacy reveal" aria-labelledby="privacy-title">
      <h2 id="privacy-title" data-i18n="contact.privacyTitle">Privacy</h2>
      <p data-i18n="contact.privacy">This website itself does not use analytics, tracking scripts or advertising cookies. The hosting provider may use essential technical cookies for security purposes. The form does not send or store anything on a server, it only opens your email app. Your language choice is saved in your browser (localStorage). I publish only information I am comfortable sharing.</p>
    </section>
  </main>
''' + footer()

# ---------------------------------------------------------------- 404: absolute paths, because Apache serves it for any (also nested) missing URL.
pages['404.html'] = head('404', 'Page not found | Nuray Mukhambet', 'Page not found.', absolute=True) + header(absolute=True) + '''
  <main id="main" class="container error-page">
    <p class="eyebrow">404</p>
    <h1 data-i18n="error.title">Page not found</h1>
    <p class="page-intro" data-i18n="error.text">The page you are looking for does not exist or has been moved.</p>
    <a class="text-link" href="/" data-i18n="error.home">Back to home</a>
  </main>
''' + footer(absolute=True)

for name, html in pages.items():
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', name, len(html))
