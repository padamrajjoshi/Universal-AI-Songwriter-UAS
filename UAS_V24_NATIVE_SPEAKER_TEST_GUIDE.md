# UAS v2.4 — NATIVE SPEAKER VALIDATION TEST GUIDE
## Empirical Linguistic Testing Protocol for Nepali & Hindi Song Lyrics

---

### Executive Summary

Algorithmic linguistic metrics (such as vocabulary counts, grammatical parse trees, and syllable tallies) are indispensable automated safeguards, but they cannot replace the intuitive judgment of native speakers who have lived inside the cultural and colloquial rhythms of Nepali and Hindi.

The **Native Speaker Validation Framework** (`uas.validation.native_speaker.NativeSpeakerValidationFramework`) bridges computational songwriting with empirical human review. This guide provides the complete end-to-end protocol for creating anonymized blind review packages, recruiting native evaluator panels, scoring against 10 standardized linguistic criteria, computing inter-rater reliability, and ingesting reviews into the UAS Quality Dashboard.

---

## 1. The 10 Standardized Linguistic Criteria

Evaluators score each criterion on an integer scale from 1 (Unacceptable / Unnatural) to 10 (Masterful / Indistinguishable from High Art):

```
+==================================================================================================+
|                                10 NATIVE SPEAKER LINGUISTIC CRITERIA                             |
+----+-----------------------------+---------------------------------------------------------------+
| #  | Criterion Name              | Description & What the Reviewer Evaluates                     |
+----+-----------------------------+---------------------------------------------------------------+
| 1  | Naturalness (स्वाभाविकता)    | Does the lyric sound like organic human speech or forced AI?  |
| 2  | Grammatical Correctness     | Are subject-verb concord, tense, and gender rules respected?  |
| 3  | Idiomatic Authenticity      | Are colloquial idioms and culturally rooted phrases genuine?  |
| 4  | Register Consistency        | Does the diction remain unified (e.g. Pure Literary vs Slang)|
| 5  | Pronounceability            | Can native vocal cords sing or rap these lines without spasm? |
| 6  | Cultural Appropriateness    | Are social, cultural, and spiritual references respectful?    |
| 7  | Emotional Resonance         | Does the lyrical imagery evoke genuine human emotion?         |
| 8  | Code-Switching Smoothness   | Are Nepali–Hindi transitions seamless or jarring?             |
| 9  | Poetic Flow & Prosody       | Do rhythm, meter, and vowel sounds flow musically?            |
| 10 | Absence of Awkwardness      | Are there bizarre translated idioms or mechanical filler?     |
+----+-----------------------------+---------------------------------------------------------------+
```

---

## 2. Blind Review Protocol

To prevent confirmation bias or prejudice against AI-generated material:
1. **Double-Blind Anonymization**: The song title, author credits, and system prompts are stripped. The lyric package is labeled only with a unique hash (e.g., `SONG-ANON-7F89B2`).
2. **Control Anchors**: Each evaluation batch includes:
   - 1 known human-authored classic (Control Positive).
   - 1 intentionally degraded machine translation (Control Negative).
   - 1 or more UAS candidate songs.
3. **Panel Composition**: Each evaluation panel must consist of at least **3 to 5 independent native speakers**:
   - 1 Literary Scholar / Native Language Teacher
   - 1 Professional Lyricist or Singer
   - 1 Modern Hip-Hop / Pop Consumer
   - 2 General Native Listeners

---

## 3. Review Package Generation (Python API)

```python
from uas.validation.native_speaker import NativeSpeakerValidationFramework

# Initialize framework
framework = NativeSpeakerValidationFramework()

# Create anonymized review package
lyrics = """
[स्थायी]
कालो रातमा बलेको त्यो दियो म हुँ
आँधीसँग जुधेर ननिभेको दियो म हुँ
चाहे लाख ज़माना रूठे साथ न छूटेगा
अपने ही हाथों से अपना मुक़द्दर लिखेगा
"""

package = framework.create_evaluation_package(
    song_id="UAS-24-BOOMBAP-01",
    lyrics=lyrics,
    target_languages=["nepali", "hindi"],
    context="92 BPM Underground Boom Bap - Struggle & Ambition"
)

# Export evaluation pack for distribution
print("Package Hash:", package["package_id"])
print("Anonymized Lyrics:\n", package["anonymized_lyrics"])
```

---

## 4. Standardized JSON Review Schema

Reviewers can submit their feedback via standardized JSON files:

```json
{
  "submission_id": "SUB-NP-001",
  "package_id": "UAS-24-BOOMBAP-01",
  "reviewer_id": "REV-KTM-04",
  "reviewer_profile": {
    "native_language": "nepali",
    "secondary_languages": ["hindi", "english"],
    "background": "Professional Songwriter & Audio Producer",
    "years_experience": 12
  },
  "ratings": {
    "naturalness": 9,
    "grammatical_correctness": 10,
    "idiomatic_authenticity": 9,
    "register_consistency": 8,
    "pronounceability": 9,
    "cultural_appropriateness": 10,
    "emotional_resonance": 9,
    "code_switching_smoothness": 9,
    "poetic_flow": 9,
    "absence_of_awkwardness": 9
  },
  "overall_score": 9.1,
  "verdict": "ACCEPT_STUDIO_READY",
  "line_specific_notes": [
    {
      "line_number": 3,
      "text": "चाहे लाख ज़माना रूठे साथ न छूटेगा",
      "critique": "Authentic classic Hindi expression. Fits cleanly into the Nepali verse cadence."
    }
  ],
  "general_feedback": "Extremely authentic street cadence. Does not feel machine generated."
}
```

---

## 5. Standardized CSV Review Template

For field surveys and large reviewer cohorts, UAS exports a standard CSV template:

```csv
package_id,reviewer_id,native_lang,naturalness,grammar,idiom,register,pronounce,culture,emotion,code_switch,poetic_flow,no_awkward,verdict,notes
UAS-24-BOOMBAP-01,REV-01,nepali,9,10,9,8,9,10,9,9,9,9,ACCEPT,"Solid flow and authentic cadence"
UAS-24-BOOMBAP-01,REV-02,nepali,8,9,8,8,9,10,8,8,9,8,ACCEPT,"Good internal rhymes"
UAS-24-BOOMBAP-01,REV-03,hindi,9,10,9,9,10,10,9,9,9,9,ACCEPT,"Hindi punchlines hit hard"
```

---

## 6. Review Ingestion & Inter-Rater Reliability

Once reviews are collected, the framework ingests the data, computes the consensus score, and calculates inter-rater reliability:

```python
# Ingest submitted reviews
framework.ingest_review("review_rev01.json")
framework.ingest_review("review_rev02.json")
framework.ingest_review("review_rev03.json")

# Generate aggregate linguistic report
report = framework.generate_consensus_report("UAS-24-BOOMBAP-01")

print("Status:", report["status"]) # PASS, CONDITIONAL, or PENDING
print("Consensus Score:", report["mean_score"])
print("Inter-Rater Agreement (Alpha):", report["inter_rater_agreement"])
print("Actionable Revisions:", report["flagged_lines"])
```

---

## 7. Status Protocol

Until at least 3 verified native speaker reviews are ingested and validated, the system maintains the honest status:
`STATUS: PENDING EXTERNAL HUMAN VALIDATION`

This guarantees that unverified lyrics are never falsely advertised as human-validated.
