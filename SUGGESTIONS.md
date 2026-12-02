# Suggestions

### Post-Implementation Suggestions

1. Rebuild and commit `assets/js/main.min.js` via `npm run build:js` in CI so JS changes ship to production. — Priority 75% (High value) [Best practices]
   What: The bundled `main.min.js` is gitignored but required at runtime; ensure CI rebuilds it on every deploy.
   Why: Otherwise source edits never reach the live site.
   How: Add `npm run build:js` to the deploy workflow before pushing.
   Status: ⏳ Unimplemented
   Reason Deferred: Awaiting deployment pipeline setup.

2. Add a Playwright config and run the a11y focus test in CI against the built site. — Priority 70% (High value) [Best practices]
   What: There is an e2e test but no config or CI wiring.
   Why: Catches regressions in keyboard focus visibility.
   How: Create `playwright.config.js` pointing at `_site`, add a GitHub Actions job.
   Status: ⏳ Unimplemented
   Reason Deferred: Requires CI setup.

3. Convert portfolio images to WebP and use responsive srcset. — Priority 60% (Nice to have) [Performance]
   What: Optimize images for faster page loads.
   Why: Improves Lighthouse performance score.
   How: Use an image optimization script and update templates.
   Status: ⏳ Unimplemented
   Reason Deferred: Needs asset pipeline decision.

4. Add a skip-to-content link and audit ARIA labels. — Priority 65% (High value) [Accessibility]
   What: Improve keyboard/screen-reader navigation.
   Why: Meets WCAG expectations and Lighthouse a11y threshold.
   How: Add skip link in layout and run axe audit.
   Status: ⏳ Unimplemented
   Reason Deferred: Pending design review.

5. Enable HTML/CSS minification in production. — Priority 50% (Nice to have) [Performance]
   What: Uncomment `jekyll-minifier` or add post-build minify step.
   Why: Reduces payload size.
   How: Enable plugin in `_config.yml` and verify build.
   Status: ⏳ Unimplemented
   Reason Deferred: Need to confirm GitHub Pages plugin support.

6. Add JSON-LD structured data for Person/Article pages. — Priority 55% (Nice to have) [SEO]
   What: Improve search engine understanding.
   Why: Better rich results and SEO score.
   How: Add schema.org snippets in head include.
   Status: ⏳ Unimplemented
   Reason Deferred: Content review needed.

7. Implement dark-mode toggle persistence across sessions. — Priority 45% (Nice to have) [UX]
   What: Persist theme choice in localStorage (already partially there) and sync UI.
   Why: Consistent experience for returning visitors.
   How: Verify toggle state restoration on load.
   Status: ⏳ Unimplemented
   Reason Deferred: Minor polish.

8. Add a GitHub Actions PR/push verification workflow for YAML front matter, local assets, and leaked-draft checks. — Priority 80% (High value) [Security]
   What: Run a fast CI check on every push to `master` that validates `_config.yml`, collection front matter, local `/files/` and `/images/` targets, and blocks internal draft phrasing or outdated personal contact info.
   Why: Prevents broken contact links (`elmusleh_contacts.vcf`), wrong social handles (`elmusleh` vs `el-musleh`), or internal notes from ever going live on GitHub Pages.
   How: Add `.github/workflows/site-check.yml` running the Python validator against `_config.yml` and all Markdown collections on push and pull request.
   Status: ⏳ Unimplemented
   Reason Deferred: Awaiting user prioritization.

9. Add real hardware photos (CareArm arm, JETANK robot, self-balancing Tumbller bench) to `_projects/`. — Priority 74% (High value) [Professionalism]
   What: Store compressed hardware photos in `images/projects/` and embed them in the `CareArm`, `JETANK`, and `VEGA` project pages.
   Why: Recruiters clicking from your Work Samples PDF or CV immediately see physical proof of your hands-on robotics builds alongside the technical write-ups.
   How: Resize photos to ~1200px width in `images/projects/` and add `![caption](/images/projects/<file>.jpg)` near the top of each project page.
   Status: ⏳ Unimplemented
   Reason Deferred: Hardware photos are not yet stored in the repository.

10. Trim personal social links (Facebook, Instagram, Goodreads) from the portfolio sidebar. — Priority 68% (Nice to have) [Professionalism]
    What: Keep only professional/academic links (Email, GitHub, LinkedIn, Google Scholar, ORCID, YouTube, XING) in `_config.yml`'s `author` block.
    Why: Keeps the sidebar compact so visitors never need to scroll vertically to reach GitHub/LinkedIn and focuses recruiter attention on engineering profiles.
    How: Comment out `facebook`, `goodreads`, and `instagram` under `author:` in `_config.yml`.
    Status: ⏳ Unimplemented
    Reason Deferred: Personal preference — awaiting user confirmation on which social accounts to keep public.

11. Expose `Projects`, `Publications`, and `Skills` links in the top header navigation (`_data/navigation.yml`). — Priority 72% (High value) [Professionalism]
    What: Uncomment `Projects`, `Publications`, and `Skills` in `_data/navigation.yml` next to `Blog Posts`.
    Why: Currently only `Blog Posts` appears in the top bar; visitors reading a project or publication cannot jump straight to `/projects/` or `/skills/` without returning to the homepage.
    How: Add `Projects` (`/projects/`), `Publications` (`/publications/`), and `Skills` (`/skills/`) under `main:` in `_data/navigation.yml`.
    Status: ⏳ Unimplemented
    Reason Deferred: Kept existing minimal header nav until user confirms desired top-bar links.

12. Automate `scripts/generate_skills_feed.py` via a GitHub Actions workflow or pre-commit hook. — Priority 76% (High value) [Best practices]
    What: Run `python3 scripts/generate_skills_feed.py` automatically whenever `_projects/`, `_experience/`, `_education/`, or `_publications/` change.
    Why: Prevents `assets/skills-feed.json` from ever going stale again when a new project or role is added.
    How: Add a pre-commit check or CI step that runs `generate_skills_feed.py` and fails if `git diff -- assets/skills-feed.json` is non-empty.
    Status: ⏳ Unimplemented
    Reason Deferred: Awaiting user prioritization of CI workflows for the site.

13. Curate or archive off-brand 2017 Udemy hacking/Photoshop & soft-skill entries in `_certifications/`. — Priority 65% (Nice to have) [Professionalism]
    What: Move 2017 courses (`Photoshop`, `Trojans`, `WiFi Hacking`, `Success`, `Preparation for Job Interviews`) out of the active `_certifications/` list or add a `featured: true` filter on `/certifications/`.
    Why: Keeps `/certifications/` laser-focused on robotics, embedded systems, C/C++/C#, and AI credentials when recruiters click "View all certifications & workshops".
    How: Add `featured: true` to engineering certifications or archive older non-engineering entries in `_drafts/`.
    Status: ⏳ Unimplemented
    Reason Deferred: Kept full historical archive intact per "complete profile" goal unless user wants older certs hidden.

14. Add dedicated award pages for the 2026 IAA Transportation and Hacklab Berlin 1st-place wins in `_certifications/`. — Priority 62% (Nice to have) [Professionalism]
    What: Create `_certifications/2026-09-20-iaa-transportation-hackathon.md` and `2026-06-15-ai-robotics-hackathon-berlin.md` (`type: award`) with certificate images/links.
    Why: Right now `/certifications/` shows Carlsberg (2020) and Black Forest (May 2026) under Awards, but is missing your two newest 1st-place hackathon wins.
    How: Add the two Markdown files mirroring `2026-05-10-black-forest-hackathon.md` and commit any public certificate PDFs/images to `files/certifications/award/`.
    Status: ⏳ Unimplemented
    Reason Deferred: Public certificate files for those two wins are not yet stored under `files/certifications/award/`.
