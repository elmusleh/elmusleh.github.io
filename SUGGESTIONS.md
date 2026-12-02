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

9. Attach public certificate PDFs/images to the 2026 IAA Transportation and Hacklab Berlin award pages. — Priority 60% (Nice to have) [Professionalism]
   What: Place exported certificate files under `files/certifications/award/` and link them from the two new 2026 award pages.
   Why: Gives visitors direct visual proof of both 1st-place wins alongside the Black Forest and Carlsberg certificates.
   How: Copy the certificate files into `files/certifications/award/` and add download links to both Markdown files.
   Status: ⏳ Unimplemented
   Reason Deferred: Certificate files are not yet placed in `files/certifications/award/`.

10. Add a unit test file for `assets/js/skills-page.js` URL parsing and matching to `.github/workflows/site-check.yml`. — Priority 68% (Nice to have) [Best practices]
    What: Run a small Node test in CI verifying `cgi_escape`-encoded tags (`Vector+CANalyzer`, `C%2B%2B`, `C%23`, `CI%2FCD`, `C`) decode and match exact keys in `assets/skills-feed.json`.
    Why: Prevents regressions like the `+`-as-space decoding bug from breaking multi-word skill links in future edits.
    How: Save a `scripts/test_skills_links.mjs` script and invoke `node scripts/test_skills_links.mjs` inside `site-check.yml`.
    Status: ⏳ Unimplemented
    Reason Deferred: Awaiting user prioritization.

11. Add keyboard shortcut (`/`) to focus the `/skills/` search bar and Esc to clear it. — Priority 42% (Nice to have) [UX]
    What: Let technical visitors press `/` on `/skills/` to jump into the live search box and `Escape` to reset the filter.
    Why: Small developer-friendly touch that makes browsing 96 skills effortless.
    How: Attach a lightweight `keydown` listener inside `createSearchControls` in `assets/js/skills-page.js`.
    Status: ⏳ Unimplemented
    Reason Deferred: Minor polish; awaiting user prioritization.

12. Run `scripts/check_profile_parity.py` automatically from `career-hub/scripts/run_tests.sh` when `elmusleh.github.io` is present locally. — Priority 66% (Nice to have) [Best practices]
    What: Add an optional parity check hook in `career-hub` so whenever you edit `CANDIDATE_PROFILE.md` or `cv/src/body.tex`, you immediately see if `elmusleh.github.io` needs a matching update.
    Why: Keeps both repositories permanently synchronized as one unified personal record.
    How: Invoke `~/dev/elmusleh.github.io/scripts/check_profile_parity.py` from a small wrapper test when the sibling repo exists.
    Status: ⏳ Unimplemented
    Reason Deferred: Awaiting user prioritization.
