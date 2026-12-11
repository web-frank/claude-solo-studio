**English** · [Русский](README.ru.md)

# claude-solo-studio

[![CI](https://github.com/web-frank/claude-solo-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/web-frank/claude-solo-studio/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A plain-text workspace template for running a one-person studio or consultancy with Claude Code: folders, fact-based memory, zero-dependency recurring tasks, and starter skills. All examples use fictional data (Alex / Acme Solo Studio).

<!-- GIF: docs/demo.gif -->

## Start in 10 minutes

```sh
git clone https://github.com/web-frank/claude-solo-studio.git
cp -r claude-solo-studio/template ~/my-studio
cd ~/my-studio
python3 recurring.py
```

1. Edit `CLAUDE.md` with your name, working hours, and confirmation rules.
2. Replace the fictional entries in `memory/`, `sales/pipeline.md`, and `clients/`.
3. Adjust `recurring/tasks.md` to match your weekly and monthly admin cadence.
4. Open the folder in Claude Code and start your first daily block.

## Folder tree (`template/`)

```text
template/
├── CLAUDE.md                 # Operating rules and confirmation guardrails
├── .gitignore                # Blocks .env, keys, certificates
├── recurring.py              # Zero-dependency recurring task generator (Python stdlib)
├── recurring/tasks.md        # Schedule table (daily, weekly, monthly, biweekly)
├── sales/pipeline.md         # Lead tracker
├── clients/
│   ├── client-a/             # Card, contract summary, milestones (no credentials)
│   └── client-b/
├── production/projects.md    # Active delivery board
├── finance/ledger.csv        # Country-agnostic income/expense/tax reserve log
├── content/calendar.md       # Editorial plan
├── notes/tasks.md            # Daily task list (updated by recurring.py)
├── research/README.md        # Market and technical notes
├── playbooks/onboarding.md   # Repeatable client checklists
├── memory/
│   ├── MEMORY.md             # One-line index of all atomic facts
│   ├── README.md             # Rules for adding, updating, and pruning memory
│   └── *.md                  # 6 fictional example notes linked via [[note-name]]
└── .claude/skills/
    ├── estimate-hours/       # Fixed-scope estimation with 20% buffer
    ├── weekly-review/        # Friday review of tasks, pipeline, and cash flow
    └── client-message-style/ # Short Done / Next / Needs-from-you updates
```

## Workday in blocks

1. **Morning:** run `python3 recurring.py` → review `notes/tasks.md` → confirm the day's plan.
2. **Production block:** deep client delivery (no inbox or admin).
3. **Pipeline block:** follow-ups, proposals, and estimates.
4. **Finance & Support block:** log invoices/expenses in `finance/ledger.csv`, reply to clients, verify backups.
5. **Evening:** check off done tasks and add/prune facts in `memory/`.

## Security and backups

- **Never store secrets in this folder:** passwords, API keys, SSH keys, and bank details belong in a dedicated password manager.
- **Never paste sensitive data into prompts:** no passport scans, tax IDs, or private credentials.
- **Backups:** keep your studio folder in a private encrypted backup (e.g. restic/Borg/Time Machine or a private encrypted volume), and verify restores every two weeks (included in `recurring/tasks.md`).

## What's not here

This is not a SaaS app, CRM, or accounting package. It does not send emails, issue legally binding invoices, sync with banks, or include any country-specific tax calculations.

## Docs

- [Concept](docs/concept.md)
- [Fact-based memory](docs/memory.md)
- [Recurring tasks](docs/recurring.md)
- [Claude Code skills](docs/skills.md)

## Development

```sh
python3 -m unittest discover -s tests -v
python3 scripts/check_template.py
```

## License

MIT © 2026 Daniel Raskopin.
