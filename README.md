# Workbench — a portable AI library

A static GitHub Pages app for finding, customizing and reusing skills, prompts and session context with Claude and LM Studio. Includes 27 Matt Pocock skills, 3 personal workflows, and 7 prompts including your engineering math tutor.

## Publish to GitHub Pages

1. Extract this package and create a public GitHub repository, for example `ai-library`.
2. Upload the **contents** of `ai-library/` into the repository root. You should see `docs/`, `skills/`, `prompts/`, and this README at the root. Upload the extracted files, not the ZIP itself. For browser uploads, upload large folders in batches if needed; Git is another option.
3. In repository **Settings → Pages**, choose **Deploy from a branch**, select **main** and **/docs**, then save.
4. Wait for the Pages deployment to finish. GitHub will display your published URL, normally `https://YOUR-USERNAME.github.io/ai-library/`.

The `docs/` folder is prebuilt. No npm install, AI API key, backend, custom domain, or build workflow is required. Links use relative paths and work under a repository subpath. The app uses hash navigation, so refreshing a view does not require server route rewrites.

[GitHub Pages setup documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)

## Use the app

- **Library:** search, filter, save favorites, inspect instructions, fill prompt placeholders, copy text, and download skill ZIPs. Prominent Create handoff and Resume work shortcuts open self-contained prompts: paste Create handoff in your current chat, then paste the agent-generated handoff and Resume work into your new chat.
- **Prompt templator:** load the engineering math tutor or a blank starting point; edit the role, format, method, extra instructions, and optional task. Copy or download the assembled prompt. “Save in this browser” adds a local library entry, separately from the published catalog. Each save creates a new entry. Remove local entries from their detail view.
- **Getting started:** Claude and LM Studio usage, source attribution, and persistence details.
- **Theme:** use the header toggle for light or dark mode. Your choice is saved in this browser and the initial theme is applied before the page paints to avoid a flash.

The math-tutor prompt preserves your instructions. The templator rearranges the section labels, while leaving the editable instruction content intact. You can use it for non-math prompts too.

## Good next additions

The library already covers the core workflow. The most useful additions that stay within scope are tags and collections for grouping prompts, a small changelog/version field for each entry, and model-specific copy formats. Local favorites and saved prompts can be backed up with **Export local data**, which creates a JSON file. Store that file in Google Drive, iCloud, Dropbox, or another location you trust, then use **Import JSON** on another device. The site never uploads or syncs that file itself.

## Ownership and metadata

Published skills and prompts are read-only in the web app. The repository owner updates their content and frontmatter, then rebuilds and publishes `docs/`. Prompt metadata fields include version, last updated date, compatible models, and source. The Prompt templator includes those fields when saving a local prompt or downloading a Markdown prompt with frontmatter. Browser-saved prompts are local copies and can be removed or exported by the user.

## Claude and LM Studio

For Claude chat or LM Studio, paste a selected prompt or skill into a new chat. For Claude Code, extract a downloaded skill folder into `.claude/skills/` in your project, then invoke `/skill-name`. Keep supporting files together. A ZIP includes one skill, not all other skills it may reference; add dependencies from the library when needed.

For LM Studio, you can save `adapters/base-system.txt` as a system prompt in a named Preset, then paste the chosen workflow, context and task into the user message. The same prompt text works in Claude chat. The library does not call either service or emulate agent capabilities.

Upstream skills may require tools, subagents, an issue tracker, other skills, or setup. Copying instructions does not supply these capabilities. Start with the Personal workflows for chat-only models. Supply only the instructions and context relevant to the task, leaving room for the model's response.

- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [LM Studio Presets](https://lmstudio.ai/docs/app/presets)
- [LM Studio model prompt templates](https://lmstudio.ai/docs/app/advanced/prompt-template)

## Add and update content

Add a prompt as `prompts/your-prompt.md`. Use `{{UPPERCASE_VARIABLE}}` placeholders for fields displayed in the detail panel. Add a skill as `skills/your-skill/SKILL.md`, with YAML `name` and `description` fields on single lines. Put supporting Markdown files inside that skill folder.

From the extracted library directory, rebuild with Python 3:

```sh
python3 scripts/build.py
```

Commit both the source changes and the regenerated `docs/` files. GitHub Pages serves the prebuilt catalog; editing a source prompt without rebuilding does not change the website. Exported local prompts must be added to `prompts/` and rebuilt to become available across devices.

The full upstream snapshot is in `vendor/mattpocock-skills/`; the app indexes its `engineering` and `productivity` categories. Keep your changes in `skills/` and `prompts/`. To update upstream, obtain a fresh checkout, review changes, replace the vendor snapshot, update its SHA/date in `sources.lock.json`, and rebuild. There are no automatic updates.

## Preview locally

```sh
python3 -m http.server 8765 --directory docs
```

Open `http://localhost:8765`. Stop the server with Ctrl+C. The hosted app has no runtime package dependencies.

## Storage

The published catalog is public and shared across devices. Favorites and explicitly saved prompts use browser localStorage and do not sync. Draft fields and generated prompts stay in memory and are cleared on reload; download what you want to keep. The app has no AI API calls, analytics, backend, or automatic uploads. Hosting providers still receive normal page and asset requests.

## Credit and license

**Matt Pocock** created the upstream skills collection: **[mattpocock/skills](https://github.com/mattpocock/skills)**. His engineering and productivity skills are included as an unmodified snapshot and labeled “Matt Pocock” throughout the app. This project is an independent library interface and does not imply his endorsement.

The imported collection is copyright © 2026 Matt Pocock and distributed under the MIT license. The complete original license is preserved at `vendor/mattpocock-skills/LICENSE`, included in every upstream skill ZIP, and published at `docs/MATT-POCOCK-LICENSE.txt`. The exact upstream revision and source URL are recorded in `sources.lock.json`. Retain the license when redistributing copies or substantial portions.

Personal workflows and the math-tutor prompt are separate from Matt Pocock's source collection.

The site footer credits both the upstream author and **Reina Mitchell**, with a link to [reinamitchell.com](https://reinamitchell.com).

## Verification

Validated the catalog generator and JavaScript syntax. Browser checks from the original version are recorded in VERIFICATION.md; the simplified version is checked separately. See `VERIFICATION.md` for final checks and known limits. No GitHub repository was created and no deployment was made; this is the requested ready-to-upload package.

## Updating an existing deployment

Replace the changed files from this package in your existing repository and commit them. Keep Pages set to `main` and `/docs`. The handoff and session bundle builders have been removed; Create handoff and Resume work are now prominent agent prompts. Existing browser-saved prompts and favorites retain their storage keys.

The build generates content-versioned assets under `docs/assets/` so browsers do not reuse outdated scripts or styles after an update. Commit the regenerated `docs/index.html` and `docs/assets/` along with the other build outputs. Run the build after editing JavaScript or CSS as well as library content.
