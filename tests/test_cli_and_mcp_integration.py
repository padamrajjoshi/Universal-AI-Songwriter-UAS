"""Comprehensive Interface Integration Tests for UAS v2.4.

Tests both CLI subcommands (via subprocess execution) and UASMCPServer JSON-RPC
interfaces across all 24 CLI subcommands and 22 registered MCP tools.
"""

import unittest
import subprocess
import sys
import json
import os
from uas.plugins.mcp.server import UASMCPServer
from uas import __version__


class TestCLIIntegration(unittest.TestCase):
    """Test CLI execution and outputs via subprocess."""

    def run_cli(self, args: list) -> subprocess.CompletedProcess:
        cmd = [sys.executable, "-m", "uas"] + args
        return subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )

    def test_cli_version(self):
        res = self.run_cli(["--version"])
        self.assertIn(f"uas {__version__}", res.stdout.strip())

    def test_cli_modes(self):
        res = self.run_cli(["modes"])
        self.assertIn("16 Creative Modes", res.stdout)
        self.assertIn("lyric_analyzer", res.stdout)

    def test_cli_ratio(self):
        res = self.run_cli(["ratio", "--text", "म घर जान्छु र तिमी आउँछौ", "--method", "word"])
        self.assertIn("Language Ratio Report", res.stdout)
        self.assertIn("nepali", res.stdout.lower())

    def test_cli_prosody(self):
        res = self.run_cli(["prosody", "--line", "खाली पेट, चिसो भुइँ", "--lang", "nepali"])
        self.assertIn("Advanced Phonetic Prosody Analysis", res.stdout)
        self.assertIn("Spoken Syllables", res.stdout)

    def test_cli_rap_flow(self):
        verse = "यो मेरो सडक, यो मेरो बस्ती\nयहाँ शब्दको धार, गर्छु म मस्ती"
        res = self.run_cli(["rap-flow", "--text", verse, "--bpm", "92", "--genre", "boom_bap"])
        self.assertIn("Rap Flow & Cadence Audit", res.stdout)
        self.assertIn("Boom Bap", res.stdout)

    def test_cli_qc(self):
        lyrics = "मलाई तिम्रो याद आउँछ रातभरि\nआँखाबाट आँसु खस्छ घरीघरी"
        res = self.run_cli(["qc", "--text", lyrics, "--lang", "nepali", "--bpm", "92"])
        self.assertIn("Unified 11-Category Quality Control Audit", res.stdout)
        self.assertIn("Overall Status", res.stdout)

    def test_cli_synonym(self):
        res = self.run_cli(["synonym", "--concept", "love", "--syllables", "2", "--lang", "nepali"])
        self.assertIn("Syllable-Matched Synonyms for 'love'", res.stdout)

    def test_cli_singer(self):
        res = self.run_cli(["singer", "--list"])
        self.assertIn("Registered Singer Profiles", res.stdout)

    def test_cli_semantic_audit(self):
        res = self.run_cli([
            "semantic-audit",
            "--original", "म माया गर्छु",
            "--revised", "म माया गर्दिन",
            "--lang", "nepali"
        ])
        self.assertIn("Semantic Intent & Invariant Audit", res.stdout)
        self.assertIn("POLARITY_INVERSION", res.stdout)
        self.assertIn("FAIL", res.stdout)

    def test_cli_validate_package_dashboard(self):
        res = self.run_cli([
            "validate-package",
            "--framework", "unified_dashboard",
            "--format", "markdown"
        ])
        self.assertIn("Unified Quality & Validation Dashboard", res.stdout)
        self.assertIn("1. Automated Unit Tests", res.stdout)
        self.assertIn("NOT VERIFIED", res.stdout)

    def test_cli_validate_package_candidates(self):
        res = self.run_cli([
            "validate-package",
            "--framework", "native_speaker",
            "--text", "यो पहिलो गीतको हरफ हो।"
        ])
        self.assertIn("BLIND-ITEM", res.stdout)
        self.assertIn("instructions", res.stdout)

    def test_cli_custom_genres(self):
        # 1. Test CLI write with custom genre r_and_b
        res_write = self.run_cli(["write", "--idea", "Late night R&B", "--lang", "english", "--genre", "r_and_b", "--format", "suno"])
        self.assertIn("R And B", res_write.stdout)

        # 2. Test CLI mukhada with custom genre country
        res_mukhada = self.run_cli(["mukhada", "--concept", "Country road romance", "--genre", "country"])
        self.assertIn("MUKHADA CREATION STUDIO", res_mukhada.stdout)

        # 3. Test CLI prompts with custom fusion genre lok_pop_fusion
        res_prompts = self.run_cli(["prompts", "--idea", "Himalayan groove", "--genre", "lok_pop_fusion"])
        self.assertIn("Lok Pop Fusion", res_prompts.stdout)

    def test_cli_cross_cultural_egyptian_maqam(self):
        # 1. Test CLI sheet with Egyptian Maqam in Nepali
        res_sheet = self.run_cli(["sheet", "--idea", "काठमाडौँ र कायरोको प्रेम", "--lang", "nepali", "--genre", "egyptian_maqam"])
        self.assertIn("Egyptian Maqam", res_sheet.stdout)
        self.assertIn("Maqsum", res_sheet.stdout)
        self.assertIn("Hijaz", res_sheet.stdout)
        self.assertIn("Oud", res_sheet.stdout)
        self.assertIn("Darbuka", res_sheet.stdout)

        # 2. Test CLI write with Egyptian Maqam in Nepali (Suno format)
        res_write = self.run_cli(["write", "--idea", "नाइल नदीको किनार", "--lang", "nepali", "--genre", "egyptian_maqam", "--format", "suno"])
        self.assertIn("Egyptian Maqam", res_write.stdout)
        self.assertIn("Oud", res_write.stdout)
        self.assertIn("Darbuka", res_write.stdout)


class TestMCPIntegration(unittest.TestCase):
    """Test UASMCPServer JSON-RPC interface and all 22 tools."""

    def setUp(self):
        self.server = UASMCPServer()

    def test_mcp_tools_list_schema(self):
        res = self.server.handle_request({"id": 1, "method": "tools/list"})
        self.assertIn("result", res)
        tools = res["result"]["tools"]
        self.assertEqual(len(tools), 22)

        tool_names = {t["name"] for t in tools}
        expected_tools = {
            "uas_write_song", "uas_mukhada_studio", "uas_analyze_lyrics", "uas_improve_lyrics",
            "uas_translate_lyrics", "uas_recommend_genres", "uas_map_melody",
            "uas_generate_music_direction_sheet", "uas_multi_persona_prompts", "uas_export_midi",
            "uas_render_notation", "uas_generate_score_package", "uas_validate_notation",
            "uas_export_musicxml", "uas_singer_profile", "uas_vocal_safety_check",
            "uas_validate_language_ratio", "uas_analyze_rap_flow", "uas_audit_quality_control",
            "uas_improve_lyrics_tiered", "uas_audit_semantic_intent", "uas_generate_validation_package"
        }
        self.assertEqual(tool_names, expected_tools)

        for t in tools:
            self.assertIn("name", t)
            self.assertIn("description", t)
            self.assertIn("inputSchema", t)
            self.assertEqual(t["inputSchema"].get("type"), "object")

    def test_mcp_all_22_tools_call(self):
        tool_test_args = [
            ("uas_write_song", {"idea": "Himalayan dawn"}),
            ("uas_mukhada_studio", {"concept": "Love in Kathmandu"}),
            ("uas_analyze_lyrics", {"lyrics": "तिमी मेरो आँखाको नानी"}),
            ("uas_improve_lyrics", {"lyrics": "तिमी मेरो आँखाको नानी"}),
            ("uas_translate_lyrics", {"lyrics": "म घर जान्छु", "from_lang": "nepali", "to_lang": "english"}),
            ("uas_recommend_genres", {"idea": "Mountain acoustic folk"}),
            ("uas_map_melody", {"line": "रात ढल्यो", "bpm": 90}),
            ("uas_generate_music_direction_sheet", {"idea": "Acoustic ballad"}),
            ("uas_multi_persona_prompts", {"idea": "Hip hop anthem", "genre": "hip_hop"}),
            ("uas_export_midi", {"chords": "C,G,Am,F", "output_path": "/tmp/test_uas_midi_integ.mid"}),
            ("uas_render_notation", {"line": "सा रे गा मा", "notes": "S R G M"}),
            ("uas_generate_score_package", {"line": "सा रे गा मा", "notes": "S R G M"}),
            ("uas_validate_notation", {"line": "सा रे गा मा", "notes": "S R G M"}),
            ("uas_export_musicxml", {"line": "सा रे", "notes": "S R", "output_path": "/tmp/test_uas_score_integ.xml"}),
            ("uas_singer_profile", {"action": "list"}),
            ("uas_vocal_safety_check", {"line": "सा रे गा मा", "notes": "S R G M"}),
            ("uas_validate_language_ratio", {"lyrics": "यो नेपाली गीत हो।"}),
            ("uas_analyze_rap_flow", {"verse_text": "यो मेरो सडक, यो मेरो बस्ती\nयहाँ शब्दको धार, गर्छु म मस्ती", "genre": "boom_bap"}),
            ("uas_audit_quality_control", {"lyrics": "यो नेपाली गीत हो।", "bpm": 92}),
            ("uas_improve_lyrics_tiered", {"lyrics": "यो मेरो सानो मन हो।", "level": "professional_refinement"}),
            ("uas_audit_semantic_intent", {"original_lyrics": "म माया गर्छु", "revised_lyrics": "म माया गर्दिन"}),
            ("uas_generate_validation_package", {"framework": "unified_dashboard", "export_format": "markdown"}),
        ]

        for req_id, (name, args) in enumerate(tool_test_args, 100):
            res = self.server.handle_request({
                "id": req_id,
                "method": "tools/call",
                "params": {"name": name, "arguments": args}
            })
            self.assertIn("result", res, f"Failure calling tool '{name}': {res}")
            self.assertIn("content", res["result"])
            self.assertIsInstance(res["result"]["content"], list)
            self.assertTrue(len(res["result"]["content"][0]["text"]) > 0)

    def test_mcp_unknown_tool_and_method_errors(self):
        res_unknown_tool = self.server.handle_request({
            "id": 201,
            "method": "tools/call",
            "params": {"name": "non_existent_tool", "arguments": {}}
        })
        self.assertIn("error", res_unknown_tool)
        self.assertEqual(res_unknown_tool["error"]["code"], -32601)

        res_unknown_method = self.server.handle_request({
            "id": 202,
            "method": "unknown/method",
            "params": {}
        })
        self.assertIn("error", res_unknown_method)
        self.assertEqual(res_unknown_method["error"]["code"], -32601)

    def test_mcp_semantic_intent_polarity_inversion(self):
        res = self.server.handle_request({
            "id": 301,
            "method": "tools/call",
            "params": {
                "name": "uas_audit_semantic_intent",
                "arguments": {
                    "original_lyrics": "म तिमीलाई पटक्कै माया गर्दिन।",
                    "revised_lyrics": "म तिमीलाई धेरै माया गर्छु।"
                }
            }
        })
        data = json.loads(res["result"]["content"][0]["text"])
        self.assertEqual(data["semantic_status"], "FAIL")
        self.assertTrue(data["polarity_inverted"])
        self.assertTrue(data["requires_human_review"])

    def test_mcp_validation_package_frameworks(self):
        for fw in ["native_speaker", "real_beat", "human_creativity", "unified_dashboard"]:
            res = self.server.handle_request({
                "id": 400,
                "method": "tools/call",
                "params": {
                    "name": "uas_generate_validation_package",
                    "arguments": {"framework": fw, "export_format": "json"}
                }
            })
            self.assertIn("result", res)
            txt = res["result"]["content"][0]["text"]
            self.assertTrue(len(txt) > 0)

    def test_mcp_custom_genres(self):
        # 1. Test uas_write_song with custom genre r_and_b
        res_write = self.server.handle_request({
            "id": 501,
            "method": "tools/call",
            "params": {
                "name": "uas_write_song",
                "arguments": {"idea": "R&B night", "genre": "r_and_b"}
            }
        })
        self.assertIn("result", res_write)
        write_txt = res_write["result"]["content"][0]["text"]
        self.assertIn("R And B", write_txt)

        # 2. Test uas_mukhada_studio with custom genre country
        res_mukhada = self.server.handle_request({
            "id": 502,
            "method": "tools/call",
            "params": {
                "name": "uas_mukhada_studio",
                "arguments": {"concept": "Country romance", "genre": "country"}
            }
        })
        self.assertIn("result", res_mukhada)
        mukhada_data = json.loads(res_mukhada["result"]["content"][0]["text"])
        self.assertEqual(len(mukhada_data), 4)

        # 3. Test uas_multi_persona_prompts with custom fusion lok_pop_fusion
        res_prompts = self.server.handle_request({
            "id": 503,
            "method": "tools/call",
            "params": {
                "name": "uas_multi_persona_prompts",
                "arguments": {"idea": "Fusion hit", "genre": "lok_pop_fusion"}
            }
        })
        self.assertIn("result", res_prompts)
        prompts_txt = res_prompts["result"]["content"][0]["text"]
        self.assertIn("Lok Pop Fusion", prompts_txt)

        # 4. Test uas_generate_music_direction_sheet with custom genre sufi_rock
        res_sheet = self.server.handle_request({
            "id": 504,
            "method": "tools/call",
            "params": {
                "name": "uas_generate_music_direction_sheet",
                "arguments": {"idea": "Spiritual fire", "genre": "sufi_rock"}
            }
        })
        self.assertIn("result", res_sheet)
        sheet_txt = res_sheet["result"]["content"][0]["text"]
        self.assertIn("Sufi Rock", sheet_txt)

    def test_mcp_cross_cultural_world_styles(self):
        # 1. Egyptian Maqam in Nepali music direction sheet
        res_egypt = self.server.handle_request({
            "id": 601,
            "method": "tools/call",
            "params": {
                "name": "uas_generate_music_direction_sheet",
                "arguments": {
                    "idea": "काठमाडौँको माया र नाइल नदीको छाल",
                    "language": "nepali",
                    "genre": "egyptian_maqam"
                }
            }
        })
        self.assertIn("result", res_egypt)
        egypt_txt = res_egypt["result"]["content"][0]["text"]
        self.assertIn("Egyptian Maqam", egypt_txt)
        self.assertIn("Maqsum", egypt_txt)
        self.assertIn("Hijaz", egypt_txt)
        self.assertIn("Oud", egypt_txt)
        self.assertIn("Darbuka", egypt_txt)

        # 2. Celtic folk in Nepali multi-persona prompts
        res_celtic = self.server.handle_request({
            "id": 602,
            "method": "tools/call",
            "params": {
                "name": "uas_multi_persona_prompts",
                "arguments": {
                    "idea": "Celtic mountains of Nepal",
                    "language": "nepali",
                    "genre": "celtic"
                }
            }
        })
        self.assertIn("result", res_celtic)
        celtic_txt = res_celtic["result"]["content"][0]["text"]
        self.assertIn("Celtic", celtic_txt)
        self.assertIn("Uilleann pipes", celtic_txt)
        self.assertIn("Tin whistle", celtic_txt)
        self.assertIn("Bodhrán", celtic_txt)

        # 3. Word-level melody mapping with Hijaz scale
        res_melody = self.server.handle_request({
            "id": 603,
            "method": "tools/call",
            "params": {
                "name": "uas_map_melody",
                "arguments": {
                    "line": "नाइल नदीको छाल",
                    "key": "D",
                    "scale": "hijaz",
                    "bpm": 96
                }
            }
        })
        self.assertIn("result", res_melody)
        melody_txt = res_melody["result"]["content"][0]["text"]
        self.assertIn("Key: D Hijaz", melody_txt)
        self.assertIn("96 BPM", melody_txt)


if __name__ == "__main__":
    unittest.main()
