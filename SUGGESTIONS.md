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
