# Universal AI Songwriter (UAS) v2.1 — Bhatkhande Music Notation Guide

## 1. Introduction
Pandit Vishnu Narayan Bhatkhande (1860–1936) revolutionized North Indian classical music pedagogy by creating a standardized, scientifically consistent notation system for Hindustani music. UAS v2.1 implements a complete parser, renderer, and validator for Bhatkhande notation in both Devanagari and Roman scripts.

---

## 2. Swara Representation

In Hindustani classical music, the 12 semitones of an octave are grouped into:
- **2 Achala (Immovable) Swaras**: **Shadja (Sa)** and **Pancham (Pa)**. They have no altered forms.
- **4 Komal (Flat) Swaras**: **Rishabh (Re)**, **Gandhar (Ga)**, **Dhaivat (Dha)**, and **Nishad (Ni)**.
- **1 Tivra (Sharp) Swara**: **Madhyam (Ma)**.

### 2.1 Notation Orthography
- **Shuddha Swaras**: Written as plain characters (`सा, रे, ग, म, प, ध, नि` or `S, R, G, M, P, D, N`).
- **Komal Swaras**: Marked with a **horizontal underline directly beneath the swara** (`रे॒, ग॒, ध॒, नि॒` or `<u>R</u>, <u>G</u>, <u>D</u>, <u>N</u>` / `r, g, d, n`).
- **Tivra Madhyam**: Marked with a **vertical stroke directly above Madhyam** (`म॑` or `M'`).

---

## 3. Saptak (Octave) Designations

The human vocal and instrumental range is divided into three primary octaves (Saptaks):

| Saptak Name | Musical Range | Bhatkhande Notation Rule | Devanagari Example | Roman Example |
|---|---|---|---|---|
| **Mandra Saptak (मन्द्र)** | Lower Octave | Place a dot directly beneath the swara. | `प्̣, ध̣॒, नि̣॒` | `.P, .d, .n` |
| **Madhya Saptak (मध्य)** | Middle Octave | Written plain without dots. | `सा, रे, ग, म, प` | `S, R, G, M, P` |
| **Taar Saptak (तार)** | Upper Octave | Place a dot directly above the swara. | `सा॑, रे॑, ग॑` | `S', R', G'` |
| **Ati-Taar Saptak (अतितार)** | Highest Octave | Two dots directly above the swara. | `सा̈, रे̈` | `S'', R''` |

---

## 4. Matra (Duration) and Rhythmic Subdivision

In Bhatkhande notation:
1. **Single Matra (1 Beat)**: A single swara occupies one rhythmic space (e.g. `सा`).
2. **Subdivided Matra (Half Beat / Quarter Beat)**: Multiple swaras occurring within a single beat are grouped together under a curved arch or enclosed within parentheses (e.g. `⌒(रे ग)` = 1/2 beat each; `⌒(सा रे ग म)` = 1/4 beat each).
3. **Avagraha (मात्रा विस्तार - `ऽ` or `-`)**: When a swara is sustained across subsequent beats, the extension is denoted by the Devanagari Avagraha character `ऽ` or an em-dash `-` (e.g. `सा ऽ ऽ ऽ` = Sa held for 4 complete beats).

---

## 5. Taal Cycle & Vibhag Divisions

A composition (Bandish) is organized into metric cycles (Avartans) divided into bars (Vibhags):

| Rhythmic Element | Bhatkhande Symbol | Meaning | Example Location in Keharwa (8 Beats) |
|---|:---:|---|---|
| **Vibhag Line** | `\|` | Vertical bar line separating metric divisions. | Between beat 4 and beat 5 (`4 \| 5`) |
| **Sam (सम)** | `X` | The primary downbeat of the Taal cycle (Beat 1). | Directly under Beat 1 (`धा` / `X`) |
| **Tali (ताली)** | `2, 3, 4` | Accented hand-claps marking secondary vibhag entries. | Marked with clap index digit beneath beat. |
| **Khali (खाली)** | `0` | The unaccented wave of the hand marking the metric turning point. | Directly under Beat 5 in Keharwa (`0`) |

---

## 6. Complete Score Layout Example

### Sthayi (मुखडा) in Raga Yaman (Keharwa Taal — 8 Beats, Key of C)

```text
ताल: कहरवा (८ मात्रा: ४ + ४) | राग: यमन | थाट: कल्याण | वादी: ग, संवादी: नि
========================================================================================
मात्रा   : |  १      २      ३      ४      |  ५      ६      ७      ८      |
चिह्न    : |  X                            |  ०                            |
ठेका     : | धा     गे     ना     ती     | ना     के     धीं    ना     |
----------------------------------------------------------------------------------------
स्वर (Dev): |  नि̣     रे     ग      म॑     |  प      ध      नि     सा॑     |
स्वर (Rom): | .N      R      G      M'     |  P      D      N      S'     |
बोल     : |  ति     म्रो   मा     या     |  ले     म      ला     ई      |
अंग     : |         (कण)         (मींड)  |                            [श्वास]  |
========================================================================================
```
