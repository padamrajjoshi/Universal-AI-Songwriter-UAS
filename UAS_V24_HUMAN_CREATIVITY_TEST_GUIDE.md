# UAS v2.4 — HUMAN CREATIVITY EVALUATION TEST GUIDE
## Multi-Cohort Artistic Review, Creative Dimensions & Algorithmic Divergence Protocol

---

### Executive Summary

Technical correctness in meter, rhyme, and grammar is a baseline requirement; it is not art. A lyric can be mathematically flawless yet emotionally hollow, repetitive, or uninspiring. True songwriting excellence involves metaphorical depth, rhythmic surprise, emotional vulnerability, and cultural resonance.

The **Human Creativity Evaluation Framework** (`uas.validation.human_creativity.HumanCreativityEvaluationFramework`) assesses the genuine artistic merit of UAS lyrics by recruiting panels across **4 distinct creative cohorts** and evaluating songs across **12 artistic dimensions**. Crucially, it quantifies the **Algorithmic Divergence Delta**—the gap between what AI scoring algorithms predict and what human artists actually experience.

---

## 1. The 4 Diverse Evaluator Cohorts

Artistic value looks different depending on the listener's perspective. Evaluating a hip-hop track through a single demographic produces skewed data. UAS v2.4 mandates balanced panels across 4 distinct cohorts:

```
+==================================================================================================+
|                                    THE 4 CREATIVE EVALUATOR COHORTS                              |
+----+-----------------------------+-------------------------------+-------------------------------+
| #  | Cohort Identity             | Background / Experience       | Primary Evaluation Focus      |
+----+-----------------------------+-------------------------------+-------------------------------+
| 1  | Literary Poets & Lyricists  | Published poets, ghazal writers| Metaphor freshness, symbolism,|
|    |                             | senior songwriters            | philosophical & emotional depth|
+----+-----------------------------+-------------------------------+-------------------------------+
| 2  | Rap MCs & Battle Rappers    | Underground & battle rappers, | Cadence pocket, rhyme density,|
|    |                             | hip-hop vocalists             | punchlines, street authenticity|
+----+-----------------------------+-------------------------------+-------------------------------+
| 3  | Commercial Music Producers  | A&Rs, studio engineers,       | Hook stickiness, radio appeal,|
|    |                             | hit producers                 | song structure, earworm factor|
+----+-----------------------------+-------------------------------+-------------------------------+
| 4  | General Native Listeners    | Avid music fans, everyday     | Raw emotional impact, relatable|
|    |                             | streaming listeners           | themes, replay value          |
+----+-----------------------------+-------------------------------+-------------------------------+
```

---

## 2. The 12 Core Artistic Dimensions

Evaluators score each dimension from 1 (Derivative / Sterile) to 10 (Visionary / Masterwork):

```
+==================================================================================================+
|                                    12 ARTISTIC DIMENSIONS (1-10)                                 |
+----+-----------------------------+---------------------------------------------------------------+
| #  | Artistic Dimension          | What is Being Measured                                        |
+----+-----------------------------+---------------------------------------------------------------+
| 1  | Originality & Novelty       | Are the concepts, themes, and expressions genuinely fresh?    |
| 2  | Emotional Impact            | Does the lyric evoke chills, excitement, sorrow, or triumph?  |
| 3  | Memorability (Earworm)      | Can lines or melodies be recalled easily after one read?      |
| 4  | Metaphor Freshness          | Avoids worn-out clichés in favor of unexpected imagery?       |
| 5  | Narrative Cohesion          | Does the song tell a focused, compelling story from A to Z?   |
| 6  | Voice Uniqueness            | Does it sound like a distinct human artist with personality?  |
| 7  | Cadence & Pocket Balance    | Dynamic contrast between fast phrases, syncopations, & rests? |
| 8  | Punchline & Double Meaning  | Do witty lines reward multiple listenings?                    |
| 9  | Hook Stickiness             | Is the chorus unforgettable and anthemic?                     |
| 10 | Code-Switch Naturalness     | Does bilingual mixing feel culturally organic and effortless? |
| 11 | Avoidance of Cliché         | Rejection of lazy pop tropes (*दिल/मिल*, *सपना/अपना*)?       |
| 12 | Overall Artistic Value      | Masterwork score representing complete creative achievement.  |
+----+-----------------------------+---------------------------------------------------------------+
```

---

## 3. Algorithmic Divergence Delta ($\Delta_{algo}$)

A central innovation of UAS v2.4 is measuring how far human artistic consensus diverges from the system's internal automated Quality Control (QC) score:

$$\Delta_{algo} = \text{Human Artistic Score} - \text{Algorithmic QC Score}$$

- **Positive Divergence ($\Delta > +1.5$)**: The song has subtle artistic magic, subtext, or emotional nuance that the algorithm failed to appreciate.
- **Balanced Agreement ($-1.0 \le \Delta \le +1.0$)**: The algorithm accurately predicted human artistic reception.
- **Negative Divergence ($\Delta < -1.5$)**: The song passed all algorithmic math checks, but human listeners found it boring, sterile, or soulless.

This metric is permanently tracked to guide future algorithmic refinement.

---

## 4. Standardized JSON Creativity Review Schema

```json
{
  "evaluation_id": "CRIT-2026-08",
  "song_id": "UAS-24-BOOMBAP-01",
  "reviewer_id": "REV-MC-POET-02",
  "cohort": "RAP_MC",
  "scores": {
    "originality": 8.5,
    "emotional_impact": 9.0,
    "memorability": 9.0,
    "metaphor_freshness": 8.0,
    "narrative_cohesion": 9.5,
    "voice_uniqueness": 8.5,
    "cadence_pocket": 9.5,
    "punchline_impact": 9.0,
    "hook_stickiness": 9.5,
    "code_switch_naturalness": 9.0,
    "avoidance_of_cliche": 8.5,
    "overall_artistic_value": 9.0
  },
  "algorithmic_qc_predicted_score": 8.8,
  "algorithmic_divergence_delta": 0.2,
  "cohort_qualitative_critique": "The second verse has a stunning multisyllabic rhyme chain in Nepali that transitions seamlessly into a brutal Hindi punchline. Highly performable.",
  "standout_line": "कालो रातमा बलेको त्यो दियो म हुँ, आँधीसँग जुधेर ननिभेको दियो म हुँ"
}
```

---

## 5. Standardized CSV Creativity Review Template

```csv
evaluation_id,song_id,reviewer_id,cohort,originality,emotion,memorability,metaphor,narrative,voice,cadence,punchline,hook,codeswitch,anti_cliche,artistic_value,standout_line
CRIT-01,UAS-24-01,REV-01,POET,9,9,8,9,10,9,8,8,9,9,9,9.0,"कालो रातमा बलेको त्यो दियो म हुँ"
CRIT-02,UAS-24-01,REV-02,RAP_MC,8,9,9,8,9,9,10,9,9,9,9,9.0,"चाहे लाख ज़माना रूठे साथ न छूटेगा"
CRIT-03,UAS-24-01,REV-03,PRODUCER,9,8,10,8,9,9,9,9,10,9,8,9.1,"हुक धेरै क्याची छ"
CRIT-04,UAS-24-01,REV-04,LISTENER,9,10,9,8,9,9,9,8,9,9,9,9.0,"मन छुने शब्दहरू"
```

---

## 6. Python API & Ingestion Workflow

```python
from uas.validation.human_creativity import HumanCreativityEvaluationFramework

framework = HumanCreativityEvaluationFramework()

# Ingest reviews across all 4 cohorts
framework.ingest_evaluation("crit_poet_01.json")
framework.ingest_evaluation("crit_mc_02.json")
framework.ingest_evaluation("crit_prod_03.json")
framework.ingest_evaluation("crit_listener_04.json")

# Generate multi-cohort creativity report
report = framework.generate_creativity_report("UAS-24-BOOMBAP-01")

print("Overall Artistic Consensus:", report["consensus_artistic_score"])
print("Cohort Breakdown:", report["cohort_scores"])
print("Algorithmic Divergence Delta:", report["average_divergence_delta"])
print("Standout Lyrical Highlights:", report["top_standout_lines"])
```

### Strict Status Boundary:
Until balanced multi-cohort human reviews are ingested, the system reports:
`STATUS: PENDING HUMAN CREATIVITY VALIDATION`
