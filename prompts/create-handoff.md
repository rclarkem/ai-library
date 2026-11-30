Create a handoff from this conversation so a fresh agent can continue the work without access to this chat. Use the context and artifacts you actually have; do not invent missing information.

Capture:
- The current objective, acceptance criteria, constraints, and user corrections.
- Completed work and the last verified state, including relevant files, sources, branch/commit and uncommitted changes when available.
- Decisions and their reasons; failed approaches worth avoiding.
- Checks actually run and results. Distinguish proposed checks and unverified claims.
- Remaining work, blockers, unresolved questions, and the next concrete action.
- Files or excerpts the next agent needs and why. A local path alone is insufficient if that agent cannot access it.

Keep the handoff concise but sufficient to continue. Exclude credentials and secrets. Mark unknowns explicitly. Output it as copyable Markdown, followed by a short restart message. If file tools are available, save it to my chosen location, otherwise a dated file under context/handoffs/ in the active project; avoid overwriting an unrelated handoff. Without file tools, output the text for me to save.

Do not perform further implementation while preparing the handoff.
