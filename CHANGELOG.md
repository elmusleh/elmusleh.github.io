# Changelog

## 2026-12-02

- **Front-matter recovery, `/skills/` toolbar redesign & light/dark palette harmonization**:
  - **Root-cause fix for raw Markdown & missing pages**: fixed `sync_front_matter_tags()` in `scripts/generate_skills_feed.py` where a multiline `tags:` regex consumed the newline before the closing `---`, producing `tags: [...]---` across 55 collection files (`_projects/`, `_experience/`, `_education/`, `_publications/`, `_certifications/`). Switched to Jekyll's strict front-matter regex (`\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)`), repaired all 55 files, and added the same strict front-matter check across all 8 content folders in `.github/workflows/site-check.yml`.
  - **Redesigned `/skills/` search & cards**: replaced the raw search input, standalone Clear button, and plain-text count with a cohesive `.skills-toolbar` card featuring an embedded search icon, inline `×` clear button, `<kbd>/</kbd>` shortcut badge, inline skill count pill, interactive collection filter pills (`All`, `Projects`, `Experience`, `Education`, `Publications`, `Certifications`, `Blog`), card-styled `.skill-section` blocks with per-skill count chips, and styled empty/loading/error states (`assets/js/skills-page.js`, `assets/css/main.scss`).
  - **Light & dark mode harmonization**: introduced dedicated `--ui-*` and `--skill-*` custom properties in `assets/css/main.scss` (fixing harsh bright borders and near-white muted text in dark mode), fixed `.page__content a` / `.archive a` / `.page__content h2` specificity leaks onto badges and card headings, harmonized `.list__item .archive__item` cards, `.btn--inverse`, `.author__urls::after`, and homepage `.cv-download-links .btn--info`, and refactored `_includes/certification-compact.html` to remove repeated inline `<style>` tags and `onmouseover`/`onmouseout` handlers.
  - **Additional fixes**: flattened Liquid HTML indentation in `_pages/about.md` and `_pages/certifications.md` for Kramdown safety, and fixed the Unicode apostrophe URL in `_certifications/2020-11-27-carlsberg-hackathon.md` (`Carlsberg%E2%80%99s%20Hackathon.pdf`).
- **Skills URL CI test, keyboard shortcuts, award verification links & preferences**:
  - Added `scripts/test_skills_links.mjs` (12 decode/match cases + anti-collision assertions) and wired it into `.github/workflows/site-check.yml`.
  - Added `/` (focus) and `Escape` (clear) keyboard shortcuts to the `/skills/` live search bar (`assets/js/skills-page.js`).
  - Added LinkedIn `verification_url` proof links to both 2026 1st-place award pages (`2026-09-20-iaa-transportation-hackathon.md`, `2026-06-15-ai-robotics-hackathon-berlin.md`).
  - Recorded single-source-of-truth and no-photo-upload preferences in `PREFERENCES.md` and pruned completed/declined entries from `SUGGESTIONS.md`.
- **Skill link decoding fix, live `/skills/` search, parity checker & weekly link audit**:
  - Fixed multi-word skill URL decoding in `assets/js/skills-page.js` (`raw.replace(/\+/g, ' ')` before `decodeURIComponent`), fixing Liquid `cgi_escape` links such as `?tag=Vector+CANalyzer`, `?tag=CAN+Bus`, and `?tag=ROS+2` while keeping `C%2B%2B` (`C++`) and `C%23` (`C#`) intact.
  - Added a live client-side search/filter bar with clear button and live match counter to `/skills/` (`assets/js/skills-page.js`, `assets/css/main.scss`).
  - Added `scripts/check_profile_parity.py` verifying 26 parity checks between `elmusleh.github.io` and `career-hub` (`CANDIDATE_PROFILE.md` & `cv/src/body.tex`).
  - Added `.github/workflows/link-check.yml` for weekly scheduled (and manual) `linkinator` external-link audits.
- **Auto-detected technical skills, CI checks & zero-removal single-source-of-truth polish**:
  - Upgraded `scripts/generate_skills_feed.py` with boundary-safe regex auto-detection across all 6 collections (`experience`, `projects`, `publications`, `education`, `certifications`, `posts`), `--sync-tags` front-matter synchronization (58 documents, 96 canonical technical skills), and `--check` CI verification.
  - Fixed `assets/js/skills-page.js` substring fallback bug that caused unrelated skill tags containing `"c"` to falsely resolve to `"C"`.
  - Restored `_certifications/2014-09-01-half-tuition-scholarship.md` with accurate tuition-reduction framing (zero removals from personal record) and added dedicated 2026 award pages (`2026-09-20-iaa-transportation-hackathon.md`, `2026-06-15-ai-robotics-hackathon-berlin.md`).
  - Exposed `Projects`, `Publications`, `Certifications`, `Skills`, and `Blog Posts` in `_data/navigation.yml`; organized secondary personal profiles under a collapsible `More profiles` toggle in `_includes/author-profile.html` (keeping all personal links intact); organized earlier general courses under collapsible groups on `_pages/certifications.md`.
  - Added `.github/workflows/site-check.yml` to enforce JS syntax, `skills-feed.json` freshness, YAML front matter, trailing newlines, and local asset links on every push/PR.
- **Full profile alignment & UX fixes**:
  - Removed top CV/vCard/Calendly download bar from homepage (`_pages/about.md`), tightened executive summary, and removed the LLM N.B. note.
  - Fixed desktop sidebar horizontal scrollbar (`_sass/layout/_sidebar.scss`: `overflow-x: hidden` and desktop line wrapping) and shortened sidebar location to `Germany` (`_config.yml`).
  - Fixed `"Published in ..."` label on Experience/Education detail pages (`_layouts/single.html`) and fixed `C#` tag splitting bug + routed portfolio page skill pills to `/skills/?tag=...` (`_includes/tag-list.html`).
  - Upgraded `Technical Skills` to 6 CV-aligned categories sorted by evidence count (`assets/js/skills-cloud.js`, `assets/css/main.scss`), fixed reverse sorting, double-escaping, and `C`/`C++`/`C#` matching in `assets/js/skills-page.js`, normalized tags across all 23 portfolio documents, and regenerated `assets/skills-feed.json`.
  - Completed `_education/` with coursework bullets & detail bodies, aligned `_experience/` (including cleaned 2016/2017 GIS internships), fixed Smartphone IMU publication date (`Feb 2020`) & publication category labels, removed non-merit `2014-09-01-half-tuition-scholarship.md`, filtered awards out of homepage `Certifications & Workshops`, and added clickable links to `Hackathon Awards`.
- **Homepage fixes**: fixed broken `Education` section rendering (prevented Kramdown GFM from misparsing `|` pipes in `*venue | excerpt*` as a table and added trailing newline + focus-areas body to `2026-Deggendorf-Institute-of-Technology.md`) and restored `Projects` on the homepage to the top 3 most recent projects (`slice: 0, 3`).
- **Projects & Visuals**: added and polished 2026 project pages (`CareArm`, `JETANK`, `Autonomous Elevator-Riding Robot` with Gazebo simulation & ROS 2 state-machine figures, `TurtleBot3 AutoRace`, `VEGA Urban Forestry Platform`, and `Independent YouTube Playlist Manager`), fixing the missing `/projects/2026-JETANK-Autonomous-Bottle-Cap-Collector/` page and removing leaked draft notes.
- **Profile, Experience & Education**: added DIT M.Eng. Intelligent Robotics, updated Google AI Professional Certificate and Eclipse XFSC ORCE workshop entries (removing duplicate `Workshop_ORCE.md`), refreshed Bosch/ALTEN/NEVS/Freelance entries (removing duplicate bullet blocks and fixing NEVS thesis link), updated German to B1+, and cleaned stray lines from publication summaries.
- **Contact & Assets**: fixed LinkedIn handle (`el-musleh`) in `_config.yml`, fixed broken contact card link (`el-musleh_contacts.vcf`) and refreshed vCard details (email, Cham address, title), updated `files/misc/Mohammad_El_Musleh_enCV.pdf` to the latest CV, and removed unused AcademicPages `talkmap*` / `simple-debug.html` files.

## 2026-11-14

- Baseline cleanup: fixed ESLint, Stylelint, and Markdownlint errors; verified Jekyll build.
- UI improvements: improved dark/light color contrast, card gaps/design for blog list, clearer "Social Links" toggle, switched comments to utterances (GitHub issues).

## 2026-08-26

- Added the project changelog required for workspace consistency.
