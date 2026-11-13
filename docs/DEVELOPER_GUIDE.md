# Universal AI Songwriter (UAS) v2.0 — Developer & Architecture Guide

Guide for software engineers extending the UAS engine, adding new language/raga modules, creating custom production chains, and integrating via APIs or MCP.

---

## 1. Project Directory Structure

```
uas/
├── core/            # Enums, Dataclasses, Engine Facade
├── languages/       # Base class + Nepali, Hindi, English, Bilingual modules
├── intelligence/    # Syllables, Rhymes, Pronunciation, Poetics, Rhythm
├── workflow/        # Concept, Structure, Mukhada, Antara, Bridge, Vocal, Improvement, Translation
├── music/           # v2.0 Music Theory, Ragas, Scales, Chords, Tempo, Taals, Arrangement
├── vocal/           # v2.0 Registers, Resonance, Breathing, Dynamics, Ornaments, Range Analysis
├── composition/     # v2.0 Word-Level Melody, Duration, Vowel Stretching, Notation
├── production/      # v2.0 Instrumentation, Tracking, 8-Step Mixing Chain, 30-Point Sheet, Prompts
├── audio/           # v2.0 Pure-Python SMF Type 0 MIDI Generator, Audio Interfaces
├── quality/         # 100-point transparent Quality Evaluator
├── export/          # Suno/Udio formatter, Studio cheat sheet, JSON/Markdown
├── modes/           # Registry executing the 16 Creative Modes + 10 Interactive Workflows
├── cli/             # Command-line interface launcher and subcommands
└── plugins/         # Antigravity manifest, MCP server, OpenAPI 3.1.0 schema
```

---

## 2. Core Python Architecture & Engine Facade

The central coordinator is `SongwritingEngine` located in `uas/core/engine.py`. It delegates tasks across dedicated domain engines:

```python
from uas.core.engine import SongwritingEngine
from uas.core.enums import LanguageMode, Genre, VocalArrangementType

engine = SongwritingEngine()

# 1. Recommend Genres with Reasoning & Clash Detection
genre_rec = engine.recommend_genres(
    concept="A farewell at the mountain train station",
    emotion="Heartbroken and wistful",
    language="nepali"
)
print("Primary Genre:", genre_rec.primary_genre.name)
print("Clash Warnings:", genre_rec.incompatible_genres)

# 2. Score Word-Level Melody & Durations
table_md = engine.map_melody_line("तिम्रो मायाले मलाई ब्युँझायो", bpm=85)
print(table_md)

# 3. Generate Complete 30-Point Music Direction Report
report = engine.generate_music_direction_sheet(
    idea="Winter rain by the fireside",
    language_mode=LanguageMode.NEPALI,
    genre_name="Adhunik Nepali",
    singer_voice="Tenor"
)
print(report)

# 4. Export Pure-Python MIDI (Standard MIDI File Type 0)
midi_path = engine.export_chord_midi(
    chord_names=["C", "Am", "F", "G"],
    output_path="test_chords.mid",
    bpm=85
)
print(f"Generated MIDI file: {midi_path}")

# 5. Execute an Interactive Mode (Mode A through Mode J)
workflow_result = engine.execute_interactive_workflow(
    mode="A",
    user_input="A bittersweet reunion in Kathmandu",
    language="nepali"
)
print(workflow_result["lyrics"])
```

---

## 3. Extending Music Modules

### 3.1 Adding a New Classical Raga
Ragas are defined in `uas/music/scales.py` within `ScaleEngine._init_ragas()`:
```python
self.ragas["marwa"] = IndianRaga(
    name="Marwa",
    thaat="Marwa",
    aroha="N' r G M' D N S'",
    avaroha="S' N D M' G r S",
    pakad="D M' G r, N' r S",
    vadi="Dha",
    samvadi="Ga",
    time_of_day="Sunset / Dusk",
    mood="Eerie, contemplative, sunset unease, ascetic longing",
    omitted_swaras=["Pa"],
    swara_details={
        "Sa": "Shuddha (tonic, used sparingly)",
        "Re": "Komal",
        "Ga": "Shuddha",
        "Ma": "Tivra (M')",
        "Pa": "Varjit (Omitted)",
        "Dha": "Shuddha",
        "Ni": "Shuddha"
    }
)
```

### 3.2 Adding a New Vocal Ornament
Ornaments are registered in `uas/vocal/ornamentation.py` within `OrnamentationEngine._init_ornaments()`:
```python
self.ornaments["kaku"] = VocalOrnament(
    name="Kaku",
    tradition="Hindustani Classical / Natyashastra",
    execution="Modulation of vocal tone and inflection to convey grief, fear, or astonishment",
    difficulty="Advanced",
    acoustic_effect="Subtle variation in vocal timbre, breath density, and throat acoustic resonance",
    best_genres=["Ghazal", "Hindustani Semi-Classical", "Cinematic Ballad"]
)
```

---

## 4. Universal Notation & Symbol Intelligence (v2.1)

### 4.1 Registering Custom Symbols in `UnifiedSymbolDictionary`
To register custom symbols or extend existing profiles:
```python
from uas.notation.dictionary import UnifiedSymbolDictionary
from uas.notation.models import NotationSymbolDef, NotationSystem

dictionary = UnifiedSymbolDictionary()

# Register a custom vocal ornament or microtonal marker
custom_def = NotationSymbolDef(
    symbol="^~",
    name="Fast Vibrato Scoop",
    system=NotationSystem.VOCAL_PERFORMANCE,
    musical_meaning="A rapid upward scoop ending in immediate tight vibrato",
    pitch_impact="+1 semitone inflection",
    duration_impact="Consumes 15% of note head duration",
    performance_impact="Glottal release into mixed voice",
    rendering_rule="Render as small superscript above note syllable",
    example="माया [^~]मा",
)
dictionary.register(custom_def)

# Lookup with optional context disambiguation
matches = dictionary.lookup("^~", system=NotationSystem.VOCAL_PERFORMANCE)
```

### 4.2 Lyric-to-Notation Conversion & Alignment
Convert between Sargam, Western pitch notation, and MIDI note numbers:
```python
from uas.notation.converter import NotationConverter

converter = NotationConverter()

# Convert Sargam string in tonic D to Western pitches
western_notes = converter.sargam_to_western("S R G M P D N S'", tonic="D")
# Result: ['D4', 'E4', 'F#4', 'G4', 'A4', 'B4', 'C#5', 'D5']

# Word-level note alignment
aligned = converter.align_lyrics_and_notes(
    lyrics="तिम्रो माया साह्रै मिठो",
    notes=["S", "R", "G", "M"]
)
for pair in aligned:
    print(f"{pair['syllable']} -> {pair['note']}")
```

### 4.3 Generating Complete Score Packages & MusicXML
Use `ScoreOrchestrator` to generate all 8 score sheets and valid MusicXML:
```python
from uas.notation.score import ScoreOrchestrator

orchestrator = ScoreOrchestrator()
package = orchestrator.create_score_package(
    title="Pahaad Ko Bato",
    lyrics="पहाडको बाटो घुम्ती मिठो",
    notes=["S", "R", "G", "P", "D", "S'"],
    taal="Keharwa",
    tonic="C",
    bpm=85,
    musicxml_path="scores/pahaad.musicxml"
)

# Access individual sheets
devanagari_sargam = package["devanagari_sargam"]
western_staff = package["western_staff"]
taal_grid = package["taal_rhythm_grid"]
vocal_sheet = package["vocal_performance"]
```

---

## 5. Audio, MIDI & Pure-Python Synthesis (v2.1)

### 5.1 Multi-Track SMF Format 1 MIDI Generation
`uas/audio/midi.py` generates multi-track Standard MIDI Files with embedded Lyric Meta-Events (`0x05`):
- **Track 0**: Tempo map and time signature.
- **Track 1**: Vocal Melody with lyric syllables aligned to Note-On events.
- **Track 2**: Polyphonic Chord Progressions (Acoustic Guitar / Piano).
- **Track 3**: Bass Root Line.

### 5.2 Pure-Python 16-Bit 44.1kHz PCM Audio Synthesis
`uas/audio/synth.py` provides `PurePythonAudioSynth`:
- Generates 16-bit 44.1kHz mono WAV files using standard library `wave` and `struct`.
- Computes acoustic harmonic envelopes (Fundamental + 2nd & 3rd harmonics) with attack, decay, sustain, and release (ADSR).
- Generates chord arpeggiations and root notes without requiring NumPy, SciPy, or external C-extensions.

```python
from uas.audio.synth import PurePythonAudioSynth

synth = PurePythonAudioSynth()
wav_path = synth.synthesize_melody_wav(
    notes=["C4", "D4", "E4", "G4"],
    durations=[0.5, 0.5, 1.0, 1.0],
    output_path="melody_preview.wav",
    bpm=90
)
```

---

## 6. Singer Profiles & Vocal Safety (v2.1)

### 6.1 Managing Persistent Singer Voice Profiles
`uas/vocal/singer_profile.py` persists detailed vocal profiles in JSON format:
```python
from uas.vocal.singer_profile import SingerProfileManager, SingerVoiceProfile

manager = SingerProfileManager()
profile = SingerVoiceProfile(
    name="Aarav Sharma",
    lowest_note="A2",
    highest_note="G4",
    tessitura_min="C3",
    tessitura_max="E4",
    preferred_keys=["C", "D", "G"],
    registers={"chest": "A2-D4", "mix": "D4-F#4", "head": "G4-B4"},
    genre_preferences=["Sugam Sangeet", "Ghazal", "Bollywood Romantic"],
    limitations=["Avoid belting above F#4 for more than 4 consecutive beats"]
)
manager.save_profile(profile)
```

### 6.2 Vocal Safety Analysis
`uas/vocal/safety.py` audits melody lines for fatigue and physiological hazards:
```python
from uas.vocal.safety import VocalSafetyAnalyzer

analyzer = VocalSafetyAnalyzer()
safety_report = analyzer.check_safety(
    notes=["C4", "E4", "G4", "C5", "C5", "C5", "C5"],
    durations=[0.5, 0.5, 1.0, 2.0, 2.0, 2.0, 2.0],
    singer_profile=profile
)
print("Violations:", safety_report["violations"])
print("Warnings:", safety_report["warnings"])
print("Safer Alternatives:", safety_report["alternatives"])
print("Disclaimer:", safety_report["medical_disclaimer"])
```

---

## 7. Language Intelligence, Rap Flow & Quality Control (v2.2)

### 7.1 Multi-Criteria Language Ratio Validation
```python
from uas.languages.ratio import LanguageRatioValidator, RatioMethod

validator = LanguageRatioValidator(primary_preference="nepali")
res = validator.validate_ratio(lyrics_text, method=RatioMethod.LINE)
print("Nepali %:", res["nepali_percentage"])
print("Hindi % :", res["hindi_percentage"])
print("Method  :", res["explanation"])
```

### 7.2 Advanced Prosody & Spoken Schwa Deletion
```python
from uas.intelligence.prosody import AdvancedProsodyEngine

prosody = AdvancedProsodyEngine()
analysis = prosody.analyze_line_prosody("खाली पेट, चिसो भुइँ, कोठाभित्र निसासिएको धुवाँ", language="nepali")
print("Written Aksharas :", analysis["written_aksharas"])
print("Spoken Syllables :", analysis["spoken_syllables"])
print("Friction Index   :", analysis["friction_index"])
```

### 7.3 Rap Flow & Multisyllabic Rhyme Analysis
```python
from uas.rap import RapFlowAnalyzer, MultisyllabicRapRhymeEngine

flow_analyzer = RapFlowAnalyzer()
flow_report = flow_analyzer.analyze_verse_flow(bars, bpm=92, genre_key="boom_bap")
print("Flow Grade     :", flow_report["flow_grade"])
print("Bars in Pocket :", flow_report["bars_in_genre_pocket"])

rhyme_engine = MultisyllabicRapRhymeEngine()
rhyme_report = rhyme_engine.analyze_rap_rhymes(bars)
print("Multisyllabic Chains:", rhyme_report["multisyllabic_chains_count"])
```

### 7.4 3-Tier Meaning Preservation Editing
```python
from uas.workflow.meaning import MeaningPreservationEngine, EditingLevel

meaning_engine = MeaningPreservationEngine()
result = meaning_engine.process_lyrics(lyrics, level=EditingLevel.PROFESSIONAL_REFINEMENT)
print("Improved Lyrics :", result["improved_lyrics"])
print("Semantic Retention:", result["semantic_similarity_score"])
```

### 7.5 Unified 11-Category Quality Control Audit
```python
from uas.quality.qc_engine import UnifiedQualityControlEngine

qc_engine = UnifiedQualityControlEngine()
audit = qc_engine.audit_song(lyrics, language="nepali", bpm=92)
print("Overall Status :", audit["overall_status"])
print("Overall Score  :", audit["overall_score"])
for cat, data in audit["categories"].items():
    print(f"[{data['status']}] {cat}: {data['score']}/100")
```

---

## 8. Testing & Continuous Integration

Run the comprehensive test suite:
```bash
python3 -m unittest discover -s tests -v
```

All 114 test cases execute in ~0.08 seconds with zero external dependencies.
