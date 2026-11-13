"""Rap Vocal Performance and Studio Direction Engine.

Assigns vocal intensity tags, emphasis words, studio ad-libs, and diaphragmatic
breath cues tailored for Hip-Hop recording and live stage delivery.
"""

from typing import List, Dict, Any, Tuple
import re


class RapPerformanceDirector:
    """Generates execution tags, ad-libs, and vocal delivery directions for rap verses."""

    # Curated contextual ad-libs by language and emotional attitude
    AD_LIB_BANK = {
        "nepali": {
            "aggressive": ["(हो!)", "(सुन!)", "(हेर!)", "(कदम नरोक!)", "(खबरदार!)", "(दरो!)", "(चट्टान!)"],
            "triumphant": ["(शून्य देखि शिखर!)", "(स्वाभिमान!)", "(आफ्नै बलमा!)", "(सधैँ अगाडि!)"],
            "contempt_sneer": ["(हाँसो उठ्छ!)", "(देख्यौ?)", "(औकात!)", "(पीठ पछाडि!)", "(लाचार!)"],
            "hyped": ["(चल!)", "(उठ!)", "(गर्ज!)", "(आगो!)", "(बम!)"]
        },
        "hindi": {
            "aggressive": ["(सुन बे!)", "(देख इधर!)", "(ख़त्म!)", "(याद रख!)", "(पीठ पीछे!)"],
            "triumphant": ["(सल्तनत!)", "(राज़ करेंगे!)", "(ताज हमारा!)", "(सिफ़र से शिखर!)"],
            "contempt_sneer": ["(औक़ात देखो!)", "(बिकाऊ!)", "(मातम है!)", "(शिकार हो गए!)"],
            "hyped": ["(चल!)", "(आग है!)", "(दम देख!)", "(बिल्कुल!)"]
        }
    }

    def generate_performance_sheet(
        self,
        bars: List[str],
        default_intensity: str = "Aggressive Chest Voice",
        language: str = "nepali"
    ) -> List[Dict[str, Any]]:
        """
        Annotate a series of rap bars with delivery intensity, emphasis words, ad-libs, and breath placement.
        """
        lang_key = "hindi" if "hindi" in language.lower() else "nepali"
        sheet = []

        for idx, bar in enumerate(bars, start=1):
            clean = bar.strip()
            words = clean.split()

            # Identify key emphasis punch words (usually last word or intense words)
            emphasis_word = words[-1] if words else ""
            if len(words) >= 3:
                # Highlight penultimate or terminal punch
                emphasis_word = f"{words[-2]} {words[-1]}"

            # Determine mood and intensity for the bar
            if any(k in clean for k in ("खंजर", "धोका", "आगो", "बम", "चोट", "खुकुरी", "शिकार")):
                intensity = "[HIGH AGGRESSION / BITE]"
                ad_lib_cat = "aggressive"
            elif any(k in clean for k in ("सिफ़र", "सल्तनत", "शिखर", "स्वाभिमान", "ताज", "राज़")):
                intensity = "[TRIUMPHANT / COMMANDING CHEST]"
                ad_lib_cat = "triumphant"
            elif any(k in clean for k in ("नक़ाब", "बिके", "कौड़ी", "मुख बटारे", "उदासी", "लाचार")):
                intensity = "[COLD CONTEMPT / SNEER]"
                ad_lib_cat = "contempt_sneer"
            else:
                intensity = f"[{default_intensity.upper()}]"
                ad_lib_cat = "hyped"

            # Pick ad-lib
            ad_lib_choices = self.AD_LIB_BANK.get(lang_key, {}).get(ad_lib_cat, ["(चल!)"])
            chosen_ad_lib = ad_lib_choices[idx % len(ad_lib_choices)]

            # Breath cue placement
            breath_cue = "[QUICK BREATH]" if len(words) >= 8 else "[BREATH]"

            sheet.append({
                "bar_number": idx,
                "original_text": clean,
                "annotated_line": f"{clean} {breath_cue} {chosen_ad_lib}",
                "vocal_intensity": intensity,
                "emphasis_focus": emphasis_word,
                "ad_lib": chosen_ad_lib,
                "breath_cue": breath_cue
            })

        return sheet
