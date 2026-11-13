"""Standard MusicXML 3.1/4.0 Pure-Python Exporter for UAS v2.1.

Generates complete, valid MusicXML score-partwise documents readable by
MuseScore, Sibelius, Finale, Dorico, and all modern sheet music applications.
"""

import xml.etree.ElementTree as ET
from xml.dom import minidom
import re
from typing import List, Dict, Any, Optional, Tuple
from uas.notation.models import (
    NotationScore, NotationMeasure, NotationNote,
    ClefType, DurationType, DynamicMarking, Articulation,
    Ornament, BreathMark
)
from uas.notation.western.elements import WesternElements


class MusicXMLExporter:
    """Pure-Python standard library MusicXML generator."""

    DIVISIONS = 4  # 4 divisions per quarter note (Quarter = 4, Eighth = 2, 16th = 1)

    @classmethod
    def score_to_musicxml(cls, score: NotationScore) -> str:
        """Convert a complete NotationScore into a valid MusicXML 3.1 XML string."""
        root = ET.Element("score-partwise", version="3.1")

        # 1. Work / Title
        work = ET.SubElement(root, "work")
        work_title = ET.SubElement(work, "work-title")
        work_title.text = score.title

        # 2. Identification
        ident = ET.SubElement(root, "identification")
        if score.composer:
            creator_comp = ET.SubElement(ident, "creator", type="composer")
            creator_comp.text = score.composer
        if score.lyricist:
            creator_lyr = ET.SubElement(ident, "creator", type="lyricist")
            creator_lyr.text = score.lyricist
        encoding = ET.SubElement(ident, "encoding")
        software = ET.SubElement(encoding, "software")
        software.text = "Universal AI Songwriter v2.1"

        # 3. Part List
        part_list = ET.SubElement(root, "part-list")
        score_part = ET.SubElement(part_list, "score-part", id="P1")
        part_name = ET.SubElement(score_part, "part-name")
        part_name.text = "Vocal Lead"

        # 4. Part Contents
        part = ET.SubElement(root, "part", id="P1")

        fifths, mode = WesternElements.get_key_fifths(score.root_key)
        time_num, time_denom = score.time_signature
        clef_sign, clef_line = WesternElements.CLEF_SIGNS.get(score.clef, ("G", 2))

        for m_idx, measure_obj in enumerate(score.measures, start=1):
            m_elem = ET.SubElement(part, "measure", number=str(m_idx))

            # Add Attributes on Measure 1 (or whenever key/meter change)
            if m_idx == 1:
                attrs = ET.SubElement(m_elem, "attributes")
                divs = ET.SubElement(attrs, "divisions")
                divs.text = str(cls.DIVISIONS)

                key_elem = ET.SubElement(attrs, "key")
                fifths_elem = ET.SubElement(key_elem, "fifths")
                fifths_elem.text = str(fifths)
                mode_elem = ET.SubElement(key_elem, "mode")
                mode_elem.text = mode

                time_elem = ET.SubElement(attrs, "time")
                beats_elem = ET.SubElement(time_elem, "beats")
                beats_elem.text = str(time_num)
                btype_elem = ET.SubElement(time_elem, "beat-type")
                btype_elem.text = str(time_denom)

                clef_elem = ET.SubElement(attrs, "clef")
                sign_elem = ET.SubElement(clef_elem, "sign")
                sign_elem.text = clef_sign
                line_elem = ET.SubElement(clef_elem, "line")
                line_elem.text = str(clef_line)

                # Sound Tempo
                sound = ET.SubElement(m_elem, "sound", tempo=str(score.bpm))

            # Add Notes in Measure
            for note_obj in measure_obj.notes:
                n_elem = ET.SubElement(m_elem, "note")
                calc_dur = max(1, int(round(note_obj.beats * cls.DIVISIONS)))

                if note_obj.is_rest:
                    ET.SubElement(n_elem, "rest")
                    dur_elem = ET.SubElement(n_elem, "duration")
                    dur_elem.text = str(calc_dur)
                    type_elem = ET.SubElement(n_elem, "type")
                    type_elem.text = WesternElements.MUSICXML_TYPE_NAMES.get(note_obj.duration_type, "quarter")
                else:
                    # Pitch breakdown (e.g. "C#4", "Bb3", "G4")
                    step = note_obj.pitch_western[0].upper()
                    alter = 0
                    if "#" in note_obj.pitch_western:
                        alter = 1
                    elif "b" in note_obj.pitch_western:
                        alter = -1

                    oct_match = re.search(r'\d+', note_obj.pitch_western)
                    octave_val = int(oct_match.group(0)) if oct_match else 4

                    pitch_elem = ET.SubElement(n_elem, "pitch")
                    step_elem = ET.SubElement(pitch_elem, "step")
                    step_elem.text = step
                    if alter != 0:
                        alt_elem = ET.SubElement(pitch_elem, "alter")
                        alt_elem.text = str(alter)
                    oct_elem = ET.SubElement(pitch_elem, "octave")
                    oct_elem.text = str(octave_val)

                    dur_elem = ET.SubElement(n_elem, "duration")
                    dur_elem.text = str(calc_dur)
                    type_elem = ET.SubElement(n_elem, "type")
                    type_elem.text = WesternElements.MUSICXML_TYPE_NAMES.get(note_obj.duration_type, "quarter")

                    # Dotted note
                    if "dotted" in note_obj.duration_type.value:
                        ET.SubElement(n_elem, "dot")

                    # Lyric
                    if note_obj.lyric_word:
                        lyr_elem = ET.SubElement(n_elem, "lyric", number="1")
                        syl_elem = ET.SubElement(lyr_elem, "syllabic")
                        syl_elem.text = "single"
                        text_elem = ET.SubElement(lyr_elem, "text")
                        text_elem.text = note_obj.lyric_word

                    # Notations (Dynamics, Articulations, Ornaments, Breath)
                    notations_needed = (
                        note_obj.dynamic or note_obj.articulation or
                        note_obj.ornaments or note_obj.breath != BreathMark.NONE or
                        note_obj.tied_to_next or note_obj.slurred
                    )
                    if notations_needed:
                        notations = ET.SubElement(n_elem, "notations")

                        if note_obj.tied_to_next:
                            ET.SubElement(notations, "tied", type="start")

                        if note_obj.slurred:
                            ET.SubElement(notations, "slur", type="start", number="1")

                        if note_obj.dynamic:
                            dyn_elem = ET.SubElement(notations, "dynamics")
                            ET.SubElement(dyn_elem, note_obj.dynamic.value)

                        if note_obj.articulation or note_obj.breath != BreathMark.NONE:
                            arts = ET.SubElement(notations, "articulations")
                            if note_obj.articulation == Articulation.STACCATO:
                                ET.SubElement(arts, "staccato")
                            elif note_obj.articulation == Articulation.ACCENT:
                                ET.SubElement(arts, "accent")
                            elif note_obj.articulation == Articulation.TENUTO:
                                ET.SubElement(arts, "tenuto")
                            elif note_obj.articulation == Articulation.FERMATA:
                                ET.SubElement(arts, "fermata")

                            if note_obj.breath in (BreathMark.BREATH, BreathMark.QUICK_BREATH, BreathMark.LONG_BREATH):
                                ET.SubElement(arts, "breath-mark")

                        if note_obj.ornaments:
                            orns = ET.SubElement(notations, "ornaments")
                            for orn in note_obj.ornaments:
                                if orn == Ornament.TRILL:
                                    ET.SubElement(orns, "trill-mark")
                                elif orn == Ornament.TURN:
                                    ET.SubElement(orns, "turn")
                                elif orn == Ornament.MORDENT:
                                    ET.SubElement(orns, "mordent")

            # Check double barline
            if measure_obj.is_double_bar or m_idx == len(score.measures):
                barline = ET.SubElement(m_elem, "barline", location="right")
                bar_style = ET.SubElement(barline, "bar-style")
                bar_style.text = "light-heavy" if m_idx == len(score.measures) else "light-light"

        # Pretty print XML string
        raw_xml = ET.tostring(root, encoding="utf-8")
        parsed = minidom.parseString(raw_xml)
        pretty_xml = parsed.toprettyxml(indent="  ", encoding="utf-8").decode("utf-8")

        # Inject standard MusicXML doctype
        doctype = '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">\n'
        if "<?xml" in pretty_xml:
            parts = pretty_xml.split("\n", 1)
            return parts[0] + "\n" + doctype + parts[1]
        return doctype + pretty_xml
