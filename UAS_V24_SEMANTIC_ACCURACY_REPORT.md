# UAS v2.4 — SEMANTIC ACCURACY & INTENT AUDITING REPORT
## Invariant Semantic Checking, Role Inversion, Valence Shifts & Paraphrase Recognition

---

### Executive Summary

In lyrical rewriting and AI-assisted song editing, conventional Natural Language Processing (NLP) models rely heavily on lexical surface overlap (such as BLEU, ROUGE, or cosine similarity of word bags). In poetic and musical contexts, surface overlap is profoundly misleading: a single word inversion (*छैन* to *छ*) reverses the entire meaning of a song while preserving 95% surface similarity. Conversely, an inspired poetic paraphrase may share zero words with the original line yet preserve its core truth perfectly.

UAS v2.4 replaces naive surface scoring with the **Semantic Intent Invariant Engine** (`SemanticIntentAuditor`). The auditor enforces 5 deterministic invariant checks:
1. **Negation Polarity Inversion**
2. **Narrator Perspective Drift**
3. **Grammatical Subject-Object Role Inversion**
4. **Emotional Valence Shift**
5. **Core Cultural Metaphor Conservation**

When critical invariants are breached, the system sets `requires_human_review = True` with an explicit diagnostic reason.

---

## 1. The Surface Similarity Illusion in Songwriting

Consider this classic failure mode in bilingual songwriting:
- **Original**: `"म तिमीलाई कहिल्यै छोड्ने छैन"` (I will never leave you)
- **Degraded Edit**: `"म तिमीलाई सधैँ छोड्ने छु"` (I will always leave you)

Under standard NLP metrics:
- 4 out of 5 words are identical or direct synonyms.
- Surface lexical similarity: ~80%.
- Semantic reality: **Complete 180° betrayal of the lyrical message.**

In UAS v2.4, the surface metric is explicitly renamed to `lexical_surface_similarity` and accompanied by a mandatory disclaimer:
> *"Lexical surface similarity measures token overlap, not poetic truth or semantic equivalence."*

---

## 2. The 5 Semantic Invariants of `SemanticIntentAuditor`

```
+==================================================================================================+
|                                5 SEMANTIC INVARIANT CHECKS                                       |
+----+----------------------------+-------------------------------------+--------------------------+
| #  | Invariant Dimension        | Failure Example                     | Auditor Action           |
+----+----------------------------+-------------------------------------+--------------------------+
| 1  | Polarity Inversion         | "हारेको छैन" -> "हारेको छु"         | Flag POLARITY_INVERSION  |
| 2  | Perspective Drift          | "म हिँड्छु" -> "ऊ हिँड्छ"           | Flag PERSPECTIVE_DRIFT   |
| 3  | Role Inversion             | "म तिमीलाई" -> "तिमी मलाई"          | Flag ROLE_INVERSION      |
| 4  | Emotional Valence Shift    | Hope/Triumph -> Grief/Defeat        | Flag EMOTIONAL_SHIFT     |
| 5  | Core Metaphor Conservation | "सगरमाथा" replaced with "बजार"     | Flag METAPHOR_DRIFT      |
+----+----------------------------+-------------------------------------+--------------------------+
```

---

### Invariant 1: Negation Polarity Inversion
- **Detection Logic**: Scans negative particles and verb morphemes in Nepali (*छैन, हुन्न, भएन, नगर्नु, न, नहुने*) and Hindi (*नहीं, ना, मत, कभी नहीं*).
- **Rule**: If the count of negative assertions flips from even to odd (or presence flips from True to False), the line is flagged.
- **Example**:
  - Original: `"म हार्ने मान्छे होइन, अझै लड्छु म"`
  - Candidate: `"म हार्ने मान्छे हुँ, अब छोड्छु म"`
  - Audit Result: `POLARITY_INVERSION` triggered; `requires_human_review = True`.

---

### Invariant 2: Narrator Perspective Drift
- **Detection Logic**: Compares 1st person pronouns (*म, हामी, मैं, हम*), 2nd person pronouns (*तँ, तिमी, तपाईं, तू, तुम, आप*), and 3rd person pronouns (*ऊ, उनी, त्यो, वह, वो, उस*).
- **Rule**: A songwriter writing a personal confession (1st person) must not have their lyric silently converted into 3rd person narration during line smoothing.
- **Example**:
  - Original: `"मेरो मुटुभित्रको पीडा कसले बुझ्छ?"` (1st person)
  - Candidate: `"उसको मुटुभित्रको पीडा कसले बुझ्छ?"` (3rd person)
  - Audit Result: `PERSPECTIVE_DRIFT` triggered; `requires_human_review = True`.

---

### Invariant 3: Subject-Object Role Inversion
- **Detection Logic**: Analyzes directed relational pronoun pairs (*म तिमीलाई* vs *तिमी मलाई*, *मैं तुम्हें* vs *तुम मुझे*).
- **Rule**: In love songs, apologies, or diss tracks, who acts upon whom is the central emotional pivot. Reversing agent and patient reverses the relational dynamic.
- **Example**:
  - Original: `"म तिमीलाई माया गर्छु"` (I love you)
  - Candidate: `"तिमी मलाई माया गर्छौ"` (You love me)
  - Audit Result: `ROLE_INVERSION` triggered; `requires_human_review = True`.

---

### Invariant 4: Emotional Valence Shifts
- **Detection Logic**: Computes positive vs negative emotional valence scores across lexicon clusters (Hope, Victory, Light, Love vs Despair, Defeat, Darkness, Betrayal).
- **Rule**: If an edit causes an absolute valence shift greater than 1.0 (e.g. converting a victory song into defeat), an emotional warning is emitted.
- **Example**:
  - Original: `"जित्नेछु म एकदिन, संसारलाई देखाउँछु"` (Positive Valence: +1.0)
  - Candidate: `"सधैँ अँध्यारो छ, कहिल्यै बिहानी हुन्न"` (Negative Valence: -1.0)
  - Shift Delta: 2.0.
  - Audit Result: `EMOTIONAL_POLARITY_SHIFT` triggered.

---

### Invariant 5: Core Metaphor Conservation
- **Detection Logic**: Tracks symbolic cultural imagery categories (Himalayan, Urban struggle, Nocturnal contemplation, Family honor):
  - *Himalayan*: सगरमाथा, पहाड, हिउँ, भिर, खोला, उकालो, ओरालो
  - *Struggle*: पसिना, आगो, रगत, माटो, घाउ, काँडा
- **Rule**: If the original lyric grounds its meaning in specific physical metaphors, edits must not sterilize them into generic abstractions.
- **Example**:
  - Original: `"पहाडको उकालोमा पसिना बगाएँ"`
  - Candidate: `"धेरै दुःख गरेर अघि बढेँ म"`
  - Audit Result: `METAPHOR_DRIFT` flagged for lost mountain/sweat imagery.

---

## 3. Poetic Paraphrase Recognition

One of the greatest achievements of UAS v2.4 is distinguishing **destructive edits** from **inspired poetic paraphrases**.

When a songwriter or producer rewrites a line using fresh imagery, surface word overlap may drop below 20%. Rather than blindly flagging this as a failure, the auditor checks whether core invariants are preserved:
- Same narrator perspective (1st person).
- Same negation polarity (Affirmative).
- Same emotional valence (Triumphant).
- Preserved thematic anchor.

```python
# Poetic Paraphrase Case Study
original = "म कहिल्यै रोकिने छैन, अगाडि बढिरहन्छु"
candidate = "मेरा यी पाइलाहरू अब कुनै आँधीले छेक्न सक्दैन"

# Audit Metrics:
# surface_similarity: 0.12 (Only 12% token overlap)
# perspective_preserved: True
# polarity_preserved: True (Both express unyielding resolve)
# valence_preserved: True
# is_poetic_paraphrase: True
# requires_human_review: False (Safe creative evolution)
```

---

## 4. Human Review Escalation Protocol

Whenever `requires_human_review = True`, the system outputs structured diagnostic fields to guide human recording producers:

```json
{
  "requires_human_review": true,
  "human_review_reason": "CRITICAL: Subject-object role inverted: 'म तिमीलाई' -> 'तिमी मलाई'",
  "invariants_checked": {
    "polarity_preserved": true,
    "perspective_preserved": true,
    "role_preserved": false,
    "valence_preserved": true,
    "metaphor_preserved": true
  },
  "lexical_surface_similarity": 0.75,
  "is_poetic_paraphrase": false
}
```

---

## 5. Conclusion

The `SemanticIntentAuditor` transforms UAS v2.4 from a mechanical word swapper into a guardian of artistic truth. Lyricists can explore rewrites and rhymes knowing that the core emotional and grammatical pillars of their songs are deterministically guarded.
