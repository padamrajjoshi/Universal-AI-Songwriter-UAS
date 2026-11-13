---
trigger: always_on
---

# UAS Project Change Tracker & Context Optimization Rules

These rules enforce fast session startup, prevent redundant codebase scans, and maintain strict traceability of all project modifications.

## 1. Read Change History First (Avoid Full-Repo Scans)
- At the start of any task, session, or prompt, **read `PROJECT_CHANGE_HISTORY.md`** in the project root BEFORE scanning or exploring the entire codebase.
- Use `PROJECT_CHANGE_HISTORY.md` to instantly retrieve:
  - Verified baseline version and component counts.
  - Recent modifications and architectural status.
  - Active pending items and known gaps.
- Do NOT perform expensive full-repo scans (e.g. reading 112+ Python files) when `PROJECT_CHANGE_HISTORY.md` already provides the verified status. Targeted reads of specific files directly relevant to the user request are preferred.

## 2. Mandatory Post-Change Logging (Code & Architecture Only)
Append a structured, dated entry to `PROJECT_CHANGE_HISTORY.md` (and mirror major version milestones in `docs/CHANGELOG.md`) **ONLY** when software architecture, Python source code (`uas/`), tests (`tests/`), MCP server, CLI, plugin configs, or `.agents/` skill/rule definitions are created, modified, or deleted.
- **Code & System Scope Only:** Writing, rewriting, translating, auditing, or exporting songs, lyrics, or musical scores inside `Songs/` (or `exports/`) are creative deliverables and MUST **NOT** add entries to `PROJECT_CHANGE_HISTORY.md`.
- **Structured Log Format:** When code or system configuration changes occur, record:
  - **Date & Task Summary:** Timestamp (ISO or local with timezone) and concise description of the task completed.
  - **Exact Files Modified / Created:** Explicit list of file paths with a 1-line description of what changed or was added.
  - **Skill / MCP / CLI Sync Status:** Status indicator (`SYNCHRONIZED`, `UNAFFECTED`, or `PENDING`) confirming whether `.agents/skills/universal-ai-songwriter/SKILL.md`, `uas/plugins/mcp/server.py`, or `uas/cli/main.py` were updated or verified.
  - **Verification Status:** Exact verification command executed and the resulting test count (e.g., `Ran 178 tests in 0.85s - OK`).
  - **Current Known Gaps / Next Pending Step:** Actionable list of remaining pending items or recommended next steps.
