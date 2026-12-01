"""Generates the six HTML pages with one shared header/footer (avoids drift between pages)."""
import os, sys
OUT = sys.argv[1]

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
             ('activities', 'activities.html', 'Activities'), ('projects', 'projects.html', 'Projects'),
             ('contact', 'contact.html', 'Contact')]
    nav = '\n'.join(f'        <a href="{p}{href}" data-page-link="{key}" data-i18n="nav.{key}">{label}</a>' for key, href, label in links)
    return f'''  <a class="skip-link" href="#main" data-i18n="a11y.skip">Skip to content</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{p}index.html" aria-label="Nuray Mukhambet, home page" data-i18n-attr="aria-label:nav.brand">NM</a>
      <button class="menu-button" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu" data-i18n-attr="aria-label:nav.menu">&#9776;</button>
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
    <div class="container">
      <span>&copy; <span data-year>2026</span> <span data-i18n="footer.name">Nuray Mukhambet</span></span>
      <a href="{p}contact.html" data-i18n="footer.contact">Get in touch</a>
      <a href="https://github.com/mnurai" target="_blank" rel="noopener noreferrer" data-i18n="footer.github">GitHub</a>
    </div>
  </footer>
</body>
</html>
'''

pages = {}

pages['index.html'] = head('home', 'Nuray Mukhambet | Information Systems student', 'Personal website of Nuray Mukhambet, Information Systems student at KBTU.') + header() + '''
  <main id="main">
    <section class="hero container reveal">
      <div class="hero-copy">
        <p class="eyebrow" data-i18n="home.eyebrow">Information Systems student</p>
        <h1 data-i18n="home.title">Nuray Mukhambet</h1>
        <p class="lead" data-i18n="home.location">Information Systems student at KBTU (Kazakh-British Technical University), Almaty.</p>
        <p data-i18n="home.intro">I am interested in how information systems and software help people and organisations work better.</p>
        <a class="text-link" href="projects.html" data-i18n="home.cta">View my projects →</a>
      </div>
      <img class="portrait" src="assets/nuray.jpg" width="640" height="800" alt="Portrait of Nuray Mukhambet on a waterfront at night" data-i18n-attr="alt:home.photoAlt">
    </section>

    <section class="section container reveal" aria-labelledby="overview-title">
      <p class="eyebrow" data-i18n="home.overviewEyebrow">Overview</p>
      <h2 id="overview-title" data-i18n="home.overviewTitle">Main information</h2>
      <div class="overview-grid">
''' + '\n'.join(f'''        <article class="card">
          <h3 data-i18n="home.overview{K}Title">{K}</h3>
          <p data-i18n="home.overview{K}Text">{T}</p>
          <a class="text-link" href="{H}" data-i18n="home.overviewLink">Learn more →</a>
        </article>''' for K, T, H in [
    ('Education', '3rd-year Information Systems student at KBTU, graduate of NIS Taldykorgan.', 'education.html'),
    ('Activities', 'UNICEF volunteer and mentor, olympiad winner, IELTS 7.5, SAT 1510.', 'activities.html'),
    ('Projects', 'ZenFlow web app, the UMAY company website and this trilingual site.', 'projects.html'),
    ('Contact', 'Write to my university email or find me on GitHub.', 'contact.html')]) + '''
      </div>
    </section>

    <section class="section container reveal" aria-labelledby="future-title">
      <p class="eyebrow" data-i18n="home.futureEyebrow">Looking ahead</p>
      <h2 id="future-title" data-i18n="home.futureTitle">Future plans</h2>
      <p data-i18n="home.futureText">I plan to graduate in 2028 and work as a business analyst, connecting business needs with IT solutions.</p>
    </section>
  </main>
''' + footer()

subjects = [('programming', 'Programming Principles', 'First programming course: variables, control flow, functions and basic algorithms.'),
            ('calculus', 'Calculus', 'Limits, derivatives and integrals of functions of one variable.'),
            ('discrete', 'Discrete Mathematics', 'Logic, sets, combinatorics and graphs: the mathematics behind computing.'),
            ('databases', 'Databases', 'Relational data modelling, SQL queries and database design.'),
            ('oop', 'Object-Oriented Programming', 'Classes, objects, inheritance and polymorphism for structuring software.'),
            ('architecture', 'Computer Architecture', 'How processors, memory and input/output devices work at the hardware level.')]
pages['education.html'] = head('education', 'Education | Nuray Mukhambet', 'Education and completed subjects of Nuray Mukhambet.') + header() + '''
  <main id="main" class="container page-content">
    <section class="reveal">
      <p class="eyebrow" data-i18n="education.eyebrow">Learning</p>
      <h1 data-i18n="education.title">Education</h1>

      <div class="card">
        <h2 data-i18n="education.kbtu">KBTU (Kazakh-British Technical University)</h2>
        <p data-i18n="education.kbtuDetail">School of Information Technology and Engineering (SITE) · Information Systems · 3rd year · studying since 2024</p>
      </div>

      <div class="card">
        <h2 data-i18n="education.school">Nazarbayev Intellectual School (NIS)</h2>
        <p data-i18n="education.schoolDetail">Taldykorgan</p>
      </div>

      <h2 data-i18n="education.subjectsTitle">Completed subjects</h2>
      <ul class="subject-list">
''' + '\n'.join(f'''        <li><strong data-i18n="subjects.{k}">{n}</strong><span data-i18n="subjects.{k}Desc">{d}</span></li>''' for k, n, d in subjects) + '''
      </ul>
    </section>
  </main>
''' + footer()

def card(key, title, items):
    lis = '\n'.join(f'            <li data-i18n="activities.{k}">{v}</li>' for k, v in items)
    return f'''        <div class="card">
          <h2 data-i18n="activities.{key}">{title}</h2>
          <ul class="plain-list">
{lis}
          </ul>
        </div>'''
pages['activities.html'] = head('activities', 'Activities | Nuray Mukhambet', 'Hobbies, achievements and extracurricular activities of Nuray Mukhambet.') + header() + '''
  <main id="main" class="container page-content">
    <section class="reveal">
      <p class="eyebrow" data-i18n="activities.eyebrow">Outside the classroom</p>
      <h1 data-i18n="activities.title">Activities</h1>
      <div class="grid-3">
''' + '\n'.join([
    card('achievements', 'Achievements', [('achievement1', '1st place, regional History of Kazakhstan olympiad (2023)'), ('achievement2', 'UNICEF Best Volunteer of the Year (2023)'), ('achievement3', 'IELTS 7.5'), ('achievement4', 'SAT 1510')]),
    card('extra', 'Volunteering and work', [('extra1', 'UNICEF volunteer and mentor for new volunteers'), ('extra2', 'Volunteer at the Almaty Marathon'), ('extra3', 'Assistant to the CEO at Bridge of Sales')]),
    card('hobbies', 'Hobbies', [('hobby1', 'Reading'), ('hobby2', 'Yoga'), ('hobby3', 'Pilates')])]) + '''
      </div>
    </section>
  </main>
''' + footer()

pages['projects.html'] = head('projects', 'Projects | Nuray Mukhambet', 'Projects and technical skills of Nuray Mukhambet.') + header() + '''
  <main id="main" class="container page-content">
    <section class="reveal">
      <p class="eyebrow" data-i18n="projects.eyebrow">Selected work</p>
      <h1 data-i18n="projects.title">Projects</h1>
      <div class="projects">
        <article class="project card">
          <p class="project-number">01</p>
          <h2>ZenFlow</h2>
          <p data-i18n="projects.zenflow">A team full-stack web app that adapts a daily to-do list to the user's sleep, mood and energy, using the Eisenhower matrix.</p>
          <p class="stack">Angular 17 · Django REST Framework · JWT</p>
          <p data-i18n="projects.zenflowRole">My role: UI design and the Angular front-end.</p>
          <a class="text-link" href="https://github.com/mnurai/ZenFlow" target="_blank" rel="noopener noreferrer" data-i18n="projects.open">View code on GitHub →</a>
        </article>

        <article class="project card">
          <p class="project-number">02</p>
          <h2 data-i18n="projects.umayTitle">UMAY website</h2>
          <p data-i18n="projects.umay">Website for a medical company with a news section managed through an admin panel.</p>
          <p class="stack">HTML · CSS · JavaScript · Serverless functions</p>
          <p data-i18n="projects.umayRole">I built the whole site myself: pages, news admin panel and serverless functions.</p>
          <p class="muted" data-i18n="projects.private">Private client repository, no public link</p>
        </article>

        <article class="project card">
          <p class="project-number">03</p>
          <h2 data-i18n="projects.personalTitle">This personal website</h2>
          <p data-i18n="projects.personal">A minimalist personal website in Kazakh, Russian and English, built with an AI coding assistant and reviewed by me.</p>
          <p class="stack">HTML · CSS · JavaScript</p>
          <a class="text-link" href="https://github.com/mnurai/nuray-personal-website" target="_blank" rel="noopener noreferrer" data-i18n="projects.open">View code on GitHub →</a>
        </article>
      </div>

      <h2 data-i18n="projects.skillsTitle">Skills</h2>
      <p class="skills">HTML · CSS · JavaScript · Python · SQL · Angular · Django · Git</p>
    </section>
  </main>
''' + footer()

def field(name, label, tag):
    attrs = {'name': 'type="text" autocomplete="name" maxlength="100"', 'email': 'type="email" autocomplete="email" maxlength="254"', 'message': 'rows="6" maxlength="2000"'}[name]
    control = f'<textarea id="message" name="message" {attrs} required></textarea>' if tag == 'textarea' else f'<input id="{name}" name="{name}" {attrs} required>'
    return f'''        <label for="{name}" data-i18n="contact.{name}">{label}</label>
        {control}
        <span class="field-error" id="{name}-error"></span>'''
pages['contact.html'] = head('contact', 'Contact | Nuray Mukhambet', 'Contact Nuray Mukhambet by email or GitHub.', '\n  <script src="js/contact.js" defer></script>') + header() + '''
  <main id="main" class="container page-content">
    <section class="contact-layout reveal">
      <div>
        <p class="eyebrow" data-i18n="contact.eyebrow">Say hello</p>
        <h1 data-i18n="contact.title">Contact</h1>
        <p data-i18n="contact.intro">If you would like to get in touch, send me a message. The form opens your own email app.</p>
        <p>
          <a class="text-link" href="mailto:n_mukhambet@kbtu.kz">n_mukhambet@kbtu.kz</a><br>
          <a class="text-link" href="https://github.com/mnurai" target="_blank" rel="noopener noreferrer">github.com/mnurai</a>
        </p>
      </div>

      <form id="contact-form" class="card" action="mailto:n_mukhambet@kbtu.kz" method="post" enctype="text/plain" novalidate>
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

# 404: absolute paths, because Apache serves it for any (also nested) missing URL.
pages['404.html'] = head('404', 'Page not found | Nuray Mukhambet', 'Page not found.', absolute=True) + header(absolute=True) + '''
  <main id="main" class="container error-page">
    <p class="eyebrow">404</p>
    <h1 data-i18n="error.title">Page not found</h1>
    <p data-i18n="error.text">The page you are looking for does not exist or has been moved.</p>
    <a class="text-link" href="/" data-i18n="error.home">Back to home →</a>
  </main>
''' + footer(absolute=True)

for name, html in pages.items():
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', name, len(html))
