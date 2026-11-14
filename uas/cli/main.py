"""Universal AI Songwriter (UAS) v2.0 - Command Line Interface.

Provides terminal commands for songwriting, music theory, scales, chords, taals,
word-level melody mapping, 30-point music direction sheets, MIDI export, and multi-persona prompts.
"""

import sys
import argparse
import json
from typing import List
from uas.core.engine import SongwritingEngine
from uas.core.enums import LanguageMode, Genre, VocalArrangementType, CreativeMode, ImprovementType
from uas.notation import PaluskarEngine, ModernSargamEngine, BhatkhandeEngine
from uas.vocal import SingerVoiceProfile
from uas import __version__


def parse_args():
    parser = argparse.ArgumentParser(
        prog="uas",
        description=f"Universal AI Songwriter (UAS) v{__version__} - Music Composition & Vocal Intelligence Edition"
    )
    parser.add_argument("--version", action="version", version=f"uas {__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # Command: write
    write_parser = subparsers.add_parser("write", help="Write a complete song from an idea")
    write_parser.add_argument("--idea", "-i", type=str, default="A timeless romantic song", help="Song concept or seed idea")
    write_parser.add_argument("--lang", "-l", type=str, default="nepali", choices=[e.value for e in LanguageMode], help="Language mode")
    write_parser.add_argument("--genre", "-g", type=str, default="romantic", help="Musical genre or custom fusion (e.g. romantic, pop, hip_hop, r_and_b, country, lok_pop_fusion)")
    write_parser.add_argument("--vocal", "-v", type=str, default="male_solo", choices=[e.value for e in VocalArrangementType], help="Vocal arrangement")
    write_parser.add_argument("--format", "-f", type=str, default="text", choices=["text", "json", "suno", "markdown"], help="Output format")

    # Command: mukhada
    mukhada_parser = subparsers.add_parser("mukhada", help="Generate 4 differentiated Mukhada variations")
    mukhada_parser.add_argument("--concept", "-c", type=str, default="Love in the mountains", help="Chorus concept")
    mukhada_parser.add_argument("--lang", "-l", type=str, default="nepali", choices=[e.value for e in LanguageMode], help="Language mode")
    mukhada_parser.add_argument("--genre", "-g", type=str, default="romantic", help="Musical genre or custom fusion")

    # Command: analyze
    analyze_parser = subparsers.add_parser("analyze", help="Analyze lyrics for syllables, matras, rhymes, and singability")
    analyze_parser.add_argument("--text", "-t", type=str, help="Lyrics text to analyze (or use --file)")
    analyze_parser.add_argument("--file", type=str, help="Path to text file containing lyrics")
    analyze_parser.add_argument("--lang", "-l", type=str, default="nepali", choices=[e.value for e in LanguageMode], help="Language mode")

    # Command: improve
    improve_parser = subparsers.add_parser("improve", help="Enhance lyrics while preserving original poetic soul")
    improve_parser.add_argument("--text", "-t", type=str, help="Lyrics to improve")
    improve_parser.add_argument("--file", type=str, help="File with lyrics")
    improve_parser.add_argument("--lang", "-l", type=str, default="nepali", choices=[e.value for e in LanguageMode], help="Language mode")
    improve_parser.add_argument("--types", type=str, default="grammar,vocabulary,poetic,rhyming", help="Comma-separated improvement types")

    # Command: translate
    trans_parser = subparsers.add_parser("translate", help="Musically translate lyrics")
    trans_parser.add_argument("--text", "-t", type=str, required=True, help="Text to translate")
    trans_parser.add_argument("--from-lang", type=str, default="nepali", help="Source language")
    trans_parser.add_argument("--to-lang", type=str, default="english", help="Target language")

    # Command: genres (v2.0)
    genres_parser = subparsers.add_parser("genres", help="Recommend optimal genres and fusions for a concept or lyrics")
    genres_parser.add_argument("--idea", "--concept", "-i", dest="idea", type=str, required=True, help="Song idea or lyric text")
    genres_parser.add_argument("--lang", "-l", type=str, default="nepali", choices=[e.value for e in LanguageMode], help="Language mode")

    # Command: melody (v2.0)
    melody_parser = subparsers.add_parser("melody", help="Generate word-level melody and note duration plan for a line")
    melody_parser.add_argument("--line", type=str, required=True, help="Lyrical line to map")
    melody_parser.add_argument("--key", type=str, default="C", help="Root key (e.g. C, D, G)")
    melody_parser.add_argument("--scale", type=str, default="major", help="Scale type")
    melody_parser.add_argument("--bpm", type=int, default=90, help="Tempo in BPM")

    # Command: sheet (v2.0)
    sheet_parser = subparsers.add_parser("sheet", help="Generate 30-Point Complete Music Direction Report")
    sheet_parser.add_argument("--idea", "-i", type=str, default="Mountain love story", help="Song idea")
    sheet_parser.add_argument("--lang", "-l", type=str, default="nepali", choices=[e.value for e in LanguageMode], help="Language mode")
    sheet_parser.add_argument("--genre", "-g", type=str, default="romantic", help="Musical genre or custom fusion")
    sheet_parser.add_argument("--voice", type=str, default="baritone", choices=["bass", "baritone", "tenor", "contralto", "mezzo_soprano", "soprano"], help="Singer voice type")

    # Command: midi (v2.0)
    midi_parser = subparsers.add_parser("midi", help="Export melody, chords, or 3-track full arrangement to standard MIDI file")
    midi_parser.add_argument("--chords", type=str, help="Comma-separated chord names (e.g. 'C,G,Am,F')")
    midi_parser.add_argument("--melody", type=str, default="", help="Melody notes string (e.g. 'C4:1:माया,D4:1:मेरो,E4:2:हो' or 'C4:1,D4:1,E4:2')")
    midi_parser.add_argument("--full", action="store_true", help="Export 3-track full arrangement (Melody, Chords, Bass)")
    midi_parser.add_argument("--output", "-o", type=str, required=True, help="Output .mid file path")
    midi_parser.add_argument("--bpm", type=int, default=90, help="Tempo BPM")

    # Command: prompts (v2.0)
    prompts_parser = subparsers.add_parser("prompts", help="Generate multi-persona prompts (Suno, Udio, Composer, Producer, Vocalist)")
    prompts_parser.add_argument("--idea", "-i", type=str, default="Himalayan dawn", help="Song idea")
    prompts_parser.add_argument("--lang", "-l", type=str, default="nepali", choices=[e.value for e in LanguageMode], help="Language mode")
    prompts_parser.add_argument("--genre", "-g", type=str, default="folk", help="Musical genre or custom fusion")

    # Command: workflow (v2.0)
    wf_parser = subparsers.add_parser("workflow", help="Execute any of the 10 Interactive Music Creation Workflows (A through J)")
    wf_parser.add_argument("--mode", "-m", type=str, required=True, help="Workflow Mode (A, B, C, D, E, F, G, H, I, J)")
    wf_parser.add_argument("--idea", "--input", "-i", dest="idea", type=str, default="Song idea", help="Song concept")
    wf_parser.add_argument("--lang", "-l", type=str, default="nepali", help="Language")

    # Command: notation (v2.1)
    not_parser = subparsers.add_parser("notation", help="Render lyrical line into Bhatkhande, Paluskar, Modern Sargam, or Western notation")
    not_parser.add_argument("--line", "-l", type=str, required=True, help="Lyrical line")
    not_parser.add_argument("--notes", "-n", type=str, required=True, help="Space-separated notes (e.g. 'Sa Re Ga Ma Pa' or 'C4 D4 E4 F4 G4')")
    not_parser.add_argument("--system", "-s", type=str, default="bhatkhande", choices=["bhatkhande", "paluskar", "modern", "western"], help="Target notation system")
    not_parser.add_argument("--key", "-k", type=str, default="C", help="Root key (default: C)")

    # Command: score (v2.1)
    score_parser = subparsers.add_parser("score", help="Generate complete multi-format music score package and MusicXML")
    score_parser.add_argument("--title", "-t", type=str, default="UAS Score", help="Song title")
    score_parser.add_argument("--line", "-l", type=str, required=True, help="Lyrical line")
    score_parser.add_argument("--notes", "-n", type=str, required=True, help="Space-separated Sargam notes")
    score_parser.add_argument("--key", "-k", type=str, default="C", help="Root key")
    score_parser.add_argument("--bpm", type=int, default=90, help="Tempo BPM")
    score_parser.add_argument("--taal", type=str, default="Keharwa", help="Taal name (Keharwa, Dadra, Teentaal, Rupak, etc.)")
    score_parser.add_argument("--musicxml", "-x", type=str, help="Output MusicXML file path")

    # Command: validate-notation (v2.1)
    val_parser = subparsers.add_parser("validate-notation", help="Validate score or phrase for duration mismatches and vocal conflicts")
    val_parser.add_argument("--line", "-l", type=str, required=True, help="Lyrical line with vocal tags")
    val_parser.add_argument("--notes", "-n", type=str, required=True, help="Sargam notes")
    val_parser.add_argument("--key", "-k", type=str, default="C", help="Key")

    # Command: singer (v2.1)
    singer_parser = subparsers.add_parser("singer", help="Manage persistent singer voice profiles")
    singer_parser.add_argument("--list", action="store_true", help="List all registered singer profiles")
    singer_parser.add_argument("--id", type=str, help="Singer ID")
    singer_parser.add_argument("--name", type=str, help="Singer full name")
    singer_parser.add_argument("--low", type=str, help="Lowest comfortable pitch (e.g. G2)")
    singer_parser.add_argument("--high", type=str, help="Highest comfortable pitch (e.g. E4)")

    # Command: preview (v2.1)
    prev_parser = subparsers.add_parser("preview", help="Generate both multi-track MIDI and synthesized WAV audio preview")
    prev_parser.add_argument("--notes", "-n", type=str, required=True, help="Comma-separated pitch:beats pairs (e.g. 'C4:1.0,E4:1.0,G4:2.0')")
    prev_parser.add_argument("--output", "-o", type=str, required=True, help="Output base path (without extension; creates .mid and .wav)")
    prev_parser.add_argument("--bpm", type=int, default=90, help="Tempo BPM")

    # Command: ratio (v2.2)
    ratio_parser = subparsers.add_parser("ratio", help="Validate multilingual language ratio across word, line, bar, or section methods")
    ratio_parser.add_argument("--text", "-t", type=str, help="Lyrics text to validate")
    ratio_parser.add_argument("--file", type=str, help="Path to text file containing lyrics")
    ratio_parser.add_argument("--method", "-m", type=str, default="word", choices=["word", "line", "bar", "section"], help="Ratio calculation method")

    # Command: prosody (v2.2)
    prosody_parser = subparsers.add_parser("prosody", help="Phonetic prosody, spoken syllables, schwa deletion, and friction analysis")
    prosody_parser.add_argument("--line", "-l", type=str, required=True, help="Lyrical line to analyze")
    prosody_parser.add_argument("--lang", type=str, default="nepali", choices=["nepali", "hindi"], help="Language")

    # Command: rap-flow (v2.2)
    rap_parser = subparsers.add_parser("rap-flow", help="Analyze rap flow cadence, syllables per beat/bar, and multisyllabic rhymes")
    rap_parser.add_argument("--text", "-t", type=str, help="Verse text (lines separated by newlines)")
    rap_parser.add_argument("--file", type=str, help="Path to verse file")
    rap_parser.add_argument("--bpm", "-b", type=int, default=92, help="Tempo in BPM")
    rap_parser.add_argument("--genre", "-g", type=str, default="boom_bap", help="Rap subgenre (boom_bap, hardcore, trap, drill, etc.)")
    rap_parser.add_argument("--lang", type=str, default="nepali", help="Language")

    # Command: qc (v2.2)
    qc_parser = subparsers.add_parser("qc", help="Run 11-category quality control audit with PASS/WARNING/FAIL statuses")
    qc_parser.add_argument("--text", "-t", type=str, help="Full song lyrics to audit")
    qc_parser.add_argument("--file", type=str, help="Path to lyrics file")
    qc_parser.add_argument("--lang", type=str, default="nepali", help="Primary language")
    qc_parser.add_argument("--bpm", type=int, default=92, help="Tempo BPM")
    qc_parser.add_argument("--genre", type=str, default="boom_bap", help="Genre key")

    # Command: synonym (v2.2)
    syn_parser = subparsers.add_parser("synonym", help="Suggest syllable-matched meaning-preserving lyrical synonyms")
    syn_parser.add_argument("--concept", "-c", type=str, required=True, help="Target concept (love, sorrow, pride_struggle)")
    syn_parser.add_argument("--syllables", "-s", type=int, required=True, help="Target syllable count (1, 2, 3, 4)")
    syn_parser.add_argument("--lang", type=str, default="nepali", help="Language (nepali, hindi)")

    # Command: modes
    subparsers.add_parser("modes", help="List all 16 supported Creative Songwriting Modes")

    # Command: semantic-audit (v2.4)
    sem_parser = subparsers.add_parser("semantic-audit", help="Audit semantic invariance, polarity, and metaphors between original and revised lyrics")
    sem_parser.add_argument("--original", "-o", type=str, required=True, help="Original lyrics string or file path")
    sem_parser.add_argument("--revised", "-r", type=str, required=True, help="Revised lyrics string or file path")
    sem_parser.add_argument("--lang", type=str, default="nepali", choices=["nepali", "hindi", "english"], help="Language")

    # Command: validate-package (v2.4)
    pkg_parser = subparsers.add_parser("validate-package", help="Generate blind validation packages or unified dashboard reports across v2.4 frameworks")
    pkg_parser.add_argument("--framework", "-f", type=str, default="native_speaker", choices=["native_speaker", "real_beat", "human_creativity", "unified_dashboard"], help="Validation framework")
    pkg_parser.add_argument("--format", type=str, default="json", choices=["json", "csv", "markdown"], help="Output format")
    pkg_parser.add_argument("--text", "-t", type=str, help="Optional lyric text/candidate to package")
    pkg_parser.add_argument("--file", type=str, help="Optional path to lyric file")

    return parser.parse_args()


def main():
    args = parse_args()
    engine = SongwritingEngine()

    if not args.command:
        print(f"🎵 Universal AI Songwriter (UAS) v{__version__} — Music & Vocal Intelligence Edition")
        print("Run 'uas --help' for commands, or 'uas sheet --help'.")
        print("\nQuick Start Examples:")
        print("  uas write --idea 'Himalayan love story' --lang nepali --genre romantic")
        print("  uas genres --idea 'A sad song of heartbreak and tears' --lang hindi")
        print("  uas melody --line 'तिमी नै मेरो जीवन हौ' --key C --bpm 90")
        print("  uas sheet --idea 'Mountain ballad' --voice baritone")
        print("  uas midi --chords 'C,G,Am,F' --output test_chords.mid")
        return

    if args.command == "modes":
        print("🎵 Universal AI Songwriter - 16 Creative Modes:")
        for idx, mode in enumerate(CreativeMode, start=1):
            name = mode.value.replace("_", " ").title()
            print(f"  {idx:2d}. {name} (ID: {mode.value})")
        return

    if args.command == "write":
        lang = LanguageMode(args.lang)
        genre = Genre.from_string(args.genre)
        vocal = VocalArrangementType(args.vocal)
        song = engine.write_song(idea=args.idea, language_mode=lang, genre=genre, vocal_arrangement=vocal)
        if args.genre:
            song.metadata["custom_genre"] = args.genre
            song.metadata["genre_display"] = args.genre.replace("_", " ").title()
            tempo_info = engine.tempo_engine.recommend_tempo_and_meter(args.genre, song.mood)
            scale_info = engine.scale_engine.recommend_scale_and_key(song.mood, "baritone", style=args.genre)
            if tempo_info.get("suggested_bpm"):
                song.suggested_tempo_bpm = tempo_info["suggested_bpm"]
            if scale_info.get("recommended_key"):
                song.suggested_key = scale_info["recommended_key"]
        export = engine.export_production_package(song)

        if args.format == "json":
            print(engine.formatter.export_to_json(export))
        elif args.format == "markdown":
            print(engine.formatter.export_to_markdown(export))
        elif args.format == "suno":
            print("--- SUNO / UDIO PROMPT ---")
            print(export.suno_udio_prompt)
            print("\n--- SUNO / UDIO LYRICS ---")
            print(export.suno_udio_lyrics)
        else:
            display_genre = song.metadata.get("genre_display", genre.value)
            print(f"🎵 SONG: {song.title}")
            print(f"Language: {song.language_mode.display_name} | Genre: {display_genre} | Tempo: {song.suggested_tempo_bpm} BPM")
            print("\n" + export.clean_lyrics)
            print("\n" + "=" * 50)
            print(f"Suno Prompt: {export.suno_udio_prompt}")

    elif args.command == "mukhada":
        lang = LanguageMode(args.lang)
        genre = Genre.from_string(args.genre)
        variations = engine.create_mukhada_variations(args.concept, lang, genre)
        print(f"🎵 MUKHADA CREATION STUDIO ({len(variations)} Variations):\n")
        for v in variations:
            print(f"Variation {v.variation_id}: [{v.archetype}] - {v.title}")
            print("Lines:")
            for l, syl, mat in zip(v.lines, v.syllable_counts, v.matra_counts):
                print(f"  {l:<45} (Syllables: {syl} | Matras: {mat})")
            print(f"Rhyme Scheme: {v.rhyme_scheme} | Singability: {v.singability_score}/100")
            print(f"Vocal Tip: {v.vocal_tip}")
            print("-" * 60)

    elif args.command == "analyze":
        text = args.text
        if not text and args.file:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read()
        if not text:
            print("Error: Please provide --text or --file.")
            sys.exit(1)

        lang = LanguageMode(args.lang)
        analysis = engine.execute_creative_mode(CreativeMode.LYRIC_ANALYZER, lyrics=text, language_mode=lang)
        print(json.dumps(analysis, ensure_ascii=False, indent=2))

    elif args.command == "improve":
        text = args.text
        if not text and args.file:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read()
        if not text:
            print("Error: Please provide --text or --file.")
            sys.exit(1)

        lang = LanguageMode(args.lang)
        type_keys = [t.strip() for t in args.types.split(",") if t.strip()]
        imp_types = [ImprovementType(tk) for tk in type_keys if tk in [e.value for e in ImprovementType]]

        result = engine.improve_lyrics(text, imp_types, lang)
        print("🎵 ORIGINAL LYRICS:\n", result.original_lyrics)
        print("\n✨ IMPROVED LYRICS:\n", result.improved_lyrics)
        print("\n📝 EXPLANATIONS:")
        for exp in result.explanations:
            print(f"  • {exp}")
        print(f"\n🛡️ PRESERVED ESSENCE: {result.preserved_poetic_essence}")

    elif args.command == "translate":
        res = engine.translate_poetically(args.text, args.from_lang, args.to_lang)
        print(f"🎵 POETIC TRANSLATION ({res.source_language.upper()} -> {res.target_language.upper()}):")
        print("\n--- ORIGINAL ---")
        print(res.original_text)
        print("\n--- POETIC & SINGABLE ---")
        print(res.poetic_translation)
        print("\n--- MUSICAL ADAPTATIONS ---")
        for ad in res.musical_adaptations:
            print(f"  • {ad}")
        print(f"\nRhythm Preservation Score: {res.rhythm_preservation_score}/100")

    elif args.command == "genres":
        lang = LanguageMode(args.lang)
        rec = engine.recommend_genres_for_concept(args.idea, lang)
        print(f"🎵 GENRE RECOMMENDATION FOR: \"{args.idea}\"")
        print(f"• Primary Genre:      {rec.primary_genre}")
        print(f"• Musical Rationale:  {rec.rationale}")
        print(f"• Recommended Fusion: {rec.recommended_fusion}")
        print("\nTop 5 Suitable Genres:")
        for idx, g in enumerate(rec.top_five_genres, start=1):
            print(f"  {idx}. {g['genre']:<25} - {g['why']}")
        if rec.incompatible_genres:
            print("\nIncompatible Genres (Would Damage Emotion):")
            for inc in rec.incompatible_genres:
                print(f"  ⚠️  {inc['genre']}: {inc['reason']}")

    elif args.command == "melody":
        plan = engine.map_word_level_melody(args.line, args.key, args.scale, args.bpm)
        print(plan.table_markdown)

    elif args.command == "sheet":
        lang = LanguageMode(args.lang)
        genre = Genre.from_string(args.genre)
        song = engine.write_song(args.idea, lang, genre)
        if args.genre:
            song.metadata["custom_genre"] = args.genre
            song.metadata["genre_display"] = args.genre.replace("_", " ").title()
            tempo_info = engine.tempo_engine.recommend_tempo_and_meter(args.genre, song.mood)
            scale_info = engine.scale_engine.recommend_scale_and_key(song.mood, args.voice, style=args.genre)
            if tempo_info.get("suggested_bpm"):
                song.suggested_tempo_bpm = tempo_info["suggested_bpm"]
            if scale_info.get("recommended_key"):
                song.suggested_key = scale_info["recommended_key"]
        sheet = engine.generate_music_direction_sheet(song, args.voice)
        print(sheet)

    elif args.command == "midi":
        if args.full:
            if not args.chords:
                print("Error: --full arrangement requires --chords (e.g. 'C,G,Am,F')")
                return
            chord_list = [c.strip() for c in args.chords.split(",") if c.strip()]
            melody_tuples = []
            if args.melody:
                for item in args.melody.split(","):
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
            path = engine.export_multitrack_midi(melody_tuples, chord_list, args.output, args.bpm)
            print(f"✅ Exported 3-track full arrangement MIDI (Melody, Chords, Bass) to: {path}")
        elif args.chords:
            chord_list = [c.strip() for c in args.chords.split(",") if c.strip()]
            path = engine.export_midi_chords(chord_list, args.output, args.bpm)
            print(f"✅ Exported chord progression MIDI to: {path}")
        else:
            print("Please provide --chords (e.g. 'C,G,Am,F') or use --full")

    elif args.command == "prompts":
        lang = LanguageMode(args.lang)
        genre = Genre.from_string(args.genre)
        song = engine.write_song(args.idea, lang, genre)
        if args.genre:
            song.metadata["custom_genre"] = args.genre
            song.metadata["genre_display"] = args.genre.replace("_", " ").title()
            tempo_info = engine.tempo_engine.recommend_tempo_and_meter(args.genre, song.mood)
            scale_info = engine.scale_engine.recommend_scale_and_key(song.mood, "baritone", style=args.genre)
            if tempo_info.get("suggested_bpm"):
                song.suggested_tempo_bpm = tempo_info["suggested_bpm"]
            if scale_info.get("recommended_key"):
                song.suggested_key = scale_info["recommended_key"]
        p = engine.generate_multi_persona_prompts(song)
        print("=== 1. SUNO AI PROMPT ===")
        print(p["suno"]["style_of_music_prompt"])
        print("\n=== 2. UDIO AI PROMPT ===")
        print(p["udio"]["prompt_tags"])
        print("\n=== 3. HUMAN COMPOSER BRIEF ===")
        print(p["composer_brief"])
        print("=== 4. STUDIO PRODUCER CHEAT SHEET ===")
        print(p["producer_sheet"])
        print("=== 5. VOCALIST PERFORMANCE SHEET ===")
        print(p["vocalist_sheet"])

    elif args.command == "workflow":
        res = engine.execute_interactive_workflow(args.mode, idea=args.idea, language_mode=args.lang)
        print(f"🎵 WORKFLOW RESULT: {res['workflow']}")
        for k, v in res.items():
            if k != "workflow":
                if isinstance(v, str):
                    print(f"\n{v}")
                elif hasattr(v, "to_dict"):
                    print(json.dumps(v.to_dict(), ensure_ascii=False, indent=2))
                elif isinstance(v, dict):
                    print(json.dumps(v, ensure_ascii=False, indent=2))
                else:
                    print(f"{k}: {v}")

    elif args.command == "notation":
        sargam_toks = args.notes.strip().split()
        score = engine.create_notation_score(
            title="Notation Snippet",
            lyric_line=args.line,
            sargam_tokens=sargam_toks,
            root_key=args.key
        )
        if args.system == "bhatkhande":
            print(engine.score_orchestrator.render_devanagari_sargam_sheet(score))
        elif args.system == "paluskar":
            print(PaluskarEngine.render_paluskar_score(score.measures, score.taal_name or "Keharwa"))
        elif args.system == "modern":
            print(ModernSargamEngine.render_modern_sheet(score.measures, use_devanagari=True))
        elif args.system == "western":
            print(engine.score_orchestrator.render_western_staff_sheet(score))

    elif args.command == "score":
        sargam_toks = args.notes.strip().split()
        score = engine.create_notation_score(
            title=args.title,
            lyric_line=args.line,
            sargam_tokens=sargam_toks,
            root_key=args.key,
            bpm=args.bpm,
            taal_name=args.taal
        )
        pkg = engine.generate_complete_score(score)
        print(pkg["devanagari_sargam"])
        print("\n" + pkg["western_staff"])
        print("\n" + pkg["vocal_performance"])
        print("\n" + pkg["lyric_alignment"])
        print("\n" + pkg["taal_rhythm"])
        print(f"\n✅ Validation: {pkg['validation']['summary']}")

        if args.musicxml:
            engine.export_score_musicxml(score, args.musicxml)
            print(f"✅ Exported MusicXML score to: {args.musicxml}")

    elif args.command == "validate-notation":
        sargam_toks = args.notes.strip().split()
        score = engine.create_notation_score(
            title="Validation Score",
            lyric_line=args.line,
            sargam_tokens=sargam_toks,
            root_key=args.key
        )
        val = engine.notation_validator.validate_score(score)
        print(f"🎵 Score Validation Report:")
        print(f"Status : {'PASSED' if val['is_valid'] else 'FAILED'}")
        print(f"Errors : {val['total_errors']} | Warnings: {val['total_warnings']}")
        print(f"Summary: {val['summary']}")
        if val["issues"]:
            print("\nIssues Detected:")
            for issue in val["issues"]:
                print(f"  • [{issue.severity}] {issue.location}: {issue.message}")
                print(f"    Suggested Correction: {issue.suggested_correction}")

    elif args.command == "singer":
        if args.list:
            profs = engine.singer_profile_manager.list_profiles()
            print("🎵 Registered Singer Profiles:")
            if not profs:
                print("  No profiles registered yet.")
            for p in profs:
                print(f"  • {p['name']} (ID: {p['singer_id']}): Range {p['comfortable_range']} | Register: {p['primary_register']}")
        elif args.id and args.name:
            prof = SingerVoiceProfile(
                singer_id=args.id,
                name=args.name,
                lowest_comfortable_pitch=args.low or "A2",
                highest_comfortable_pitch=args.high or "F4"
            )
            saved = engine.singer_profile_manager.save_profile(prof)
            print(f"✅ Saved singer profile '{prof.name}' (ID: {prof.singer_id}) to: {saved}")
        elif args.id:
            p = engine.singer_profile_manager.get_profile(args.id)
            if p:
                print(f"🎵 Singer Profile: {p.name} (ID: {p.singer_id})")
                print(f"• Comfortable Range: {p.lowest_comfortable_pitch} to {p.highest_comfortable_pitch}")
                print(f"• Tessitura:         {p.comfortable_tessitura}")
                print(f"• Primary Register:  {p.primary_register}")
                print(f"• Preferred Keys:    {', '.join(p.preferred_keys)}")
                print(f"• Limitations:       {', '.join(p.performance_limitations)}")
            else:
                print(f"Singer profile '{args.id}' not found.")
        else:
            print("Usage: uas singer --list OR uas singer --id <id> --name <name> --low <low> --high <high>")

    elif args.command == "preview":
        pairs = []
        for item in args.notes.split(","):
            if ":" in item:
                p, b = item.split(":")
                pairs.append((p.strip(), float(b.strip())))
            else:
                pairs.append((item.strip(), 1.0))
        res = engine.generate_melody_and_audio_preview(pairs, args.output, bpm=args.bpm)
        print(f"✅ Exported MIDI preview: {res['midi_path']}")
        print(f"✅ Rendered WAV audio preview: {res['wav_path']}")
        print(f"🎵 Duration: {res['duration_seconds']}s at {res['bpm']} BPM")
        print(f"⚠️  {res['disclaimer']}")

    elif args.command == "ratio":
        text = args.text
        if args.file:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read()
        if not text:
            print("Error: Provide --text or --file")
            return
        res = engine.validate_language_ratio(text, method=args.method)
        print(f"📊 Language Ratio Report (Method: {res['method'].upper()}):")
        print(f"• Nepali : {res['nepali_percentage']}%")
        print(f"• Hindi  : {res['hindi_percentage']}%")
        print(f"• English: {res['english_percentage']}%")
        print(f"• Code-Switch Transitions: {res['code_switch_points']}")
        print(f"• Ambiguous Tokens:        {res['ambiguous_tokens_count']}")
        print(f"ℹ️  {res['explanation']}")

    elif args.command == "prosody":
        res = engine.analyze_prosody(args.line, language=args.lang)
        print("🎤 Advanced Phonetic Prosody Analysis:")
        print(f"• Line Text        : {res['text']}")
        print(f"• Spoken Syllables : {res['spoken_syllables']}")
        print(f"• Written Aksharas : {res['written_aksharas']}")
        print(f"• Schwa Deletions  : {res['schwa_deleted_count']} ({', '.join(res['schwa_deletions']) if res['schwa_deletions'] else 'None'})")
        print(f"• Friction Index   : {res['friction_index']}/100")
        print(f"• Breath Urgency   : {res['breath_urgency']}")
        if res.get("pronunciation_ambiguities"):
            print("⚠️  Pronunciation Ambiguities:")
            for amb in res["pronunciation_ambiguities"]:
                print(f"   - {amb['word']}: Classical {amb['classical_chhanda']} aksharas vs Rap {amb['spoken_rap_cadence']} syl ({amb['note']})")

    elif args.command == "rap-flow":
        text = args.text
        if args.file:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read()
        if not text:
            print("Error: Provide --text or --file")
            return
        bars = [b.strip() for b in text.strip().split("\n") if b.strip()]
        res = engine.analyze_rap_flow(bars, bpm=args.bpm, genre_key=args.genre, language=args.lang)
        print(f"🎤 Rap Flow & Cadence Audit ({res['genre']} @ {res['bpm']} BPM):")
        print(f"• Total Bars      : {res['total_bars']}")
        print(f"• Flow Grade      : {res['flow_grade']}")
        print(f"• Avg Syllables   : {res['average_syllables_per_bar']} syl/bar (Ideal: {res['genre_ideal_syllables']})")
        print(f"• Bars in Pocket  : {res['bars_in_genre_pocket']}")
        print(f"• Flow Switches   : {res['cadence_variety_count']} distinct cadence variations")
        print("\nBar-by-Bar Breakdown:")
        for b in res["bar_analyses"]:
            print(f"  Bar {b['bar_number']:02d} ({b['spoken_syllables']:02d} syl, {b['syllables_per_beat']} syl/bt): [{b['cadence_type']}] - {b['text'][:40]}...")

    elif args.command == "qc":
        text = args.text
        if args.file:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read()
        if not text:
            print("Error: Provide --text or --file")
            return
        res = engine.audit_song_quality(text, language=args.lang, bpm=args.bpm, genre_key=args.genre)
        print("🏆 Unified 11-Category Quality Control Audit:")
        print(f"• Overall Status: {res['overall_status']}")
        print(f"• Overall Score : {res['overall_score']}/100")
        print(f"• Summary       : {res['summary']}")
        print("\nCategory Breakdown:")
        for c_name, c_data in res["categories"].items():
            print(f"  [{c_data['status']:7s}] {c_name:24s}: {c_data['score']:5.1f}/100 (Weight: {c_data['weight']})")
        if res["detected_problems"]:
            print(f"\n⚠️  Detected Issues ({res['detected_problems_count']}):")
            for p in res["detected_problems"][:5]:
                print(f"  • {p}")

    elif args.command == "synonym":
        res = engine.suggest_alternative_words(args.concept, target_syllables=args.syllables, language=args.lang)
        print(f"📖 Syllable-Matched Synonyms for '{args.concept}' ({args.syllables} syllables in {args.lang}):")
        if not res:
            print("  No direct matches found.")
        for item in res:
            print(f"  • {item['word']} ({item['syllables']} syl, rime: -{item['rhyme_key']}): {item['nuance']}")

    elif args.command == "semantic-audit":
        import os
        orig = args.original
        if os.path.isfile(orig):
            with open(orig, "r", encoding="utf-8") as f:
                orig = f.read()
        rev = args.revised
        if os.path.isfile(rev):
            with open(rev, "r", encoding="utf-8") as f:
                rev = f.read()
        res = engine.audit_semantic_intent(orig, rev)
        print("🧠 Semantic Intent & Invariant Audit:")
        print(f"• Semantic Status : {res['semantic_status']}")
        print(f"• Lexical Match   : {res['lexical_surface_similarity']:.1f}%")
        print(f"• Summary         : {res['summary']}")
        if res.get("issues"):
            print("\n❌ Issues Detected:")
            for issue in res["issues"]:
                print(f"  • {issue}")
        if res.get("warnings"):
            print("\n⚠️  Warnings:")
            for warn in res["warnings"]:
                print(f"  • {warn}")
        if res.get("requires_human_review"):
            print(f"\n🔍 Human Review Required: {res.get('human_review_reason')}")

    elif args.command == "validate-package":
        import os
        candidates = []
        if args.text:
            candidates.append(args.text)
        elif args.file and os.path.isfile(args.file):
            with open(args.file, "r", encoding="utf-8") as f:
                candidates.append(f.read().strip())
        res = engine.generate_validation_package(framework=args.framework, candidates=candidates, export_format=args.format)
        print(res)


if __name__ == "__main__":
    main()
