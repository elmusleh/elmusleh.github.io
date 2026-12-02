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
   What: Optimize existing images for faster page loads.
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

8. Add `rel="noopener noreferrer"` automatically to external links on portfolio pages. — Priority 62% (Nice to have) [Security]
   What: Ensure external links opening in new tabs or referencing third-party hosts include `rel="noopener noreferrer"` per `GUIDELINES.md`.
   Why: Prevents reverse-tabnabbing and aligns with the repository's documented link standard.
   How: Add `rel="noopener noreferrer"` in `_includes/author-profile.html` and external link templates.
   Status: ⏳ Unimplemented
   Reason Deferred: Awaiting user prioritization.

9. Add an RSS/JSON feed validation check to `.github/workflows/site-check.yml`. — Priority 50% (Nice to have) [Best practices]
   What: Validate `_data/navigation.yml` and `_pages/` permalinks in CI to catch duplicate permalinks or dead internal nav routes.
   Why: Catches broken header navigation links before they deploy to GitHub Pages.
   How: Extend the Python validation block in `site-check.yml` to verify every URL in `_data/navigation.yml` resolves to a page permalink.
   Status: ⏳ Unimplemented
   Reason Deferred: Awaiting user prioritization.

10. Add a print-friendly `@media print` stylesheet for `elmusleh.github.io`. — Priority 48% (Nice to have) [Professionalism]
    What: Hide the top nav, footer, and interactive search controls when someone prints a profile or project page to PDF.
    Why: Produces clean, readable PDF printouts if a recruiter saves a project page directly from the browser.
    How: Add a compact `@media print` block at the bottom of `assets/css/main.scss`.
    Status: ⏳ Unimplemented
    Reason Deferred: Minor polish; awaiting user prioritization.
