"""Unit Tests for UAS v2.5 Priority 1 Upgrades:
1. Programmatic Suno AI Custom Mode Controls & Symbol Sanitizer
2. 3-Track Full Arrangement MIDI Export (Engine, CLI, MCP)
3. Mixed-Script Bilingual Prosody Syllable Counting
4. OpenAPI 3.1 Specification Completeness (All 22 MCP Tools)
"""

import os
import tempfile
import json
import subprocess
import unittest
from uas.core.engine import SongwritingEngine
from uas.core.enums import LanguageMode, Genre, VocalArrangementType
from uas.production.suno_udio import sanitize_notation_for_ai, generate_suno_custom_controls
from uas.audio.midi import MIDIExporter
from uas.intelligence.prosody import AdvancedProsodyEngine
from uas.plugins.mcp.server import UASMCPServer


class TestV25Priority1Upgrades(unittest.TestCase):
    def setUp(self):
        self.engine = SongwritingEngine()
        self.prosody = AdvancedProsodyEngine()
        self.mcp = UASMCPServer()

    def test_sanitize_notation_for_ai(self):
        raw = (
            "[Intro]\n[Gentle acoustic guitar]\n"
            "[Verse 1]\n"
            "मायाऽऽ मेरो मनमा [साँस]\n"
            "(कण)सपना~ तिमी [MURKI] [GAMAK]\n"
            "/सुर\\ 𝄐\n"
            "[Chorus]\n"
            "सधैं रहिरहोस् यो प्यार\n"
            "[Outro]\n[Fade Out]"
        )
        cleaned = sanitize_notation_for_ai(raw)

        # 1. Structural tags preserved intact
        self.assertIn("[Intro]", cleaned)
        self.assertIn("[Verse 1]", cleaned)
        self.assertIn("[Chorus]", cleaned)
        self.assertIn("[Outro]", cleaned)
        self.assertIn("[Fade Out]", cleaned)

        # 2. Avagraha translated to natural elongation / ellipsis
        self.assertNotIn("ऽ", cleaned)
        self.assertIn("माया...", cleaned)

        # 3. Breath mark translated to [Breath]
        self.assertNotIn("[साँस]", cleaned)
        self.assertIn("[Breath]", cleaned)

        # 4. Grace notes and meend translated
        self.assertNotIn("(कण)", cleaned)
        self.assertIn("[Grace Note]", cleaned)
        self.assertIn("सपना...", cleaned)

        # 5. Indian classical ornaments translated to Suno tags
        self.assertNotIn("[MURKI]", cleaned)
        self.assertNotIn("[GAMAK]", cleaned)
        self.assertIn("[Melisma]", cleaned)
        self.assertIn("[Vibrato]", cleaned)

        # 6. Scoops, falls, and fermatas
        self.assertIn("[Scoop] सुर", cleaned)
        self.assertIn("[Fall]", cleaned)
        self.assertNotIn("𝄐", cleaned)
        self.assertIn("[Hold]", cleaned)

    def test_generate_suno_custom_controls(self):
        # 1. World fusion style
        fusion_controls = generate_suno_custom_controls(
            genre="Egyptian Maqam + Nepali Lok-Pop Fusion",
            vocal="male_solo",
            is_fusion=True,
            tempo_bpm=96
        )
        self.assertEqual(fusion_controls["vocal_gender"], "Male")
        self.assertEqual(fusion_controls["weirdness_pct"], 35)
        self.assertEqual(fusion_controls["variety_pct"], 45)
        self.assertTrue(fusion_controls["max_mode"])
        self.assertFalse(fusion_controls["personalize"])
        self.assertIn("exclude_styles", fusion_controls)

        # 2. Female pop single
        pop_controls = generate_suno_custom_controls(
            genre="pop",
            vocal="female_solo",
            is_fusion=False,
            tempo_bpm=120
        )
        self.assertEqual(pop_controls["vocal_gender"], "Female")
        self.assertEqual(pop_controls["weirdness_pct"], 20)
        self.assertEqual(pop_controls["target_duration"], "2:45 – 3:30")

        # 3. Duet ballad
        duet_controls = generate_suno_custom_controls(
            genre="acoustic_ballad",
            vocal="duet_alternating",
            is_fusion=False,
            tempo_bpm=72
        )
        self.assertEqual(duet_controls["vocal_gender"], "Duet (Male & Female)")
        self.assertEqual(duet_controls["target_duration"], "3:30 – 4:30")

    def test_generate_suno_package_custom_controls(self):
        song = self.engine.write_song(
            "Midnight breeze in Pokhara",
            LanguageMode.NEPALI,
            Genre.FOLK,
            VocalArrangementType.FEMALE_SOLO
        )
        prompts = self.engine.generate_multi_persona_prompts(song)
        suno_pkg = prompts["suno"]

        # Backward compatibility
        self.assertIn("style_of_music_prompt", suno_pkg)
        self.assertIn("lyrics_box_content", suno_pkg)
        self.assertIn("disclaimer", suno_pkg)

        # New v2.5 custom mode controls
        self.assertIn("sanitized_lyrics", suno_pkg)
        self.assertIn("exclude_styles", suno_pkg)
        self.assertEqual(suno_pkg["vocal_gender"], "Female")
        self.assertIn("target_duration", suno_pkg)
        self.assertTrue(suno_pkg["max_mode"])
        self.assertFalse(suno_pkg["personalize"])
        self.assertIn("weirdness_pct", suno_pkg)
        self.assertIn("style_influence_pct", suno_pkg)
        self.assertIn("variety_pct", suno_pkg)
        self.assertIn("custom_controls", suno_pkg)

    def test_export_multitrack_midi(self):
        melody = [
            ("C4", 1.0, "का"),
            ("D4", 1.0, "ठ"),
            ("E4", 2.0, "मा"),
            ("G4", 4.0, "डौँ")
        ]
        chords = ["C", "G", "Am", "F"]
        with tempfile.NamedTemporaryFile(suffix=".mid", delete=False) as tf:
            temp_path = tf.name

        try:
            out_file = self.engine.export_multitrack_midi(
                melody_notes=melody,
                chord_names=chords,
                output_file_path=temp_path,
                bpm=92,
                time_signature=(4, 4)
            )
            self.assertTrue(os.path.exists(out_file))

            # Validate binary MIDI chunk structure
            val = MIDIExporter.validate_midi_file(out_file)
            self.assertEqual(val["status"], "PASS")
            self.assertEqual(val["format"], 1)  # SMF Type 1
            self.assertEqual(val["tracks_count"], 3)  # Track 1: Melody, Track 2: Chords, Track 3: Bass
            self.assertEqual(val["expected_tracks"], 3)
            self.assertGreater(val["total_notes"], 0)
            self.assertGreater(val["total_lyrics"], 0)
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    def test_cli_midi_full_arrangement(self):
        with tempfile.NamedTemporaryFile(suffix=".mid", delete=False) as tf:
            temp_path = tf.name

        try:
            cmd = [
                "python3", "-m", "uas", "midi",
                "--chords", "C,G,Am,F",
                "--melody", "C4:1:हामी,E4:1:सबै,G4:2:यहाँ",
                "--full",
                "--output", temp_path,
                "--bpm", "95"
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, check=True)
            self.assertIn("Exported 3-track full arrangement MIDI", res.stdout)
            self.assertTrue(os.path.exists(temp_path))

            val = MIDIExporter.validate_midi_file(temp_path)
            self.assertEqual(val["status"], "PASS")
            self.assertEqual(val["tracks_count"], 3)
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    def test_mcp_export_midi_full_arrangement(self):
        with tempfile.NamedTemporaryFile(suffix=".mid", delete=False) as tf:
            temp_path = tf.name

        try:
            req = {
                "jsonrpc": "2.0",
                "id": "test_mcp_midi_full",
                "method": "tools/call",
                "params": {
                    "name": "uas_export_midi",
                    "arguments": {
                        "chords": "Am,F,C,G",
                        "output_path": temp_path,
                        "bpm": 88,
                        "include_full_arrangement": True,
                        "melody_notes": "A4:2:गीत,C5:2:मेरो"
                    }
                }
            }
            res_str = self.mcp.handle_request(req)
            if isinstance(res_str, dict):
                res = res_str
            else:
                res = json.loads(res_str)
            self.assertIn("result", res)
            self.assertIn("3-track full arrangement MIDI", res["result"]["content"][0]["text"])

            val = MIDIExporter.validate_midi_file(temp_path)
            self.assertEqual(val["status"], "PASS")
            self.assertEqual(val["tracks_count"], 3)
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    def test_mixed_script_prosody_syllables(self):
        line = "काठमाडौँको beat मा मेरो flow छ fast"
        res = self.prosody.analyze_line_prosody(line, language="nepali")

        # 9 Devanagari aksharas ('का', 'ठ', 'मा', 'डौँ', 'को', 'मा', 'मे', 'रो', 'छ')
        # + 3 English spoken syllables ('beat', 'flow', 'fast') = 12 total spoken syllables
        self.assertGreaterEqual(res["spoken_syllables"], 12)
        self.assertIn("beat", res["syllable_tokens"])
        self.assertIn("flow", res["syllable_tokens"])
        self.assertIn("fast", res["syllable_tokens"])

    def test_openapi_json_completeness(self):
        openapi_path = os.path.join(os.path.dirname(__file__), "..", "uas", "plugins", "openapi", "openapi.json")
        self.assertTrue(os.path.exists(openapi_path))

        with open(openapi_path, "r", encoding="utf-8") as f:
            spec = json.load(f)

        self.assertEqual(spec["openapi"], "3.1.0")
        self.assertEqual(spec["info"]["version"], "2.5.0")

        # Verify all 22 MCP tools have endpoints defined in paths
        paths = spec["paths"]
        self.assertEqual(len(paths), 22)

        # Map each MCP tool to its corresponding openapi path
        tool_to_path = {
            "uas_write_song": "/songs/write",
            "uas_mukhada_studio": "/studio/mukhada",
            "uas_analyze_lyrics": "/lyrics/analyze",
            "uas_improve_lyrics": "/lyrics/improve",
            "uas_translate_lyrics": "/lyrics/translate",
            "uas_recommend_genres": "/music/genres",
            "uas_map_melody": "/music/melody-map",
            "uas_generate_music_direction_sheet": "/music/direction-sheet",
            "uas_multi_persona_prompts": "/music/prompts",
            "uas_export_midi": "/audio/midi",
            "uas_render_notation": "/notation/render",
            "uas_generate_score_package": "/notation/score-package",
            "uas_validate_notation": "/notation/validate",
            "uas_export_musicxml": "/audio/musicxml",
            "uas_singer_profile": "/vocal/singer-profile",
            "uas_vocal_safety_check": "/vocal/safety-check",
            "uas_validate_language_ratio": "/validation/language-ratio",
            "uas_analyze_rap_flow": "/rap/flow-analyze",
            "uas_audit_quality_control": "/qc/audit",
            "uas_improve_lyrics_tiered": "/lyrics/improve-tiered",
            "uas_audit_semantic_intent": "/audit/semantic-intent",
            "uas_generate_validation_package": "/validation/package"
        }

        mcp_tool_names = [t["name"] for t in self.mcp.tools]
        self.assertEqual(len(mcp_tool_names), 22)

        for tool_name in mcp_tool_names:
            expected_path = tool_to_path.get(tool_name)
            self.assertIsNotNone(expected_path, f"MCP tool {tool_name} not mapped in tool_to_path dictionary.")
            self.assertIn(expected_path, paths, f"Path {expected_path} for tool {tool_name} missing from openapi.json.")


if __name__ == "__main__":
    unittest.main()
