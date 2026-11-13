# UAS v2.4 — AGENT SKILL VERIFICATION REPORT
## Deep Evaluation of Agent Skill Packaging, Instruction Architecture & Host Platform Compatibility

---

### Audit Metadata
- **Audit Date**: 2026-11-13
- **Auditor Role**: AI Agent Skill Engineer & Platform Compatibility Specialist
- **Target Platform**: Google Antigravity / Agent Marketplace / Open MCP Harnesses
- **Detected Skill File**: `.agents/skills/universal-ai-songwriter/SKILL.md`
- **Detected Supporting Directory**: `.agents/skills/universal-ai-songwriter/prompts/`
- **Detected Plugin Manifest**: `uas/plugins/antigravity/plugin.json`

---

### Executive Summary

This report evaluates whether Universal AI Songwriter (UAS) satisfies the strict definition of an **AI Agent Skill**. An Agent Skill is not merely documentation or a software library; it is a standardized, discoverable instruction package that an autonomous AI agent reads to understand **when** to activate, **how** to route user tasks, **which** tools to invoke, and **how** to recover from errors.

**Verdict**:
UAS possesses a **valid, discoverable skill structure** that Google Antigravity natively indexes. However, the internal contents of `SKILL.md` are currently structured as a **static domain reference manual and capability showcase** rather than an **agent operating procedure**. Furthermore, the skill instructions are disconnected from the implemented Python backend because the corresponding MCP server is not registered in the agent's active runtime.

---

## 1. Evaluation Against the 10 Core Skill Criteria

```
+==================================================================================================+
|                                    10 AGENT SKILL CRITERIA AUDIT                                 |
+----+----------------------------------------+------------+---------------------------------------+
| #  | Criterion                              | Status     | Evidence & Findings                   |
+----+----------------------------------------+------------+---------------------------------------+
| 1  | Clearly defined skill directory        | VERIFIED   | .agents/skills/universal-ai-songwriter|
| 2  | Valid entry-point instruction file     | VERIFIED   | SKILL.md with valid YAML frontmatter  |
| 3  | Proper skill metadata & description    | VERIFIED   | YAML `name` and `description` present |
| 4  | Detailed agent operating instructions  | PARTIAL    | High on domain theory, low on step-by-|
|    |                                        |            | step LLM execution logic.             |
| 5  | Defined activation & routing rules     | PARTIAL    | General description; no decision tree |
|    |                                        |            | for sub-task routing.                 |
| 6  | References to supporting resources     | NOT FOUND  | 5 prompt templates in `prompts/` are  |
|    |                                        |            | never mentioned or linked in SKILL.md |
| 7  | Tool usage instructions                | PARTIAL    | Shows CLI commands, but zero MCP tool |
|    |                                        |            | schemas or agent tool declarations.   |
| 8  | Input and output specifications        | MINIMAL    | No JSON/I-O schemas documented for LLM|
| 9  | Error-handling instructions            | MINIMAL    | Mentions acoustic boundaries; no agent|
|    |                                        |            | error-recovery protocol.              |
| 10 | Discoverable by target agent platform  | VERIFIED   | Natively discovered by Antigravity    |
|    |                                        |            | from workspace root.                  |
+----+----------------------------------------+------------+---------------------------------------+
```

---

## 2. In-Depth Criteria Analysis

### Criterion 1, 2, 3 & 10: Structure, Entrypoint, Metadata & Discovery (VERIFIED)
- **File Path**: [.agents/skills/universal-ai-songwriter/SKILL.md](file:///Users/pebiglobe/Project/Ne_Hi_En_Biling_Lyrics_Writing_Skills/.agents/skills/universal-ai-songwriter/SKILL.md)
- **Frontmatter**:
  ```yaml
  ---
  name: universal-ai-songwriter
  description: >-
    Universal AI Songwriter (UAS) v2.4 - Professional Language, Musical, Creative & Real-World Validation Edition founded on the Three Pillars of Professional Songwriting with Native Speaker, Real Beat, and Human Creativity Validation Frameworks for Nepali, Hindi, English, and Cross-Genre Music Production.
  ---
  ```
- **Platform Verification**:
  In Google Antigravity, workspace skills placed in `.agents/skills/<name>/SKILL.md` are automatically discovered and loaded into the active session system prompt under `<skills>`. Inspection of the active conversation transcript confirms that Antigravity has successfully indexed `universal-ai-songwriter`.

---

### Criterion 4 & 5: Operating Instructions & Task Routing (PARTIAL)
- **Current State**:
  `SKILL.md` explains the Three Pillars (Language, Musical, Creative Accuracy), documents the 92 BPM timing arithmetic, whitelists acoustic friction, explains hook archetypes, and summarizes validation frameworks.
- **Architectural Defect**:
  It speaks to the reader as an **encyclopedic reference**, not as an **agent operating manual**. It lacks procedural control flows such as:
  ```markdown
  ### Decision Tree:
  1. IF user asks for bilingual lyrics (Nepali + Hindi):
     - STEP 1: Determine target ratio (Default: 70% Nepali / 30% Hindi).
     - STEP 2: Use `mukhada_prompt.md` to draft 4 chorus candidates.
     - STEP 3: Execute `uas ratio` to verify bar and line allocations.
  2. IF user provides existing lyrics to audit:
     - STEP 1: Execute `uas qc` to identify pronunciation risks.
     - STEP 2: Execute `SemanticIntentAuditor` to check for negation inversions.
  ```

---

### Criterion 6: Disconnection of Supporting Resources (NOT FOUND)
- **Current State**:
  The directory [.agents/skills/universal-ai-songwriter/prompts/](file:///Users/pebiglobe/Project/Ne_Hi_En_Biling_Lyrics_Writing_Skills/.agents/skills/universal-ai-songwriter/prompts/) contains five high-quality prompt templates:
  1. `concept_prompt.md` (Theme & concept expansion)
  2. `improvement_prompt.md` (3-tier lyric enhancement)
  3. `mukhada_prompt.md` (4-archetype chorus generation)
  4. `suno_udio_prompt.md` (AI music engine prompt formatting)
  5. `translation_prompt.md` (Poetic translation)
- **Architectural Defect**:
  `SKILL.md` contains **zero references** to these files. Neither are they referenced by relative links (`prompts/mukhada_prompt.md`), nor are they loaded programmatically. They sit as orphaned markdown assets.

---

### Criterion 7 & 8: Tool Usage & Input/Output Specifications (PARTIAL)
- **Current State**:
  Section 5 of `SKILL.md` documents five CLI commands:
  ```bash
  uas ratio --text "..." --method word
  uas prosody --line "..." --lang nepali
  uas rap-flow --text "..." --bpm 92 --genre boom_bap
  uas qc --text "..." --lang nepali --bpm 92
  uas synonym --concept love --syllables 2 --lang nepali
  ```
- **Architectural Defect**:
  An AI agent skill should document **agent tools**, not just CLI flags. The agent needs to know:
  - Does it call an MCP tool? If so, what is the JSON parameter schema?
  - Does it execute a shell command via `run_command`? If so, what stdout format is expected?
  - What JSON structure is returned, and how should it be serialized into the user-facing response?

---

### Criterion 9: Error Handling & Recovery Protocols (MINIMAL)
- **Current State**:
  `SKILL.md` documents physiological limits (e.g. continuous phonation capped at 4.0s default) and acoustic boundaries (no biological diagnosis without real microphones).
- **Architectural Defect**:
  It lacks agent-level recovery instructions:
  - What should the agent do if `uas ratio` returns a 90/10 skew instead of 70/30?
  - What should the agent do if `SemanticIntentAuditor` raises `requires_human_review = True`?
  - How should the agent ask the user for clarification when meter is mismatched?

---

## 3. Platform Compatibility Audit

### Google Antigravity Platform Requirements:
- **Skill Discovery**: Requires `.agents/skills/<name>/SKILL.md` or `.gemini/antigravity/builtin/skills/`. **[PASS]**
- **Plugin Manifest**: Requires `plugin.json` declaring `id`, `skills`, and `mcpServers`. **[PASS - In Workspace, but NOT INSTALLED in host plugins]**
- **MCP Server Registration**: Requires the MCP server to be declared in `plugin.json` AND the plugin to be loaded/installed, or registered in `<appDataDir>/mcp/`. **[FAIL - Unhosted]**

### Claude Desktop / Cursor Requirements:
- Requires MCP configuration in `claude_desktop_config.json` pointing to `python3 -m uas.plugins.mcp.server`. **[COMPATIBLE, but requires external configuration]**

---

## 4. Conclusion & Recommendations

The Agent Skill foundation exists and is recognized by Google Antigravity. However, it currently functions as a **passive knowledge repository** rather than an **active execution engine**.

### Key Recommended Actions:
1. **Refactor `SKILL.md`**: Convert it from a descriptive architecture overview into an **Action-Oriented Agent Playbook** with explicit step-by-step decision trees.
2. **Link Prompt Templates**: Add explicit instructions directing the agent to read and inject the prompt templates in `prompts/` during generation workflows.
3. **Register MCP Server**: Install or link the plugin so that the 20 MCP tools appear as natively callable tools in the agent's runtime.
