# Changelog

## 2026-12-02

- **Homepage fixes**: fixed broken `Education` section rendering (prevented Kramdown GFM from misparsing `|` pipes in `*venue | excerpt*` as a table and added trailing newline + focus-areas body to `2026-Deggendorf-Institute-of-Technology.md`) and restored `Projects` on the homepage to the top 3 most recent projects (`slice: 0, 3`).
- **Projects & Visuals**: added and polished 2026 project pages (`CareArm`, `JETANK`, `Autonomous Elevator-Riding Robot` with Gazebo simulation & ROS 2 state-machine figures, `TurtleBot3 AutoRace`, `VEGA Urban Forestry Platform`, and `Independent YouTube Playlist Manager`), fixing the missing `/projects/2026-JETANK-Autonomous-Bottle-Cap-Collector/` page and removing leaked draft notes.
- **Profile, Experience & Education**: added DIT M.Eng. Intelligent Robotics, updated Google AI Professional Certificate and Eclipse XFSC ORCE workshop entries (removing duplicate `Workshop_ORCE.md`), refreshed Bosch/ALTEN/NEVS/Freelance entries (removing duplicate bullet blocks and fixing NEVS thesis link), updated German to B1+, and cleaned stray lines from publication summaries.
- **Contact & Assets**: fixed LinkedIn handle (`el-musleh`) in `_config.yml`, fixed broken contact card link (`el-musleh_contacts.vcf`) and refreshed vCard details (email, Cham address, title), updated `files/misc/Mohammad_El_Musleh_enCV.pdf` to the latest CV, and removed unused AcademicPages `talkmap*` / `simple-debug.html` files.

## 2026-11-14

- Baseline cleanup: fixed ESLint, Stylelint, and Markdownlint errors; verified Jekyll build.
- UI improvements: improved dark/light color contrast, card gaps/design for blog list, clearer "Social Links" toggle, switched comments to utterances (GitHub issues).

## 2026-08-26

- Added the project changelog required for workspace consistency.
