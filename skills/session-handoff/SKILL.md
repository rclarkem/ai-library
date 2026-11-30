---
name: session-handoff
description: Preserve feature, issue, or research context for a new session or another model. Use when pausing work, switching assistants, or requesting a handoff.
---

# Create a durable handoff
Use the available conversation and artifacts to create a continuation document. Do not claim access to older chats or files you have not read.

1. Capture the current objective, acceptance criteria, explicit constraints, and intended next-session focus. Preserve user corrections and decisions with their reasons; omit abandoned conversational detours unless they prevent repeating a failed approach.
2. Separate verified facts, reported facts, hypotheses, and unknowns. Record completed work with file paths or source URLs. For code, record repository, branch, commit, working-tree changes, and untracked files when observable. If tools are unavailable, mark those fields unverified.
3. Record checks actually run, their outcomes, and the code revision or state tested. Proposed commands are not passing tests. Preserve reproduction steps, useful errors, unsuccessful attempts and why they failed.
4. Include unresolved questions, blockers, and the next concrete action. List relevant skills and the files the next session needs, with a one-line purpose for each. Paths alone are insufficient for a model without file access: include essential excerpts or ask the user to supply those files.
5. Write a concise Markdown handoff with sections: Objective; Constraints; State and evidence; Decisions; Verification; Open work; Next action; Context to load. Target roughly 600–1,200 words, shorter for simple work. Put the goal, current state and next action first if context is tight. Never silently omit a critical blocker to meet the target.
6. Save to the user's chosen location, otherwise `context/handoffs/YYYY-MM-DD-topic.md` in the active project. Use the session's date, not a guessed date. Avoid overwriting an unrelated handoff; add a suffix if needed. Without file tools, output the Markdown for the user to save. Do not store secrets; reference credential names or locations instead.

End with a short restart message the user can paste into the next chat. State which handoff and source files to attach. A handoff preserves selected context, not hidden memory or the entire previous conversation. Carry historical approvals as facts; do not turn them into new authority for unrelated actions.
