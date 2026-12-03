# T2. Content, Privacy and Ethical Review

## 2.1 Content inventory (all three languages)
Every text item exists in `js/i18n/kk.js`, `js/i18n/ru.js` and `js/i18n/en.js` under the same key. Source of all text facts: the site owner (Nuray Mukhambet). First translations were drafted by bolt.new and then reviewed and corrected by the author.

| Page | Content item | KK | RU | EN | Source / owner |
|---|---|---|---|---|---|
| All | Navigation labels, language names, footer, skip link | ✔ | ✔ | ✔ | Author |
| All | Page titles and meta descriptions | ✔ | ✔ | ✔ | Author |
| Home | Name, positioning, introduction, key facts, focus areas, experience preview, future plans | ✔ | ✔ | ✔ | Author (rewritten in a professional tone in v1.1.0; no new facts) |
| Home | Portrait photo `assets/nuray.jpg` | alt ✔ | alt ✔ | alt ✔ | Photo of the author, provided by the author; author consents to publication |
| Education | KBTU, School, Information Systems, 3rd year, since 2024 | ✔ | ✔ | ✔ | Author |
| Education | NIS Taldykorgan | ✔ | ✔ | ✔ | Author |
| Education | 6 completed subjects + descriptions | ✔ | ✔ | ✔ | Author (descriptions based on course content) |
| Activities | Hobbies: reading, yoga, pilates | ✔ | ✔ | ✔ | Author |
| Activities | Achievements: 1st place, regional History of Kazakhstan olympiad (2023), IELTS 7.5, SAT 1510, UNICEF Best Volunteer of the Year 2023 | ✔ | ✔ | ✔ | Author (certificates are NOT published) |
| Activities | Volunteering at UNICEF (Best Volunteer of the Year 2023, mentor for volunteers), Almaty Marathon volunteer; assistant to the CEO at Bridge of Sales | ✔ | ✔ | ✔ | Author |
| Projects | ZenFlow (team project; author's role: UI design and Angular front-end; public repo link) | ✔ | ✔ | ✔ | Author + teammates (public README) |
| Projects | UMAY website (client project built entirely by the author; private repo → no link) | ✔ | ✔ | ✔ | Author |
| Projects | This personal website (public repo link) | ✔ | ✔ | ✔ | Author |
| Contact | Form labels, placeholders, validation & success messages | ✔ | ✔ | ✔ | Author |
| Contact | Privacy statement | ✔ | ✔ | ✔ | Author |
| 404 | Error message + back link | ✔ | ✔ | ✔ | Author |

**External items:** Icons are inline SVG drawn for this site (no icon library). Fonts (since v1.1.0): Inter and Noto Serif, both under the SIL Open Font License 1.1, self-hosted in `fonts/` with their licence files (`Inter-OFL.txt`, `NotoSerif-OFL.txt`); no font CDN, so no third-party requests. No third-party images, certificates or logos are used. The KBTU name is used as plain text only (no logo).

## 2.2 Classification of personal details
| Detail | Classification | Reason |
|---|---|---|
| Full name (Nuray Mukhambet) | Public | Identity of site owner |
| Portrait photo | Public | Owner's own photo, consent given |
| University, school, major, year of study | Public | Required content |
| Previous high school (NIS Taldykorgan) | Public | Required content; city level only |
| Completed subjects | Public | Required content (no grades) |
| IELTS 7.5, SAT 1510 | Public | Owner chose to publish; test scores, not university grades |
| Regional History of Kazakhstan olympiad, 1st place, 2023 | Public | Achievement (no certificate scans) |
| University email n_mukhambet@kbtu.kz | Public | Professional contact channel |
| GitHub username `mnurai` | Public | Professional link |
| Student ID number | Omitted | Private identifier |
| Phone number, home address, date of birth | Omitted | Private |
| GPA and course grades | Omitted | Forbidden by brief |
| Personal email (gmail) | Private | Not needed; university email used instead |
| Certificates / documents (IELTS, SAT scans) | Omitted | Contain personal identifiers |
| Assistant to the CEO at Bridge of Sales | Public | Owner chose to publish role and company name; no colleague names |
| Names of ZenFlow teammates | Omitted from site | Other people's data; permission not requested, project shown without their names |
| UMAY client repository link | Omitted | Private repository / client property |

**Other people:** No photos of other people are published. Teammates are not named on the site. The UMAY project is described in general terms only.

## 2.3 Privacy and ethical risk assessment
| Risk | Assessment | Control |
|---|---|---|
| Oversharing | Students often publish phone, address or IDs. | Classification table above; final content checked against it before launch (test T-14). |
| Copyright | AI and templates may copy third-party code or assets. | No external images or icon packs; fonts are open-licence (OFL) and self-hosted with their licences; inline SVG; code generated for this project and reviewed; repo under MIT licence for own code. |
| False claims | AI tends to invent achievements, percentages or titles ("award-winning"). | All facts given explicitly in the prompt; every generated claim checked against the content inventory; fabricated phrases removed (see AI evidence, exchange 4). |
| Bias in generated text | AI text may be generic, exaggerated or gender-stereotyped; Kazakh machine translation can be unnatural. | Neutral, factual tone; author rewrote Kazakh text; no comparative claims about other people. |
| Account security | Hosting, GitHub and email accounts could be taken over. | Unique strong passwords, 2FA on GitHub and email; no passwords in repo or submission; FTP credentials never committed. |
| Spam via contact | Publishing an email can attract spam. | University email only; mailto form does not expose a server endpoint; no data stored. |
| Tracking | Visitors' privacy. | No analytics, tracking scripts or advertising cookies from the site; only localStorage key `lang`. The hosting provider (InfinityFree) may set essential technical cookies for its security check. |

## 2.4 Contact method
The site provides: (1) a contact form that opens the visitor's own email client addressed to **n_mukhambet@kbtu.kz** (nothing is stored or sent by the server); (2) the university email as a `mailto:` link; (3) GitHub profile **github.com/mnurai**. No phone number or personal messenger is published.

## 2.5 Privacy statement (published on Contact page, EN version)
"This website itself does not use analytics, tracking scripts or advertising cookies. The hosting provider may use essential technical cookies for security purposes. The form does not send or store anything on a server, it only opens your email app. Your language choice is saved in your browser (localStorage) and can be cleared at any time. I publish only information I am comfortable sharing."
