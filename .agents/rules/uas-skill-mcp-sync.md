---
trigger: always_on
---

# UAS Skill, Plugin & MCP Synchronization Rules

These rules govern all agent and developer operations within the Universal AI Songwriter (UAS) workspace.

## 1. No Full Rewrites — Surgical & Necessary Changes Only
- **Never rewrite the UAS codebase**, delete working modules, or make unrequested changes.
- Write or edit code **ONLY when strictly required** by the user's task.
- All modifications must preserve all **162 existing unit tests** and maintain the established modular software architecture.
- Do not refactor unrelated subsystems or replace functioning implementations with generic stubs.

## 2. Automatic Skill, Plugin & MCP Sync Rule
Whenever ANY change is made to:
- `uas/plugins/mcp/server.py`
- `uas/plugins/antigravity/plugin.json`
- `uas/cli/main.py`
- or any backend capability exposed to agents via `uas/core/engine.py`:

The agent MUST:
1. **Immediately check and update** `.agents/skills/universal-ai-songwriter/SKILL.md` (and `uas/plugins/antigravity/plugin.json` if needed) in the **same turn** so that tool names, argument names, schemas, CLI commands, and prompt links stay 100% synchronized.
2. **Verify YAML Frontmatter:** Ensure that `SKILL.md` has valid, well-formed YAML frontmatter (`name: universal-ai-songwriter`, `description: ...`).
3. **Verify Enum & Type Consistency:** Ensure that `uas/plugins/mcp/server.py` imports, schemas, and enum values match `uas/core/enums.py` and `uas/core/engine.py` exactly.

## 3. Verification After Every Modification
Whenever code, MCP, CLI, or skill files are modified:
- Run the full test suite before reporting completion:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- If CLI or MCP files are touched, verify their entry points and schemas:
  ```bash
  python3 -m uas --help
  python3 -c "import uas, uas.core.engine, uas.plugins.mcp.server; print('Imports OK')"
  ```
- Ensure zero failing or broken tests before declaring any task complete.
