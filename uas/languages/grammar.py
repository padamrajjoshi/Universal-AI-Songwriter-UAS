"""Grammar & Syntax Agreement Engine for Universal AI Songwriter.

Validates grammatical correctness, subject-verb agreement, gender/number consistency,
and detects unnatural filler words or forced phrases in Nepali and Hindi lyrics.
"""

from typing import List, Dict, Any, Tuple
import re


class GrammarAgreementValidator:
    """Detects grammatical violations, subject-verb mismatches, and awkward syntax."""

    # Nepali Subject-Verb Mismatches (using whitespace/start/end boundaries instead of ASCII \b)
    NEPALI_DISAGREEMENTS = [
        # (Pattern, Error Description, Correction)
        (r'(?<!\S)म\s+([क-ह]+)?(?:गयो|आयो|खायो|हेऱ्यो|भन्यो)(?!\S)', "1st person pronoun 'म' cannot take 3rd person singular masculine verb ending '-यो'.", "Use '-एँ' (e.g. गएँ, आएँ, खाएँ, हेरें)"),
        (r'(?<!\S)म\s+([क-ह]+)?(?:जान्छ|आउँछ|गर्छ|भन्छ)(?!\S)', "1st person pronoun 'म' cannot take 3rd person verb ending '-छ'.", "Use '-छु' (e.g. जान्छु, आउँछु, गर्छु)"),
        (r'(?<!\S)तिमी\s+([क-ह]+)?(?:गयो|आयो|खायो|हेऱ्यो)(?!\S)', "2nd person mid-honorific 'तिमी' takes '-यौ', not '-यो'.", "Use '-यौ' (e.g. गयौ, आयौ, खायौ)"),
        (r'(?<!\S)तिमी\s+([क-ह]+)?(?:जान्छ|आउँछ|गर्छ)(?!\S)', "2nd person 'तिमी' takes '-छौ', not 3rd person '-छ'.", "Use '-छौ' (e.g. जान्छौ, आउँछौ, गर्छौ)"),
        (r'(?<!\S)हामी\s+([क-ह]+)?(?:गयो|आयो|गर्यो|भन्यो)(?!\S)', "1st person plural 'हामी' cannot take singular '-यो'.", "Use '-यौँ' (e.g. गयौँ, आयौँ, गर्यौँ)"),
        (r'(?<!\S)हामी\s+([क-ह]+)?(?:गर्छ|जान्छ|भन्छ)(?!\S)', "1st person plural 'हामी' takes '-छौँ', not '-छ'.", "Use '-छौँ' (e.g. गर्छौँ, जान्छौँ)"),
        (r'(?<!\S)तपाईँ\s+([क-ह]+)?(?:गयौ|आयौ|गर्छौ)(?!\S)', "High honorific 'तपाईँ' requires '-नुभयो' or '-नुहुन्छ', not mid-honorific '-यौ/-छौ'.", "Use '-नुभयो' / '-नुहुन्छ'"),
        (r'(?<!\S)तिमीलाइ(?!\S)', "Spelling error in objective case marker: missing dirgha ee.", "Use 'तिमीलाई'"),
        (r'(?<!\S)मलाइ(?!\S)', "Spelling error in objective case marker.", "Use 'मलाई'"),
    ]

    # Hindi Subject-Verb & Gender Mismatches
    HINDI_DISAGREEMENTS = [
        (r'(?<!\S)मैं\s+([क-ह\u0900-\u097F]+)?\s*है(?!\S)', "1st person pronoun 'मैं' requires auxiliary 'हूँ', never 'है'.", "Use 'मैं ... हूँ'"),
        (r'(?<!\S)हम\s+([क-ह\u0900-\u097F]+)?\s*हूँ(?!\S)', "Plural pronoun 'हम' requires 'हैं', not singular 'हूँ'.", "Use 'हम ... हैं'"),
        (r'(?<!\S)तुम\s+([क-ह\u0900-\u097F]+)?\s*है(?!\S)', "2nd person pronoun 'तुम' takes 'हो', not 'है'.", "Use 'तुम ... हो'"),
        (r'(?<!\S)रात\s+(?:आया|हुआ|गया|ढला)(?!\S)', "Feminine noun 'रात' requires feminine verb agreement.", "Use 'रात आई / हुई / गई / ढली'"),
        (r'(?<!\S)आँख\s+(?:खुला|रोया|बोला)(?!\S)', "Feminine noun 'आँख' requires feminine verb.", "Use 'आँख खुली / रोई / बोली'"),
        (r'(?<!\S)ज़िंदगी\s+(?:गया|रूठा|थमा)(?!\S)', "Feminine noun 'ज़िंदगी' requires feminine verb.", "Use 'ज़िंदगी गई / रूठी / थमी'"),
        (r'(?<!\S)चाँद\s+(?:आई|निकली|चमकी)(?!\S)', "Masculine noun 'चाँद' requires masculine verb.", "Use 'चाँद आया / निकला / चमका'"),
        (r'(?<!\S)दर्द\s+(?:हुई|बढ़ी|लगी)(?!\S)', "Masculine noun 'दर्द' requires masculine verb agreement.", "Use 'दर्द हुआ / बढ़ा / लगा'"),
        (r'(?<!\S)दिल\s+(?:धड़की|रोई|टूटी)(?!\S)', "Masculine noun 'दिल' requires masculine verb.", "Use 'दिल धड़का / रोया / टूटा'"),
    ]

    # Unnatural Lyrical Fillers / Clichés
    UNNATURAL_FILLERS = [
        (r'\bदिल में दर्द होता है\b', "Tired Bollywood cliché without poetic elevation.", "Consider 'सीने में टीस उठती है' or 'दर्द रूह को छूता है'"),
        (r'\bप्यार में धोखा मिला\b', "Colloquial flat expression.", "Consider 'यक़ीन की पीठ में खंजर उतरा' or 'सपनों की अर्थी उठी'"),
        (r'\bधेरै धेरै माया गर्छु\b', "Repetitive colloquial phrasing unsuitable for serious songwriting.", "Consider 'असीम माया छ छातीभरि' or 'मुटुको गहिराइबाट तिमीलाई चाहेँ'"),
        (r'\bतिमी बिना म मर्छु\b', "Generic melodramatic cliché.", "Consider 'तिमी बिना सास पनि भारी भो' or 'अस्तित्व नै अधुरो बन्छ'"),
    ]

    def validate_lyrics(self, lyrics: str, language: str = "nepali") -> Dict[str, Any]:
        """
        Validate lyrics for grammar agreement, gender/number mismatch, and unnatural fillers.
        Returns a structured report with line number, offending text, explanation, and recommendation.
        """
        lines = [l.strip() for l in lyrics.strip().split("\n") if l.strip()]
        issues: List[Dict[str, Any]] = []

        is_nepali = language.lower() in ("nepali", "nepali_english", "nepali_hindi")
        is_hindi = language.lower() in ("hindi", "hindi_english", "nepali_hindi")

        for idx, line in enumerate(lines, start=1):
            # 1. Nepali grammar checks
            if is_nepali:
                for pattern, desc, rec in self.NEPALI_DISAGREEMENTS:
                    m = re.search(pattern, line)
                    if m:
                        issues.append({
                            "line_number": idx,
                            "line_text": line,
                            "matched": m.group(0),
                            "language": "nepali",
                            "severity": "ERROR",
                            "description": desc,
                            "recommendation": rec
                        })

            # 2. Hindi grammar checks
            if is_hindi:
                for pattern, desc, rec in self.HINDI_DISAGREEMENTS:
                    m = re.search(pattern, line)
                    if m:
                        issues.append({
                            "line_number": idx,
                            "line_text": line,
                            "matched": m.group(0),
                            "language": "hindi",
                            "severity": "ERROR",
                            "description": desc,
                            "recommendation": rec
                        })

            # 3. Cliché and filler checks
            for pattern, desc, rec in self.UNNATURAL_FILLERS:
                m = re.search(pattern, line)
                if m:
                    issues.append({
                        "line_number": idx,
                        "line_text": line,
                        "matched": m.group(0),
                        "language": "stylistic",
                        "severity": "WARNING",
                        "description": desc,
                        "recommendation": rec
                    })

        error_count = sum(1 for i in issues if i["severity"] == "ERROR")
        warning_count = sum(1 for i in issues if i["severity"] == "WARNING")
        status = "FAIL" if error_count > 0 else ("WARNING" if warning_count > 0 else "PASS")

        return {
            "status": status,
            "error_count": error_count,
            "warning_count": warning_count,
            "issues": issues,
            "summary": f"Grammar check {status}: {error_count} error(s), {warning_count} warning(s)."
        }
