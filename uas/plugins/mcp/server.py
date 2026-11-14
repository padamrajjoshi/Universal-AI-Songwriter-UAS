"""Model Context Protocol (MCP) Server for Universal AI Songwriter v2.0.

Exposes UAS v2.0 capabilities via stdio JSON-RPC for seamless integration with
Antigravity, Claude, Cursor, and any MCP-compliant agent harness.
"""

import sys
import json
from typing import Dict, Any
from uas.core.engine import SongwritingEngine
from uas.core.enums import LanguageMode, Genre, VocalArrangementType, ImprovementType, CreativeMode


class UASMCPServer:
    """Stdio-based JSON-RPC MCP Server implementation."""

    def __init__(self):
        self.engine = SongwritingEngine()
        self.tools = [
            {
                "name": "uas_write_song",
                "description": "Generate a complete, professionally structured multilingual song (Nepali, Hindi, English, Bilingual).",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "idea": {"type": "string", "description": "Core theme or story idea"},
                        "language": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"},
                        "genre": {
                            "type": "string",
                            "default": "romantic",
                            "description": "Musical genre or custom fusion (e.g. 'romantic', 'folk', 'hip_hop', 'pop', 'rock', 'r_and_b', 'country', 'lok_pop_fusion', 'jazz', 'lo_fi', 'metal', 'sufi_rock', or any custom fusion)"
                        },
                        "vocal": {"type": "string", "enum": [e.value for e in VocalArrangementType], "default": "male_solo"}
                    },
                    "required": ["idea"]
                }
            },
            {
                "name": "uas_mukhada_studio",
                "description": "Generate 4 professionally differentiated Mukhada (Chorus / Refrain) variations across distinct archetypes.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "concept": {"type": "string", "description": "Chorus theme or emotional hook"},
                        "language": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"},
                        "genre": {
                            "type": "string",
                            "default": "romantic",
                            "description": "Musical genre or custom fusion (e.g. 'romantic', 'folk', 'pop', 'hip_hop', 'r_and_b', 'country', 'lok_pop_fusion', 'jazz', etc.)"
                        }
                    },
                    "required": ["concept"]
                }
            },
            {
                "name": "uas_analyze_lyrics",
                "description": "Analyze lyrics for syllable counts, matras, rhyme schemes, and vocal singability.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "lyrics": {"type": "string", "description": "Lyrics to analyze"},
                        "language": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"}
                    },
                    "required": ["lyrics"]
                }
            },
            {
                "name": "uas_improve_lyrics",
                "description": "Polish and enhance lyrics while strictly preserving the author's original poetic meaning.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "lyrics": {"type": "string", "description": "Lyrics to enhance"},
                        "types": {"type": "array", "items": {"type": "string"}, "description": "List of improvement types"},
                        "language": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"}
                    },
                    "required": ["lyrics"]
                }
            },
            {
                "name": "uas_translate_lyrics",
                "description": "Musically and poetically translate lyrics across Nepali, Hindi, and English.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "lyrics": {"type": "string", "description": "Lyrics to translate"},
                        "from_lang": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"},
                        "to_lang": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "english"}
                    },
                    "required": ["lyrics"]
                }
            },
            {
                "name": "uas_recommend_genres",
                "description": "Analyze concept or lyrics and recommend top 5 genres, primary genre, fusion, and incompatible genres.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "idea": {"type": "string", "description": "Lyrical concept or phrase"},
                        "language": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"}
                    },
                    "required": ["idea"]
                }
            },
            {
                "name": "uas_map_melody",
                "description": "Map every word of a lyrical line to explicit melody direction, duration (beats/sec), and performance expression.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "line": {"type": "string", "description": "Lyrical line to map"},
                        "key": {"type": "string", "default": "C"},
                        "scale": {"type": "string", "default": "major"},
                        "bpm": {"type": "integer", "default": 90}
                    },
                    "required": ["line"]
                }
            },
            {
                "name": "uas_generate_music_direction_sheet",
                "description": "Generate exhaustive 30-point Complete Music Direction Report for studio production.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "idea": {"type": "string", "description": "Song concept"},
                        "language": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"},
                        "genre": {
                            "type": "string",
                            "default": "romantic",
                            "description": "Musical genre or custom fusion (e.g. 'romantic', 'folk', 'pop', 'rock', 'r_and_b', 'country', 'jazz', etc.)"
                        },
                        "voice": {"type": "string", "default": "baritone"}
                    },
                    "required": ["idea"]
                }
            },
            {
                "name": "uas_multi_persona_prompts",
                "description": "Generate distinct, tailored prompts for Suno, Udio, Human Composer, Producer, and Vocalist.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "idea": {"type": "string", "description": "Song concept"},
                        "language": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"},
                        "genre": {
                            "type": "string",
                            "default": "romantic",
                            "description": "Musical genre or custom fusion (e.g. 'romantic', 'folk', 'pop', 'hip_hop', 'r_and_b', 'country', 'jazz', etc.)"
                        }
                    },
                    "required": ["idea"]
                }
            },
            {
                "name": "uas_export_midi",
                "description": "Export chord progression, melody, or 3-track full arrangement (Melody, Chords, Bass) to standard MIDI (.mid) file.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "chords": {"type": "string", "description": "Comma-separated chords (e.g. 'C,G,Am,F')"},
                        "output_path": {"type": "string", "description": "Destination .mid file path"},
                        "bpm": {"type": "integer", "default": 90},
                        "include_full_arrangement": {
                            "type": "boolean",
                            "default": False,
                            "description": "If true, exports a 3-track SMF Type 1 file with Lead Melody+Lyrics, Chords, and Bass."
                        },
                        "melody_notes": {
                            "type": "string",
                            "default": "",
                            "description": "Optional guide melody notes string (e.g. 'C4:1:माया,D4:1:मेरो,E4:2:हो' or 'C4:1,D4:1,E4:2') for full arrangement."
                        }
                    },
                    "required": ["chords", "output_path"]
                }
            },
            {
                "name": "uas_render_notation",
                "description": "Render a lyrical line into Bhatkhande, Paluskar, Modern Sargam, or Western notation.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "line": {"type": "string", "description": "Lyrical phrase"},
                        "notes": {"type": "string", "description": "Space-separated notes"},
                        "key": {"type": "string", "default": "C"},
                        "system": {"type": "string", "enum": ["bhatkhande", "paluskar", "modern", "western"], "default": "bhatkhande"}
                    },
                    "required": ["line", "notes"]
                }
            },
            {
                "name": "uas_generate_score_package",
                "description": "Generate complete 8-format score package and validation diagnostics.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "default": "UAS Score"},
                        "line": {"type": "string", "description": "Lyrical line"},
                        "notes": {"type": "string", "description": "Space-separated notes"},
                        "key": {"type": "string", "default": "C"},
                        "bpm": {"type": "integer", "default": 90},
                        "taal": {"type": "string", "default": "Keharwa"}
                    },
                    "required": ["line", "notes"]
                }
            },
            {
                "name": "uas_validate_notation",
                "description": "Validate a score for measure duration mismatches and conflicting vocal tags.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "line": {"type": "string", "description": "Lyrical line with vocal tags"},
                        "notes": {"type": "string", "description": "Sargam notes"},
                        "key": {"type": "string", "default": "C"}
                    },
                    "required": ["line", "notes"]
                }
            },
            {
                "name": "uas_export_musicxml",
                "description": "Export score to valid MusicXML 3.1 file readable by MuseScore, Sibelius, and Finale.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "default": "UAS Score"},
                        "line": {"type": "string"},
                        "notes": {"type": "string"},
                        "key": {"type": "string", "default": "C"},
                        "output_path": {"type": "string", "description": "Destination .xml or .musicxml file"}
                    },
                    "required": ["line", "notes", "output_path"]
                }
            },
            {
                "name": "uas_singer_profile",
                "description": "List or inspect persistent singer voice profiles.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["list", "get"], "default": "list"},
                        "singer_id": {"type": "string", "description": "ID of singer (for get action)"}
                    }
                }
            },
            {
                "name": "uas_vocal_safety_check",
                "description": "Evaluate vocal strain, sustained high notes, and breath hazards for a melody.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "line": {"type": "string", "description": "Lyrical line"},
                        "notes": {"type": "string", "description": "Sargam notes"},
                        "key": {"type": "string", "default": "C"},
                        "singer_id": {"type": "string", "description": "Optional singer ID"},
                        "bpm": {"type": "integer", "default": 90}
                    },
                    "required": ["line", "notes"]
                }
            },
            {
                "name": "uas_validate_language_ratio",
                "description": "Calculate and validate multilingual language distribution across word, line, bar, or section methods.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "lyrics": {"type": "string", "description": "Lyrical text to validate"},
                        "method": {"type": "string", "enum": ["word", "line", "bar", "section"], "default": "word"}
                    },
                    "required": ["lyrics"]
                }
            },
            {
                "name": "uas_analyze_rap_flow",
                "description": "Analyze rap flow cadence, syllables per beat/bar, and multisyllabic rhymes at a target BPM.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "verse_text": {"type": "string", "description": "Rap verse bars separated by newlines"},
                        "bpm": {"type": "integer", "default": 92},
                        "genre": {"type": "string", "default": "boom_bap"}
                    },
                    "required": ["verse_text"]
                }
            },
            {
                "name": "uas_audit_quality_control",
                "description": "Run comprehensive 11-category quality control audit with explicit PASS/WARNING/FAIL statuses.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "lyrics": {"type": "string", "description": "Lyrics to audit"},
                        "language": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"},
                        "bpm": {"type": "integer", "default": 92}
                    },
                    "required": ["lyrics"]
                }
            },
            {
                "name": "uas_improve_lyrics_tiered",
                "description": "Improve lyrics across three defined tiers (Light Polish, Professional Refinement, Creative Rewrite) with meaning preservation.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "lyrics": {"type": "string", "description": "Lyrics to enhance"},
                        "level": {"type": "string", "enum": ["light_polish", "professional_refinement", "creative_rewrite"], "default": "professional_refinement"},
                        "language": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"}
                    },
                    "required": ["lyrics"]
                }
            },
            {
                "name": "uas_audit_semantic_intent",
                "description": "Audit semantic invariance, polarity, and metaphors between original and revised lyrics (v2.4).",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "original_lyrics": {"type": "string", "description": "Original lyric phrase or song"},
                        "revised_lyrics": {"type": "string", "description": "Revised, translated, or improved lyric phrase"},
                        "language": {"type": "string", "enum": [e.value for e in LanguageMode], "default": "nepali"}
                    },
                    "required": ["original_lyrics", "revised_lyrics"]
                }
            },
            {
                "name": "uas_generate_validation_package",
                "description": "Generate validation templates or package reports across v2.4 validation frameworks (v2.4).",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "framework": {
                            "type": "string",
                            "enum": ["native_speaker", "real_beat", "human_creativity", "unified_dashboard"],
                            "default": "native_speaker",
                            "description": "Validation framework to target"
                        },
                        "candidates": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Optional list of lyric candidate strings to package for blind review"
                        },
                        "export_format": {
                            "type": "string",
                            "enum": ["json", "csv", "markdown"],
                            "default": "json",
                            "description": "Export format for package or report"
                        }
                    }
                }
            }
        ]

    def handle_request(self, request: Any) -> Dict[str, Any]:
        if isinstance(request, str):
            request = json.loads(request)
        req_id = request.get("id")
        method = request.get("method")
        params = request.get("params", {})

        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": self.tools}}

        if method == "tools/call":
            tool_name = params.get("name")
            args = params.get("arguments", {})

            try:
                if tool_name == "uas_write_song":
                    lang = LanguageMode(args.get("language", "nepali"))
                    raw_genre = args.get("genre", "romantic")
                    genre = Genre.from_string(raw_genre)
                    vocal = VocalArrangementType(args.get("vocal", "male_solo"))
                    song = self.engine.write_song(args["idea"], lang, genre, vocal)
                    if str(raw_genre).strip().lower() != genre.value:
                        song.metadata["custom_genre"] = raw_genre
                        song.metadata["genre_display"] = raw_genre
                        tempo_info = self.engine.tempo_engine.recommend_tempo_and_meter(raw_genre, song.mood)
                        scale_info = self.engine.scale_engine.recommend_scale_and_key(song.mood, "baritone", style=raw_genre)
                        if tempo_info.get("suggested_bpm"):
                            song.suggested_tempo_bpm = tempo_info["suggested_bpm"]
                        if scale_info.get("recommended_key"):
                            song.suggested_key = scale_info["recommended_key"]
                    export = self.engine.export_production_package(song)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {
                            "content": [{"type": "text", "text": self.engine.formatter.export_to_markdown(export)}]
                        }
                    }

                elif tool_name == "uas_mukhada_studio":
                    lang = LanguageMode(args.get("language", "nepali"))
                    raw_genre = args.get("genre", "romantic")
                    genre = Genre.from_string(raw_genre)
                    variations = self.engine.create_mukhada_variations(args["concept"], lang, genre)
                    var_dicts = [v.to_dict() for v in variations]
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(var_dicts, ensure_ascii=False, indent=2)}]}
                    }

                elif tool_name == "uas_analyze_lyrics":
                    lang = LanguageMode(args.get("language", "nepali"))
                    analysis = self.engine.execute_creative_mode(
                        CreativeMode.LYRIC_ANALYZER, lyrics=args["lyrics"], language_mode=lang
                    )
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(analysis, ensure_ascii=False, indent=2)}]}
                    }

                elif tool_name == "uas_improve_lyrics":
                    lang = LanguageMode(args.get("language", "nepali"))
                    types = [ImprovementType(t) for t in args.get("types", ["grammar_correction", "poetic_enhancement"])]
                    res = self.engine.improve_lyrics(args["lyrics"], types, lang)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(res.to_dict(), ensure_ascii=False, indent=2)}]}
                    }

                elif tool_name == "uas_translate_lyrics":
                    res = self.engine.translate_poetically(args["lyrics"], args.get("from_lang", "nepali"), args.get("to_lang", "english"))
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(res.to_dict(), ensure_ascii=False, indent=2)}]}
                    }

                elif tool_name == "uas_recommend_genres":
                    lang = LanguageMode(args.get("language", "nepali"))
                    rec = self.engine.recommend_genres_for_concept(args["idea"], lang)
                    rec_dict = {
                        "primary_genre": rec.primary_genre,
                        "rationale": rec.rationale,
                        "top_five_genres": rec.top_five_genres,
                        "recommended_fusion": rec.recommended_fusion,
                        "incompatible_genres": rec.incompatible_genres,
                        "musical_character": rec.musical_character
                    }
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(rec_dict, ensure_ascii=False, indent=2)}]}
                    }

                elif tool_name == "uas_map_melody":
                    plan = self.engine.map_word_level_melody(
                        args["line"],
                        args.get("key", "C"),
                        args.get("scale", "major"),
                        args.get("bpm", 90)
                    )
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": plan.table_markdown}]}
                    }

                elif tool_name == "uas_generate_music_direction_sheet":
                    lang = LanguageMode(args.get("language", "nepali"))
                    raw_genre = args.get("genre", "romantic")
                    genre = Genre.from_string(raw_genre)
                    voice = args.get("voice", "baritone")
                    song = self.engine.write_song(args["idea"], lang, genre)
                    if str(raw_genre).strip().lower() != genre.value:
                        song.metadata["custom_genre"] = raw_genre
                        song.metadata["genre_display"] = raw_genre
                        tempo_info = self.engine.tempo_engine.recommend_tempo_and_meter(raw_genre, song.mood)
                        scale_info = self.engine.scale_engine.recommend_scale_and_key(song.mood, voice, style=raw_genre)
                        if tempo_info.get("suggested_bpm"):
                            song.suggested_tempo_bpm = tempo_info["suggested_bpm"]
                        if scale_info.get("recommended_key"):
                            song.suggested_key = scale_info["recommended_key"]
                    sheet = self.engine.generate_music_direction_sheet(song, voice)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": sheet}]}
                    }

                elif tool_name == "uas_multi_persona_prompts":
                    lang = LanguageMode(args.get("language", "nepali"))
                    raw_genre = args.get("genre", "romantic")
                    genre = Genre.from_string(raw_genre)
                    song = self.engine.write_song(args["idea"], lang, genre)
                    if str(raw_genre).strip().lower() != genre.value:
                        song.metadata["custom_genre"] = raw_genre
                        song.metadata["genre_display"] = raw_genre
                        tempo_info = self.engine.tempo_engine.recommend_tempo_and_meter(raw_genre, song.mood)
                        scale_info = self.engine.scale_engine.recommend_scale_and_key(song.mood, "baritone", style=raw_genre)
                        if tempo_info.get("suggested_bpm"):
                            song.suggested_tempo_bpm = tempo_info["suggested_bpm"]
                        if scale_info.get("recommended_key"):
                            song.suggested_key = scale_info["recommended_key"]
                    prompts = self.engine.generate_multi_persona_prompts(song)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(prompts, ensure_ascii=False, indent=2)}]}
                    }

                elif tool_name == "uas_export_midi":
                    chord_list = [c.strip() for c in args["chords"].split(",") if c.strip()]
                    bpm = args.get("bpm", 90)
                    out_path = args["output_path"]
                    if args.get("include_full_arrangement", False):
                        melody_str = args.get("melody_notes", "")
                        melody_tuples = []
                        if melody_str:
                            for item in melody_str.split(","):
                                parts = item.strip().split(":")
                                if len(parts) >= 2:
                                    pitch = parts[0].strip()
                                    beats = float(parts[1].strip())
                                    word = parts[2].strip() if len(parts) >= 3 else None
                                    melody_tuples.append((pitch, beats, word))
                                elif len(parts) == 1 and parts[0]:
                                    melody_tuples.append((parts[0].strip(), 1.0, None))
                        else:
                            for c in chord_list:
                                root = c[:2] if len(c) > 1 and c[1] in ('#', 'b') else c[0]
                                melody_tuples.append((f"{root}4", 4.0, None))
                        path = self.engine.export_multitrack_midi(melody_tuples, chord_list, out_path, bpm)
                        msg = f"Successfully exported 3-track full arrangement MIDI (Melody, Chords, Bass) to: {path}"
                    else:
                        path = self.engine.export_midi_chords(chord_list, out_path, bpm)
                        msg = f"Successfully exported MIDI to: {path}"
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": msg}]}
                    }

                elif tool_name == "uas_render_notation":
                    line = args["line"]
                    notes = args["notes"].split()
                    key = args.get("key", "C")
                    system = args.get("system", "bhatkhande")
                    score = self.engine.create_notation_score("Snippet", line, notes, root_key=key)
                    if system == "bhatkhande":
                        txt = self.engine.score_orchestrator.render_devanagari_sargam_sheet(score)
                    elif system == "paluskar":
                        from uas.notation.indian.paluskar import PaluskarEngine
                        txt = PaluskarEngine.render_paluskar_score(score.measures, "Keharwa")
                    elif system == "western":
                        txt = self.engine.score_orchestrator.render_western_staff_sheet(score)
                    else:
                        from uas.notation.indian.modern import ModernSargamEngine
                        txt = ModernSargamEngine.render_modern_sheet(score.measures, use_devanagari=True)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": txt}]}
                    }

                elif tool_name == "uas_generate_score_package":
                    line = args["line"]
                    notes = args["notes"].split()
                    title = args.get("title", "UAS Score")
                    key = args.get("key", "C")
                    bpm = args.get("bpm", 90)
                    taal = args.get("taal", "Keharwa")
                    score = self.engine.create_notation_score(title, line, notes, root_key=key, bpm=bpm, taal_name=taal)
                    pkg = self.engine.generate_complete_score(score)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(pkg, ensure_ascii=False, indent=2, default=str)}]}
                    }

                elif tool_name == "uas_validate_notation":
                    line = args["line"]
                    notes = args["notes"].split()
                    key = args.get("key", "C")
                    score = self.engine.create_notation_score("Validation", line, notes, root_key=key)
                    val = self.engine.notation_validator.validate_score(score)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(val, ensure_ascii=False, indent=2, default=str)}]}
                    }

                elif tool_name == "uas_export_musicxml":
                    line = args["line"]
                    notes = args["notes"].split()
                    title = args.get("title", "UAS Score")
                    key = args.get("key", "C")
                    out_path = args["output_path"]
                    score = self.engine.create_notation_score(title, line, notes, root_key=key)
                    self.engine.export_score_musicxml(score, out_path)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": f"Successfully exported MusicXML to: {out_path}"}]}
                    }

                elif tool_name == "uas_singer_profile":
                    action = args.get("action", "list")
                    if action == "list":
                        profs = self.engine.singer_profile_manager.list_profiles()
                        return {
                            "jsonrpc": "2.0",
                            "id": req_id,
                            "result": {"content": [{"type": "text", "text": json.dumps(profs, ensure_ascii=False, indent=2)}]}
                        }
                    elif action == "get":
                        prof = self.engine.singer_profile_manager.get_profile(args["singer_id"])
                        from dataclasses import asdict
                        return {
                            "jsonrpc": "2.0",
                            "id": req_id,
                            "result": {"content": [{"type": "text", "text": json.dumps(asdict(prof) if prof else {}, ensure_ascii=False, indent=2)}]}
                        }

                elif tool_name == "uas_vocal_safety_check":
                    line = args["line"]
                    notes = args["notes"].split()
                    key = args.get("key", "C")
                    singer_id = args.get("singer_id", None)
                    bpm = args.get("bpm", 90)
                    score = self.engine.create_notation_score("Safety", line, notes, root_key=key)
                    all_notes = []
                    for m in score.measures:
                        all_notes.extend(m.notes)
                    safety = self.engine.check_vocal_safety(all_notes, singer_id, bpm)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(safety, ensure_ascii=False, indent=2, default=str)}]}
                    }

                elif tool_name == "uas_validate_language_ratio":
                    lyrics = args["lyrics"]
                    method = args.get("method", "word")
                    res = self.engine.validate_language_ratio(lyrics, method=method)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(res, ensure_ascii=False, indent=2, default=str)}]}
                    }

                elif tool_name == "uas_analyze_rap_flow":
                    verse = args["verse_text"].strip().split("\n")
                    bpm = args.get("bpm", 92)
                    genre = args.get("genre", "boom_bap")
                    res = self.engine.analyze_rap_flow(verse, bpm=bpm, genre_key=genre)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(res, ensure_ascii=False, indent=2, default=str)}]}
                    }

                elif tool_name == "uas_audit_quality_control":
                    lyrics = args["lyrics"]
                    lang = args.get("language", "nepali")
                    bpm = args.get("bpm", 92)
                    res = self.engine.audit_song_quality(lyrics, language=lang, bpm=bpm)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(res, ensure_ascii=False, indent=2, default=str)}]}
                    }

                elif tool_name == "uas_improve_lyrics_tiered":
                    lyrics = args["lyrics"]
                    lvl = args.get("level", "professional_refinement")
                    lang_str = args.get("language", "nepali")
                    lang_enum = LanguageMode.NEPALI if lang_str == "nepali" else (LanguageMode.HINDI if lang_str == "hindi" else LanguageMode.ENGLISH)
                    res = self.engine.improve_lyrics_tiered(lyrics, level=lvl, language_mode=lang_enum)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(res, ensure_ascii=False, indent=2, default=str)}]}
                    }

                elif tool_name == "uas_audit_semantic_intent":
                    orig = args["original_lyrics"]
                    rev = args["revised_lyrics"]
                    res = self.engine.audit_semantic_intent(orig, rev)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": json.dumps(res, ensure_ascii=False, indent=2, default=str)}]}
                    }

                elif tool_name == "uas_generate_validation_package":
                    fw = args.get("framework", "native_speaker")
                    cand = args.get("candidates", [])
                    fmt = args.get("export_format", "json")
                    res_str = self.engine.generate_validation_package(framework=fw, candidates=cand, export_format=fmt)
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": res_str}]}
                    }

                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Unknown tool: {tool_name}"}
                }
            except Exception as e:
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32000, "message": str(e)}
                }

        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32601, "message": f"Unknown method: {method}"}
        }

    def run_stdio(self):
        """Standard IO JSON-RPC loop."""
        for line in sys.stdin:
            if not line.strip():
                continue
            try:
                request = json.loads(line)
                response = self.handle_request(request)
                sys.stdout.write(json.dumps(response, ensure_ascii=False) + "\n")
                sys.stdout.flush()
            except Exception as e:
                err_resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(e)}}
                sys.stdout.write(json.dumps(err_resp) + "\n")
                sys.stdout.flush()


# Alias for compatibility
MCPServer = UASMCPServer


def main():
    server = UASMCPServer()
    server.run_stdio()


if __name__ == "__main__":
    main()
