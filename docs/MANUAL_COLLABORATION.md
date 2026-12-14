# Manual Multi-AI Workflow

1. Create a task in tasks/pending/ with goal, context, constraints, deliverables, and review criteria.
2. Copy the task brief into each selected AI's web app. Do not paste secrets or private data.
3. Ask each AI to return: assumptions, proposed solution, evidence/links, risks, and unresolved questions.
4. Save each result separately under reviews/<task-id>/<assistant>.md or attach it to the task.
5. Ask a different AI to review the strongest draft and identify factual errors, missing cases, and unsupported claims.
6. The human task owner chooses the final result and records the decision under decisions/.
7. Move the task to tasks/completed/ only after human approval and review.

## Handoff prompt
You are one member of a multi-AI team. Read the task brief below. Do not assume you can see other assistants' chats. Return a self-contained result with:
- Summary
- Assumptions and unknowns
- Proposed work
- Evidence and source links (when factual/current)
- Risks and edge cases
- Review checklist
- Files or changes proposed (do not claim to have committed them)

Task brief:
[PASTE TASK CONTENT HERE]
