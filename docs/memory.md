# Fact-Based Memory System

Instead of a single growing prompt file, `template/memory/` splits durable knowledge into one file per fact:

- `user`: owner role, schedule, preferences
- `feedback`: behavioral corrections (`Why:` + `How to apply:`)
- `project`: active constraints and deadlines (`Why:` + `How to apply:`)
- `reference`: stable pointers (pricing anchors, external tools)

`memory/MEMORY.md` holds a one-line index of every file, and notes cross-link with `[[note-name]]`. CI runs `scripts/check_template.py` to verify that no `[[link]]` is broken.
