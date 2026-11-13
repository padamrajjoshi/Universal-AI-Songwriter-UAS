# UAS v2.4 — REAL BEAT & VOCALIST VALIDATION TEST GUIDE
## In-Studio Production, Multi-Take Tracking & Beat-Grid Alignment Protocol

---

### Executive Summary

A song lyric written on a page or scored in MIDI remains purely theoretical until performed over a real instrument beat by a real human vocalist into a recording microphone. The physical mouth dynamics of singing, micro-rhythmic pocket delivery in rap, breath intake realities, and harmonic interaction with beat stems cannot be validated by algorithms alone.

The **Real Beat & Vocalist Validation Framework** (`uas.validation.real_beat.RealBeatValidationFramework`) provides professional recording studios, music producers, and vocal coaches with a structured protocol to validate UAS lyrics inside actual Digital Audio Workstations (DAWs).

---

## 1. Real Beat Ingestion & DAW Session Setup

Before vocal tracking begins, the production beat must be cataloged and aligned to the DAW grid:

```
+==================================================================================================+
|                                    BEAT METADATA INGESTION SCHEMA                                |
+-----------------------+------------------------+-------------------------------------------------+
| Parameter             | Standard Production    | Recommended Studio Requirement                  |
+-----------------------+------------------------+-------------------------------------------------+
| Audio File Format     | WAV or AIFF (Uncompressed)| 24-bit PCM, 44.1 kHz or 48.0 kHz                |
| Exact Tempo (BPM)     | Fixed or Variable Map  | Set down to 0.01 BPM (e.g. 92.00 BPM)           |
| Musical Key & Scale   | Western Root + Scale   | e.g. C Minor, F# Major                          |
| Time Signature        | Meter division         | 4/4 (standard hip-hop / pop)                    |
| Grid Transient Offset | Milliseconds / Samples | Exact sample offset to Bar 1 Beat 1 transient   |
| Stems Available       | Multitrack vs 2-Track  | Drums, Bass, Melodic Lead, FX stems             |
+-----------------------+------------------------+-------------------------------------------------+
```

### Supported DAWs:
- Apple Logic Pro
- Avid Pro Tools
- Ableton Live
- Image-Line FL Studio
- Cockos Reaper
- Steinberg Cubase

---

## 2. Vocalist Tracking & Performance Protocol

### Vocalist Profile Ingestion
The framework records the biological and stylistic capabilities of the performing artist:
- **Vocal Range**: Lowest comfortable note to highest chest/head note (e.g., $A_2$ to $C_5$).
- **Tessitura**: Zone of maximum vocal comfort and power.
- **Delivery Mode**: Melodic Singing, Melodic Rap, Percussive Boom Bap Rap, or Classical Alaap.

### Multi-Take Tracking Protocol
Producers track at least 3 distinct takes per section:
1. **Take 1 (Guide Take)**: Pitch, phrasing, and text familiarity.
2. **Take 2 (Pocket Take)**: Focused micro-rhythmic timing against the drum transients.
3. **Take 3 (Energy & Timbre Take)**: Maximum vocal expression, projection, and attitude.
4. **Take 4 (Ad-Libs & Doubles)**: Punch-ins, backing harmonies, and spontaneous vocal textures.

---

## 3. Producer & Engineer Evaluation Matrix

In-studio evaluators rate each take across 6 critical performance dimensions:

```
+==================================================================================================+
|                                  STUDIO PERFORMANCE METRICS (1-10)                               |
+----+-----------------------------+---------------------------------------------------------------+
| #  | Performance Dimension       | Studio Focus & Audio Check                                    |
+----+-----------------------------+---------------------------------------------------------------+
| 1  | Pocket Alignment            | Did the syllables lock into the kick/snare swing naturally?   |
| 2  | Phonetic Intelligibility    | Are consonants clear in the mix without muddying the beat?    |
| 3  | Breath Management           | Did the vocalist run out of air or gasp audibly off-beat?     |
| 4  | Syllable Cramming           | Were any syllables rushed, swallowed, or awkwardly clipped?   |
| 5  | Sibilance & Plosives        | High-frequency harshness on 'स'/'श' or popping on 'प'/'फ'?    |
| 6  | Hook Stickiness & Energy    | Does the hook cut through the mix and demand replay?          |
+----+-----------------------------+---------------------------------------------------------------+
```

---

## 4. Standardized JSON Studio Take Schema

Studio engineers record take sessions in standardized JSON format:

```json
{
  "session_id": "SES-KTM-2026-04",
  "song_id": "UAS-24-BOOMBAP-01",
  "daw": "Logic Pro 11",
  "beat_file": "beat_92bpm_cminor_stems.wav",
  "beat_metadata": {
    "bpm": 92.0,
    "key": "C Minor",
    "time_signature": "4/4",
    "grid_offset_ms": 12.5
  },
  "vocalist": {
    "name": "Anil S. (Vocalist / MC)",
    "range": "F2 - G4",
    "native_language": "nepali"
  },
  "takes": [
    {
      "take_number": 1,
      "section": "Verse 1",
      "pocket_alignment": 8,
      "phonetic_clarity": 9,
      "breath_ease": 8,
      "syllable_cramming_score": 9,
      "sibilance_control": 8,
      "stumble_points": [],
      "engineer_notes": "Slight rush on Bar 7. Cleaned up on take 2."
    },
    {
      "take_number": 2,
      "section": "Verse 1",
      "pocket_alignment": 10,
      "phonetic_clarity": 9,
      "breath_ease": 9,
      "syllable_cramming_score": 10,
      "sibilance_control": 9,
      "stumble_points": [],
      "engineer_notes": "Perfect pocket. All internal rhymes locked to 16th swing."
    }
  ],
  "overall_studio_verdict": "APPROVED_FOR_MIX",
  "producer_feedback": "The Nepali-to-Hindi switch in the hook hits with massive power when doubled."
}
```

---

## 5. Standardized CSV Take Tracking Sheet

Printable tracking sheet for the control room console:

```csv
session_id,song_id,take_no,section,pocket,clarity,breath,cramming,sibilance,verdict,notes
SES-04,UAS-24-01,1,Verse 1,8,9,8,9,8,KEEP,"Good guide take"
SES-04,UAS-24-01,2,Verse 1,10,9,9,10,9,MASTER,"Incredible pocket, locked to grid"
SES-04,UAS-24-01,3,Hook,9,10,9,9,8,MASTER,"Punchy Hindi delivery, wide stereo double"
```

---

## 6. Framework Ingestion & Status Protocol

```python
from uas.validation.real_beat import RealBeatValidationFramework

framework = RealBeatValidationFramework()

# Ingest studio session data
framework.ingest_session("studio_session_04.json")

# Generate studio production verdict
summary = framework.evaluate_song_recordability("UAS-24-BOOMBAP-01")

print("Recordability Verdict:", summary["verdict"]) # APPROVED_FOR_MIX or REVISE_CADENCE
print("Average Pocket Score:", summary["average_pocket_score"])
print("Phonetic Hazards Identified:", summary["phonetic_hazards"])
```

### Strict Status Boundary:
Until verified audio files, stem session logs, and producer sign-offs are ingested, the system reports:
`STATUS: PENDING REAL AUDIO & VOCALIST VALIDATION`
