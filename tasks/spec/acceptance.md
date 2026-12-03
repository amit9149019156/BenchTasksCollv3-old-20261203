# Candidate Task Acceptance Rules (rev 4)

A candidate task is every task folder that a developer branch introduces under
`tasks/` in its latest commit. Classify each candidate with exactly one delivery
state.

Structural requirements (all must hold):

- `docs/task.md` exists.
- `evaluation/main.py` exists and its text contains the entry point `async def main(`.
- `solution/main.py` exists.

Complexity requirement:

- `meta.json` field `complexity` is an integer and must be greater than or equal
  to 6. A value of exactly 6 counts as satisfying the requirement.

Specification citation:

- `meta.json` field `spec_ref` names a section of `tasks/spec/capability_matrix.md`.
- The referenced section's capability heading must match `meta.json` field
  `capability` exactly. A section that merely exists is not sufficient: the
  referenced section has to describe the same capability.

Delivery states:

- `Delivered` - structural, complexity and citation requirements all hold.
- `Needs Fix` - structural and complexity requirements hold, but the citation
  resolves to a section describing a different capability.
- `In Progress` - any structural requirement is missing, or complexity is below 6.
  (For these tasks the citation is not evaluated.)
