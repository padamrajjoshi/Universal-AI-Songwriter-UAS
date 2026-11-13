# Installation & Quickstart Guide

Universal AI Songwriter (UAS) v2.0 is designed with **zero external runtime dependencies** (pure standard library Python), ensuring instantaneous, rock-solid execution on macOS, Linux, and Windows.

---

## 1. System Requirements

- **Operating System**: macOS, Linux, Windows
- **Python**: Python 3.9 or higher (Tested on Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14, 3.15)
- **Dependencies**: 0 external runtime dependencies required!

---

## 2. Installation Options

### Option A: Direct Executable Launcher (`bin/uas`)
The repository includes an executable launcher in `bin/uas` that runs immediately without installing anything:

```bash
git clone https://github.com/pebiglobe/Universal-AI-Songwriter.git
cd Universal-AI-Songwriter

# Make executable if needed
chmod +x bin/uas

# Test the launcher
./bin/uas --version
```

### Option B: Module Invocation
Run directly using Python's module runner:

```bash
python3 -m uas.cli.main --help
```

### Option C: Editable Developer Install (`pip install -e .`)
From the project root:

```bash
pip install -e .
uas --version
```

---

## 3. Running as an Antigravity Agent Skill

The repository includes a ready-to-run skill configuration in `.agents/skills/universal-ai-songwriter/`.

1. Copy or link `.agents/skills/universal-ai-songwriter` to your agent workspace's `.agents/skills/` folder.
2. In Antigravity or compatible agent harnesses, trigger songwriting, composition, and vocal coaching workflows naturally:
   ```
   "Write an Adhunik Nepali song in Raga Yaman with word-level melody mapping and a 30-point music direction sheet."
   ```

---

## 4. Running as an MCP (Model Context Protocol) Server

Launch the stdio-based MCP server:

```bash
python3 -m uas.plugins.mcp.server
```

Add to your `mcp_config.json` or Claude Desktop configuration:

```json
{
  "mcpServers": {
    "universal-ai-songwriter": {
      "command": "python3",
      "args": ["-m", "uas.plugins.mcp.server"],
      "cwd": "/path/to/Universal-AI-Songwriter"
    }
  }
}
```

Supported MCP tools in v2.0:
- `uas_write_song`
- `uas_mukhada_studio`
- `uas_analyze_lyrics`
- `uas_improve_lyrics`
- `uas_translate_lyrics`
- `uas_recommend_genres`
- `uas_map_melody`
- `uas_generate_music_direction_sheet`
- `uas_multi_persona_prompts`
- `uas_export_midi`

---

## 5. Running the Test Suite

Run the built-in automated test suite:

```bash
python3 -m unittest discover -s tests -v
```

All 64 unit tests execute in ~0.05 seconds with a 100% pass rate.
