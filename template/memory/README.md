# Memory Rules

## One file = one fact
Each file in `memory/` stores a single durable fact with YAML frontmatter:
- `name`: unique slug matching the filename
- `description`: one-line summary for quick scanning
- `type`: `user` | `feedback` | `project` | `reference`

For `feedback` and `project` notes, include `Why:` and `How to apply:` lines in the body. Link related notes with wiki-style links such as `[[user-alex-profile]]`.

## What to store
- Stable preferences, communication rules, pricing policies, active project constraints, and pointers to external systems.

## What NOT to store
- Passwords, API keys, bank account numbers, passport/ID numbers, or raw dumps of code/git history.

## Maintenance
- **Update** existing notes instead of creating duplicates.
- **Delete** stale `project` notes once a milestone ships and remove their line from `MEMORY.md`.
