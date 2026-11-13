# Universal AI Songwriter (UAS) v2.0 — Music Production, Recording & Mixing Guide

## 1. Overview
The Music Production Engine in UAS v2.0 provides studio engineers, bedroom producers, and vocalists with professional recording, mixing, and mastering standards to bring songs from written composition to commercial release.

---

## 2. Studio Vocal Recording Protocol

### 2.1 Vocalist Preparation & Warm-Up
- **Hydration**: Room-temperature water or herbal tea (licorice/throat coat) 2 hours prior to tracking. Avoid dairy, high caffeine, and iced beverages that cause mucus buildup or vocal fold constriction.
- **Physical Warm-Up**: Gentle shoulder rolls, neck release, and jaw relaxation to eliminate clavicular and cervical tension.
- **Vocal Warm-Up Routine**:
  1. *Lip trills / Tongue trills* over 1.5 octave arpeggios (relaxes vocal folds, activates diaphragmatic breath).
  2. *Sirens on "NG" or "Z"* from lowest to highest comfortable pitch (smooths the passaggio).
  3. *Vowel alignment on gentle staccato* ("Mum-Mum-Mum", "Gug-Gug-Gug") to engage clean chord adduction without pushing.

### 2.2 Microphone Selection & Acoustic Placement
- **Microphone Types**:
  * *Large Diaphragm Condenser (LDC)* (e.g., Neumann U87, Rode NT1): Exceptional detail, airy high-end, and fast transient response. Best for pop ballads, modern Bollywood, and delicate vocal textures.
  * *Dynamic Broadcast Mic* (e.g., Shure SM7B, Electro-Voice RE20): Rejects room reflections and handles aggressive vocal plosives and high sound pressure levels (SPL). Ideal for rock, rap, heavy belting, and untreated rooms.
  * *Ribbon Mic* (e.g., Coles 4038, Royer R-121): Ultra-smooth high end, vintage warmth, natural figure-8 pattern. Excellent for smoothing harsh sibilance or shrill female vocalists.
- **Placement & Distance**:
  * Position the vocalist **5 to 8 inches (12 to 20 cm)** from the capsule.
  * Always use a dual-layer mesh or nylon **pop filter** positioned 2 to 3 inches in front of the mic.
  * Angle the capsule slightly down toward the singer’s upper lip/bridge of nose rather than pointing directly into the mouth. This avoids direct sibilant blast and plosives.
- **Gain Staging**:
  * Set the preamp gain so average loud phrases peak between **-18 dBFS and -12 dBFS**.
  * Keep at least **10 dB to 12 dB of headroom** to ensure sudden emotional bursts or high belts never hit digital 0 dBFS (which causes irreversible clipping distortion).

### 2.3 Vocal Comping Protocol
- Record a minimum of 4 to 6 complete, uninterrupted takes from start to finish.
- Listen for emotional authenticity and commitment first; pitch and timing can be nudged, but genuine emotion cannot be manufactured.
- Assemble a "Composite Take" (Comp) phrase by phrase, selecting the strongest delivery, and apply 5–10 ms crossfades at every edit point to prevent clicks or pops.

---

## 3. The 8-Step Vocal Mixing Signal Chain

Modern vocal production relies on a disciplined serial signal chain:

```
[RAW VOCAL]
    |
 1. [HIGH-PASS FILTER (HPF)] (80–100 Hz)
    |
 2. [SURGICAL SUBTRACTIVE EQ] (Cut boxy 300-500Hz, nasal 1kHz)
    |
 3. [FAST PEAK COMPRESSOR (1176)] (Catch sharp peaks, 4:1 ratio)
    |
 4. [SMOOTH OPTO COMPRESSOR (LA-2A)] (Gentle optical body leveling)
    |
 5. [DE-ESSER] (Tame harsh sibilance 5–8 kHz)
    |
 6. [HARMONIC SATURATION / EXCITER] (Tube/Tape analog warmth)
    |
 7. [SPATIAL FX SENDS] (Plate reverb, stereo delays, chorus widening)
    |
 8. [VOCAL VOLUME AUTOMATION] (Fader riding for upfront consistency)
    |
[FINAL VOCAL BUS]
```

### Detailed Signal Chain Specifications:
1. **High-Pass Filter (HPF)**: Steep 18 dB/octave cut at 80 Hz (male) or 100 Hz (female) to eliminate mic stand rumble, foot taps, and sub-bass air currents.
2. **Surgical Subtractive EQ**:
   - Cut 200–350 Hz if the vocal sounds muddy or boomy (proximity effect).
   - Notch out room resonance frequencies (sweep a narrow Q boost to find resonant ringing, then drop 3–4 dB).
   - Cut 1 kHz – 1.5 kHz if the vocal sounds overly nasal or honky.
3. **Fast Peak Limiter (1176 Style)**: Ratio 4:1, Attack fastest (turn knob clockwise), Release fast (~50 ms). Shave off **2 dB to 4 dB** of sudden transient peaks.
4. **Smooth Opto Compressor (LA-2A Style)**: Soft knee, slow program-dependent attack/release. Shave off another **2 dB to 3 dB** of gentle RMS volume, cementing the vocal into the track.
5. **De-Esser**: Sidechain detector focused around 5.5 kHz – 7.5 kHz. Reduce sharp `/s/`, `/sh/`, and `/t/` sounds by 3 dB to 5 dB.
6. **Harmonic Saturation**: Gentle tape saturation or triode tube drive adds upper-harmonic presence (overtones) so the vocal remains audible on small smartphone speakers.
7. **Spatial Processing (Auxiliary Sends)**:
   - *Send 1: Stereo 1/8th or 1/4th Note Delay* (ducked during sung phrases, blooms on line ends).
   - *Send 2: Rich Plate Reverb* (decay 1.8 s to 2.4 s, pre-delay 30–50 ms to decouple reverb from dry transients).
8. **Fader Automation**: Manually automate volume by ±2 dB to ensure every whisper and final consonant is crystal clear without over-compressing.

---

## 4. Mastering & Loudness Standards

Streaming platforms normalize playback loudness using Integrated LUFS (Loudness Units relative to Full Scale):

| Platform | Target Loudness | True Peak Ceiling | Recommendation |
|---|---|---|---|
| **Spotify** | -14 LUFS | -1.0 dB True Peak | Preserve punchy dynamic range; do not over-squash master bus |
| **Apple Music** | -16 LUFS | -1.0 dB True Peak | Exceptional clarity; allows acoustic transients to breathe |
| **YouTube Music** | -14 LUFS | -1.0 dB True Peak | Loudness matching applied on browser and mobile playback |
| **Club / DJ Master** | -8 to -10 LUFS | -0.2 dB True Peak | High energy, heavy limiting (for dance/party tracks only) |

### Vocal-to-Backing Balance Rule of Thumb:
- In Bollywood, modern Pop, and Nepali Adhunik/Pop, the lead vocal is the star: it should sit **1.5 dB to 2.5 dB above the snare/percussion groove**.
- In Indie Rock and Ambient genres, the lead vocal sits slightly deeper inside the instrumental bed, balanced evenly with the lead guitars and keys.
