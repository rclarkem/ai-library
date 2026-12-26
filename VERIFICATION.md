# Verification — 2026-11-30

Passed:
- Generated 37 unique catalog entries: 30 skills and 7 prompts.
- Checked all 30 skill ZIP archives for integrity and the expected SKILL.md entry.
- Verified all upstream ZIPs include the unchanged MIT license.
- Compared every vendored file with the downloaded upstream checkout: unchanged.
- Checked required name/description metadata for the three personal skills.
- JavaScript syntax checks for the application and generated catalog.
- Local HTTP preview returned 200.
- Browser interaction checks: search, item details, editable prompt variables, selected workflow bundling, handoff generation and transfer, math-tutor template assembly, explicit local save and persistence after reload.
- Browser error log was empty after these workflows.

Limits:
- The skill-creator quick validator could not run because PyYAML was unavailable; required metadata was checked with a dependency-free fallback.
- No GitHub Pages deployment was performed, as the requested delivery is a ready-to-upload package.
- No live Claude or LM Studio inference test was performed. Model adherence and tool-dependent upstream workflows depend on the chosen model and agent environment.
- Desktop browser interactions were checked; responsive CSS is included but a separate mobile browser pass was not performed.

## Simplified interface update

- Removed the manual handoff builder and session bundle views, controls, and handlers.
- Verified Create handoff and Resume work shortcuts open their self-contained prompts in the browser.
- Verified the math-tutor templator still assembles its Unicode instructions.
- Confirmed existing browser-saved prompts still load after the update.
- Browser console reported no errors during these checks; JavaScript syntax check passed.
- The generated catalog still has 37 published entries. Browser-local entries are separate and are not included in the package.

## Deployment cache fix

The simplified HTML originally reused the previous version's asset URLs. Cached JavaScript could attach filter handlers, then fail on a removed builder control before initial rendering or shortcut registration. The old CSS also lacked the shortcut card styles. The build now emits content-hashed filenames for CSS, catalog, and application JavaScript and updates all three HTML references. Checked that each referenced asset exists, matches its source, and has the expected SHA-256 filename.

## Design and theme update

- Added Reina Mitchell attribution with a link to `https://reinamitchell.com` in the footer.
- Added light and dark themes with a no-flash initial theme reader, system preference fallback, and browser-local persistence.
- Checked the theme toggle in both directions and confirmed the accessible label changes.
- Checked the initial page after reload: the catalog renders immediately without needing to switch filters.
- Checked both session shortcut buttons open the intended prompts.
- Checked the updated hashed assets and application syntax after rebuilding.
- Reviewed the updated editorial field-notes direction in both themes: contrasting rail, sharper cards, visible grid texture, and distinct handoff/resume accents.
- Increased dark-mode contrast for body copy, secondary text, borders, buttons, placeholders, and the hero headline; verified the computed hero accent color is now `rgb(184, 203, 200)` against the dark surface.

## Control-room visual update

- Reworked the visual system around the supplied Ledgerwell-style reference: technical black surfaces, lime signal color, uppercase system labels, thin construction lines, oversized editorial typography, and an orbital workflow map.
- Replaced rounded dashboard treatment with square technical panels and a denser library grid while preserving the light theme and readable dark-mode contrast.
- Confirmed the generated page exposes the technical hero, session shortcuts, library filters, Matt Pocock attribution, and Reina Mitchell footer link after a clean build.

## Local library backup

- Added **Export local data** and **Import JSON** controls beside the library filters.
- Export includes browser-saved prompts and favorite item IDs in a versioned `workbench-local-library.json` file.
- Import validates the file format, merges local prompts, restores favorites, and writes only to browser `localStorage`.
- No account, API connection, analytics, or server-side storage is involved; users can place the exported JSON in their own cloud storage and import it elsewhere.

## Prompt metadata and ownership

- Added version, last-updated date, model compatibility, and source fields to the Prompt templator.
- Downloaded prompts include those fields as Markdown frontmatter; saved local prompts retain them in browser storage and JSON backups.
- Published catalog entries expose metadata in their detail view and are explicitly read-only. Repository owners update published skills and prompts through source Markdown frontmatter and the build script.
- Primary action buttons now use dark text on the lime accent for readable contrast.

## Agent skill bundle

- Added **Export skills for agent**, separate from the Workbench local backup export.
- The agent bundle includes every published `SKILL.md`, metadata, stable folder paths, and installation guidance for Claude Code, Codex, and other agent environments.
- Prompts remain excluded from the agent bundle and continue using the Workbench backup JSON format.

## Skill dependencies

- Added **Copy with dependencies** and **Download ZIP with dependencies** for the 9 published skills that call other skills, including indirect calls. The detail panel lists them and no longer describes these skills as self-contained.
- The build detects `call`/`calls`/`calling the Skill tool` lines with quoted skill names, in `SKILL.md` and supporting Markdown files. Differently worded calls are not detected; recheck after updating the upstream snapshot.
- Cross-checked quoted skill names on every line mentioning the Skill tool against the detected direct calls: none missing.
- Checked the 9 new ZIPs for integrity and listed their skill folders. The existing single-skill ZIPs are unchanged.
- Headless Chrome checks on a local copy: button visibility, ZIP link and panel text for grill-me, wayfinder, tdd, teach, research-brief and math-tutor; combined copy sections (clipboard stubbed); plain copy still contains only the selected skill. No script errors were captured after page load. Reviewed the grill-me panel at 1300px and 500px widths.
- Not tested: pasting a combined copy into a live model, or installing a dependency ZIP in Claude Code.

## Agent export and favorites import fixes

- **Export skills for agent** previously included only each `SKILL.md`. Each skill now also has a `files` list with its supporting Markdown, shell script templates, `agents/openai.yaml`, and the MIT license for upstream skills. The bundle format version is now 2.
- In headless Chrome, captured the exported bundle and compared it with every single-skill ZIP: 30 skills, 109 files, matching paths and text contents. File permissions are not part of the bundle.
- **Import JSON** now adds favorites to the existing ones instead of replacing them. Checked a backup with new, duplicate, unknown and non-string favorite IDs, a repeat import, an empty favorites list, and an invalid file. Existing favorites were kept in memory and browser storage. No script errors were captured after page load.
- Removed the outdated README statement that nothing was deployed.
- Not tested: giving the exported bundle to an agent to install.

## Works in plain chat filter

- Added `compatibility.json` with a tag for each of the 37 published entries, a **Works in plain chat?** filter, and the tag and any note in the detail panel. The build reported no missing or unknown IDs. Upstream skill files are unchanged.
- Headless Chrome on a temporary copy: 37 entries with no tag filter; 17 chat-ready, 9 chat with limits, 11 needs agent. Checked combinations with the source, type, Saved and search filters, an empty result, and detail text for grill-me, tdd, wizard, math-tutor and research-question.
- A browser-saved prompt appeared only without a tag filter, and its detail panel showed no tag. No script errors were captured after page load.
- Reviewed the filter and the grill-me panel in dark mode at 1300px and 500px (filter) and 500px (panel). Light mode was not checked.
- Tags are judgements from reading the main instructions (long lines were truncated; supporting files were not reread). They have not been tested with a live model.
- Not tested: the build's invalid-tag and missing-ID messages.

## Links to individual items

- Opening an item sets the address to `#library/<id>`. ✕, Escape and Back close it, and published items have a **Copy link** button.
- Headless Chrome against a local server: open from a card title, the Open button and a home page shortcut; Back and Forward; ✕ and Escape; reload with an item open; following a link directly, then closing it; changing the address between items and views; unknown and malformed IDs; and opening and deleting a browser-saved prompt, which has no Copy link button. Search text and results were kept after Back. The copied link (clipboard stubbed) matched the item. No script errors were captured.
- Reviewed the panel with the new button in dark mode at 1300px and 500px.
- Not tested: Safari, Firefox, a real phone's Back gesture, light mode, or links on the published site.

## Size estimates

- The item panel shows an estimated token count (characters ÷ 4, rounded) for **Copy text**, plus **Copy with dependencies** where offered. Items with supporting files but no dependencies also show those files' size, which **Copy text** leaves out.
- Headless Chrome against a local server: for all 37 published entries, the figures matched the estimate of the text each button actually copied (clipboard stubbed), and the supporting-files figure appeared only where expected. Typing in a placeholder field updated the figure, and clearing it restored it. No script errors were captured.
- Reviewed the grill-me panel in light mode at 1300px and dark mode at 500px.
- Not tested: the estimates against any model's tokenizer.

## Selecting items

- **Select items** adds checkboxes to the cards and a bar with **Select all shown**, **Export selected for agent**, **Save selected** and **Clear**. The selection is separate from saved items and is cleared when selecting ends.
- The selected export adds every required skill and the bar names them before exporting. Prompts can be saved but are left out of the agent export.
- Headless Chrome against a local server (downloads captured in the page): selection kept across search, filters, opening an item and starring; hidden selections counted; button states; exporting grill-me included grilling; selecting everything produced the same skills as **Export skills for agent**; each single-skill export included all its required skills. No script errors were captured.
- Checked that the bar stays at the top while scrolling, and that the selected card outline shows in light and dark mode. Reviewed screenshots at 1300px and 500px.
- Not tested: giving a selected export to an agent, keyboard-only use, or a screen reader.

## Larger Getting started text

- Increased the paragraph text on the Getting started page from 11.52px to 14px. Other text is unchanged.

## Old asset cleanup

- Deleted 18 old files from `docs/assets/`: 16 versions replaced more than three hours earlier and 2 never referenced by any version of the page on `main`. GitHub Pages sent `cache-control: max-age=600` for the page and the script checked. Seven more recently replaced files were left in place; the next build is expected to remove them.
- The build now removes other hashed asset files, except those used by the new build or by `docs/index.html` on `origin/main`.
- In temporary copies of the repository: unchanged content left `index.html` unchanged and removed the 7 older files; editing `app.js` kept the published script and the new one, and a second edit removed the intermediate one; files not matching the generated name pattern were kept; with no `origin/main` ref, outside a Git repository, or without Git available, the build kept old files and said so.
- Not tested: a browser holding an old cached page after the files are removed.

## Build check on pull requests

- Added `scripts/check_build.py` and `.github/workflows/check-build.yml`. The script builds in a temporary copy without `.git` and compares the result with `docs/`.
- A rebuild in a fresh clone modified all 39 ZIPs although the sources were unchanged, so ZIPs are compared by entry names, contents and executable bits.
- Local runs: the current repository and a fresh clone passed, and the repository's file list and Git status were unchanged by the check. It failed for an unrebuilt `app.js`, prompt or skill supporting file; a changed executable bit; a new asset left out; a leftover ZIP; a corrupt ZIP; and a build error. It passed after a rebuild.
- Not covered: build warnings do not fail the check. The GitHub workflow had not run when this was written.

## Categories

- Added `categories.json` (8 categories; each of the 37 published entries has one primary and up to one secondary category), a category chip row with counts, the primary category on each card, and all categories in the detail panel. Upstream skill files are unchanged. The build reported no missing or unknown IDs.
- Headless Chrome against a local server, 32 checks passed with no script errors captured: 37 entries with no chip; chip totals Code 12, Research 4, Planning & decisions 9, Issues & tickets 7, Handoffs & sessions 7, Writing & communication 6, Learning 2, Setup & workflow 3; Code plus Research showed 15 (an item in both counted once).
- Chips combined as expected with the Prompts type button, source, plain-chat tag, search and Saved; chip counts updated to match the other filters; an empty result showed the empty message. Select all shown selected only the filtered items. A browser-saved prompt appeared only with no chip chosen.
- Screenshots reviewed in light and dark mode at 1200px. The chip row wraps onto two lines there. Narrower widths and a phone were not checked.
- In temporary copies of the repository, the build stopped for an unknown category, an empty list and a repeated category, and warned for a missing item and an unknown item ID.
- Categories are judgements from the item descriptions and opening text; supporting files were not reread. No item is specific to Jira, so there is no Jira category.
- Not tested: Safari, Firefox, a real phone, screen readers, keyboard-only use.
