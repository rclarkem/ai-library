# Workbench — a portable AI library

A static GitHub Pages app for finding, customizing and reusing skills, prompts and session context with Claude and LM Studio.

## Use the app

- **Library:** search, filter (by source, plain-chat tag, type and category), save favorites, select several items to save or export their skills for an agent (required skills are added automatically), inspect instructions, fill prompt placeholders, copy text, and download skill ZIPs. Each item has its own address (for example `#library/matt-grill-me`), with a **Copy link** button for published items; prompts saved in your browser open only in that browser. The item panel shows an estimated size in tokens (about four characters each) for what each copy button copies; it is a rough guide, not a model’s actual count. Prominent Create handoff and Resume work shortcuts open self-contained prompts: paste Create handoff in your current chat, then paste the agent-generated handoff and Resume work into your new chat.
- **Prompt templator:** load the engineering math tutor or a blank starting point; edit the role, format, method, extra instructions, and optional task. Copy or download the assembled prompt. “Save in this browser” adds a local library entry, separately from the published catalog. Each save creates a new entry. Remove local entries from their detail view.
- **Getting started:** Claude and LM Studio usage, source attribution, and persistence details.
- **Theme:** use the header toggle for light or dark mode. Your choice is saved in this browser and the initial theme is applied before the page paints to avoid a flash.

The math-tutor prompt preserves your instructions. The templator rearranges the section labels, while leaving the editable instruction content intact. You can use it for non-math prompts too.

## Good next additions

The library already covers the core workflow. The most useful additions that stay within scope are tags and collections for grouping prompts, a small changelog/version field for each entry, and model-specific copy formats. Local favorites and saved prompts can be backed up with **Export local data**, which creates a JSON file. Store that file in Google Drive, iCloud, Dropbox, or another location you trust, then use **Import JSON** on another device. Importing adds the file’s favorites to the ones already in that browser. The site never uploads or syncs that file itself.

## Ownership and metadata

Published skills and prompts are read-only in the web app. The repository owner updates their content and frontmatter, then rebuilds and publishes `docs/`. Prompt metadata fields include version, last updated date, compatible models, and source. The Prompt templator includes those fields when saving a local prompt or downloading a Markdown prompt with frontmatter. Browser-saved prompts are local copies and can be removed or exported by the user.

The **Export skills for agent** control creates a separate `workbench-agent-skills.json` bundle containing each published skill’s `SKILL.md`, supporting files, metadata, the MIT license for upstream skills, and installation guidance for Claude Code, Codex, and other agent environments. Give that file to an agent and ask it to create one skill folder per entry in the environment's supported skills directory. Prompts are intentionally excluded from this bundle; they remain part of the Workbench backup format.

## Claude and LM Studio

For Claude chat or LM Studio, paste a selected prompt or skill into a new chat. For Claude Code, extract a downloaded skill folder into `.claude/skills/` in your project, then invoke `/skill-name`. Keep supporting files together. Some skills call other skills. For those, the detail panel lists the dependencies, including indirect ones, and offers **Copy with dependencies** (one block of text with every needed skill and its supporting files, for chat) and **Download ZIP with dependencies** (one folder per skill, for Claude Code). The regular copy and ZIP include only the selected skill. The build detects dependencies from lines that say to call the Skill tool with a quoted skill name; plain `/skill-name` mentions, such as setup instructions for you to run yourself, are not bundled.

For LM Studio, you can save `adapters/base-system.txt` as a system prompt in a named Preset, then paste the chosen workflow, context and task into the user message. The same prompt text works in Claude chat. The library does not call either service or emulate agent capabilities.

Upstream skills may require tools, subagents, an issue tracker, other skills, or setup. Copying instructions does not supply these capabilities. Use the **Works in plain chat?** filter in the library: **Chat-ready** items do their main job in chat, though you may need to paste in material or save the output; **Chat with limits** items need you to do some steps yourself or lose some features; **Needs agent** items rely on an agent that can work with files or code, run helper agents, or use an issue tracker. The tags are judgements from reading the instructions, not model test results. Prompts saved in your browser have no tag. Supply only the instructions and context relevant to the task, leaving room for the model's response.

- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [LM Studio Presets](https://lmstudio.ai/docs/app/presets)
- [LM Studio model prompt templates](https://lmstudio.ai/docs/app/advanced/prompt-template)

## Add and update content

Add a prompt as `prompts/your-prompt.md`. Use `{{UPPERCASE_VARIABLE}}` placeholders for fields displayed in the detail panel. Add a skill as `skills/your-skill/SKILL.md`, with YAML `name` and `description` fields on single lines. Put supporting Markdown files inside that skill folder.

Give each published item a plain-chat tag in `compatibility.json`, keyed by its catalog ID (`personal-name` for your skills, `matt-name` for upstream skills, `prompt-filename` for prompts). Set `chat` to `ready`, `limited`, or `agent`, with an optional `note`. The build warns about missing or unknown IDs and stops on an invalid tag. Recheck tags after changing an item or updating the upstream snapshot.

Categories live in `categories.json`: a `categories` list (`id` and `label`, in display order) and an `items` map from catalog ID to a list of category IDs. The first ID in an item's list is its primary category, shown on its card; all of them are shown in its detail panel. Choosing several category chips shows items in any of them, combined with the other filters. The build warns about missing or unknown item IDs and stops on an unknown, empty or repeated category. Browser-saved prompts have no category and appear only when no category is chosen. Recheck categories when adding an item or updating the upstream snapshot.

From the extracted library directory, rebuild with Python 3:

```sh
python3 scripts/build.py
```

Commit both the source changes and the regenerated `docs/` files. GitHub Pages serves the prebuilt catalog; editing a source prompt without rebuilding does not change the website. Exported local prompts must be added to `prompts/` and rebuilt to become available across devices.

Upstream skills are not stored in this repository. `sources.lock.json` pins one commit of [mattpocock/skills](https://github.com/mattpocock/skills), and `upstream.lock.json` lists the files used from its `engineering` and `productivity` categories with a SHA-256 for each. The build reads them from GitHub to index names, descriptions and dependencies; the website loads the text from GitHub in the visitor's browser. Both reject a file that does not match its fingerprint. Keep your changes in `skills/` and `prompts/`.

Building, `check_build.py` and using upstream skills on the site need access to GitHub. To move to a newer upstream revision, run `python3 scripts/update_upstream.py <full-commit-sha>`, read the changes at the compare link it prints, then rebuild. There are no automatic updates.

## Preview locally

```sh
python3 -m http.server 8765 --directory docs
```

Open `http://localhost:8765`. Stop the server with Ctrl+C. The hosted app has no runtime package dependencies.

## Storage

The published catalog is public and shared across devices. Favorites and explicitly saved prompts use browser localStorage and do not sync. Draft fields and generated prompts stay in memory and are cleared on reload; download what you want to keep. The app has no AI API calls, analytics, backend, or automatic uploads. Hosting providers still receive normal page and asset requests.

## Credit and license

**Matt Pocock** created the upstream skills collection: **[mattpocock/skills](https://github.com/mattpocock/skills)**. His engineering and productivity skills are loaded unmodified from that repository and labeled “Matt Pocock” throughout the app. This project is an independent library interface and does not imply his endorsement.

The imported collection is copyright © 2026 Matt Pocock and distributed under the MIT license. The complete original license is included in every upstream skill ZIP and agent export, and published at `docs/MATT-POCOCK-LICENSE.txt`. The exact upstream revision and source URL are recorded in `sources.lock.json`. Retain the license when redistributing copies or substantial portions.

Personal workflows and the math-tutor prompt are separate from Matt Pocock's source collection.

The site footer credits both the upstream author and **Reina Mitchell**, with a link to [reinamitchell.com](https://reinamitchell.com).

## Verification

Validated the catalog generator and JavaScript syntax. Browser checks from the original version are recorded in VERIFICATION.md; the simplified version is checked separately. See `VERIFICATION.md` for final checks and known limits.

## Updating an existing deployment

Replace the changed files from this package in your existing repository and commit them. Keep Pages set to `main` and `/docs`. The handoff and session bundle builders have been removed; Create handoff and Resume work are now prominent agent prompts. Existing browser-saved prompts and favorites retain their storage keys.

To check that `docs/` matches the sources without changing anything, run `python3 scripts/check_build.py`. GitHub runs the same check on each pull request to `main`. It compares ZIP files by their contents, not their timestamps, and ignores older copies in `docs/assets/`. The check reports problems; it does not rebuild or commit anything.

The build generates content-versioned assets under `docs/assets/` so browsers do not reuse outdated scripts or styles after an update. Commit the regenerated `docs/index.html` and `docs/assets/` along with the other build outputs. Run the build after editing JavaScript or CSS as well as library content. The build also removes old asset copies, keeping the files used by the new build and by the published page on `origin/main`, so run `git fetch` first. If it cannot read that page, it removes nothing. A browser still holding an older page, for example after two updates within a few minutes, may need a refresh.
