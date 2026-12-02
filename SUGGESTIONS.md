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

8. Add real hardware photos (CareArm arm, JETANK robot, self-balancing Tumbller bench) to `_projects/`. — Priority 74% (High value) [Professionalism]
   What: Store compressed hardware photos in `images/projects/` and embed them in the `CareArm`, `JETANK`, and `VEGA` project pages.
   Why: Recruiters clicking from your Work Samples PDF or CV immediately see physical proof of your hands-on robotics builds alongside the technical write-ups.
   How: Resize photos to ~1200px width in `images/projects/` and add `![caption](/images/projects/<file>.jpg)` near the top of each project page.
   Status: ⏳ Unimplemented
   Reason Deferred: Hardware photos are not yet stored in the repository.

9. Generate a `career-hub` CV/profile parity check script against `elmusleh.github.io`. — Priority 72% (High value) [Best practices]
   What: Add a lightweight Python check comparing dates, titles, and projects between `elmusleh.github.io` and `CANDIDATE_PROFILE.md` so the website stays the synchronized single source of truth.
   Why: Prevents dates or new projects from drifting between the public portfolio and job applications.
   How: Write a read-only script `scripts/check_profile_parity.py` reporting any title or date mismatch.
   Status: ⏳ Unimplemented
   Reason Deferred: Awaiting user prioritization.

10. Add a weekly scheduled external-link audit workflow (`linkinator`) on GitHub Actions. — Priority 64% (Nice to have) [Best practices]
    What: Run `linkinator` weekly against `https://elmusleh.github.io` to catch broken external URLs (GitHub files, DiVA PDF, Credly badges, YouTube demos).
    Why: External hosts move or expire URLs over time even when local site files do not change.
    How: Add a weekly `schedule` workflow `.github/workflows/link-check.yml` running `npm run audit:links`.
    Status: ⏳ Unimplemented
    Reason Deferred: Awaiting user prioritization for scheduled network CI checks.

11. Attach public certificate PDFs/images to the 2026 IAA Transportation and Hacklab Berlin award pages. — Priority 60% (Nice to have) [Professionalism]
    What: Place exported certificate files under `files/certifications/award/` and link them from the two new 2026 award pages.
    Why: Gives visitors direct visual proof of both 1st-place wins alongside the Black Forest and Carlsberg certificates.
    How: Copy the certificate files into `files/certifications/award/` and add download links to both Markdown files.
    Status: ⏳ Unimplemented
    Reason Deferred: Certificate files are not yet placed in `files/certifications/award/`.

12. Add a live search/filter input on `/skills/` for instant skill lookup across all 58 indexed pages. — Priority 55% (Nice to have) [UX]
    What: Render a client-side search box at the top of `/skills/` that filters visible skills live as visitors type.
    Why: With 96 auto-detected technical skills across 58 pages, typing "ROS" or "CAN" lets recruiters jump straight to matching evidence.
    How: Add an `<input type="search">` in `assets/js/skills-page.js` filtering `.skill-section` elements on `input`.
    Status: ⏳ Unimplemented
    Reason Deferred: Nice-to-have UX polish; awaiting user prioritization.
