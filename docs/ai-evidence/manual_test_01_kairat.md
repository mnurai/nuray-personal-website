# Manual user test #1 — prototype v1

- Tester: Kairat Daniyarbekov (classmate)
- Date: 2026-11-30
- Device / browser: iPhone 15, Safari (iOS)
- Build tested: prototype v1 (bolt.new first output) at https://nuray-mukhambet.freedev.app
- Method: 9-step checklist (layout, menu, language switch, persistence, translation reading, form validation, form success, external links, 404)

## Tester feedback (verbatim, translated from Russian)
1. "Every page except the home page shows the 'not found' page."
2. "Maybe put all the information on the home page, and the buttons could just scroll to those places."
3. "The information could be more detailed."

## Analysis and decisions
| # | Finding | Classification | Root cause / reasoning | Decision |
|---|---|---|---|---|
| MT-01 | All pages except Home show 404 | **Defect, critical** (confirms automated test T-01 failure, D-01) | bolt.new generated extensionless links (`/education`). They work on Netlify/bolt.host, but Apache on InfinityFree has no rewrite for them. | **Fix**: relative links with `.html` (`education.html`); re-test T-01 on the deployed site. |
| MT-02 | Single page with scroll-to-section navigation | Design suggestion | The navigation was broken by MT-01, not by the multi-page structure. Multi-page design was approved at CP-02 (separate titles/meta per page and language, FR-13; smaller pages). | **Partly accepted**: keep 5 pages, but the Home page gets short summary cards for every section with links, so the main information is visible from the first page. |
| MT-03 | Content not detailed enough | Content defect | FR-05 required a one-line description for each subject; bolt omitted them. Activities and projects were also very short. | **Accept**: add subject descriptions, more detail on projects (role, features), activities — only true facts confirmed by the owner. |

Re-test after fixes: done on 1 Dec 2026 with the same tester and device, all 9 steps passed (see manual_test_02_kairat.md).
