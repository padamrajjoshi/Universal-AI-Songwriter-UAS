"""UAS v2.4 Native Speaker Validation Framework.

Provides blind-review package generation, anonymization, multi-criteria
scoring ingestion, inter-rater agreement computation, and authentic error analysis.
"""

from typing import List, Dict, Any, Optional
import random
import statistics
import csv
import io
import json


class ReviewerType:
    NATIVE_NEPALI_SPEAKER = "native_nepali_speaker"
    NATIVE_HINDI_SPEAKER = "native_hindi_speaker"
    EXPERIENCED_NEPALI_SONGWRITER = "experienced_nepali_songwriter"
    EXPERIENCED_HINDI_LYRICIST = "experienced_hindi_lyricist"
    BILINGUAL_LYRICIST = "bilingual_lyricist"
    GENERAL_NATIVE_LISTENER = "general_native_listener"


class NativeSpeakerValidationFramework:
    """Formal Native Speaker Validation and Blind-Review Framework."""

    CRITERIA = [
        "grammatical_correctness",
        "natural_language_usage",
        "vocabulary_quality",
        "literary_poetic_quality",
        "cultural_authenticity",
        "idiomatic_expression",
        "emotional_impact",
        "natural_code_switching",
        "singability",
        "overall_professional_quality"
    ]

    STATUS_PENDING = "PENDING EXTERNAL HUMAN VALIDATION"
    STATUS_PASS = "PASS"
    STATUS_PARTIAL = "PARTIAL"
    STATUS_FAIL = "FAIL"

    def __init__(self):
        self.reviews: List[Dict[str, Any]] = []
        self.anonymized_catalog: Dict[str, Dict[str, Any]] = {}

    def generate_blind_review_package(
        self,
        uas_lyrics: List[Dict[str, str]],
        reference_lyrics: Optional[List[Dict[str, str]]] = None,
        seed: Optional[int] = 42
    ) -> Dict[str, Any]:
        """
        Generate an anonymized, randomized blind review package.
        Strips all system/model/version identifiers and mixes UAS lyrics with human reference lyrics.
        """
        if seed is not None:
            random.seed(seed)

        items = []
        for idx, item in enumerate(uas_lyrics, 1):
            blind_id = f"BLIND-ITEM-{idx:03d}"
            # Strip metadata
            clean_text = "\n".join(
                line for line in item["text"].splitlines()
                if not line.strip().startswith("#") and not (line.strip().startswith("[") and "UAS" in line)
            )
            entry = {
                "blind_id": blind_id,
                "text": clean_text.strip(),
                "language": item.get("language", "bilingual"),
                "is_reference": False,
                "source_label": item.get("title", f"Candidate {idx}")
            }
            self.anonymized_catalog[blind_id] = entry
            items.append({"blind_id": blind_id, "text": clean_text.strip(), "language": entry["language"]})

        if reference_lyrics:
            for idx, item in enumerate(reference_lyrics, 1):
                ref_id = f"REF-HUMAN-{idx:03d}"
                entry = {
                    "blind_id": ref_id,
                    "text": item["text"].strip(),
                    "language": item.get("language", "bilingual"),
                    "is_reference": True,
                    "source_label": item.get("title", f"Human Reference {idx}")
                }
                self.anonymized_catalog[ref_id] = entry
                items.append({"blind_id": ref_id, "text": item["text"].strip(), "language": entry["language"]})

        random.shuffle(items)

        return {
            "total_items": len(items),
            "instructions": (
                "Please score each lyric item on a scale of 1 to 10 across all 10 criteria. "
                "Do not assume any item is AI or human. Provide qualitative notes on awkward grammar, "
                "unnatural phrasing, or cultural missteps."
            ),
            "criteria": self.CRITERIA,
            "items": items
        }

    def ingest_review(self, submission: Dict[str, Any]) -> Dict[str, Any]:
        """
        Ingest a native speaker review.
        Validates criteria scores (1-10) and stores submission.
        """
        required_fields = ["reviewer_id", "reviewer_type", "blind_id", "scores"]
        for rf in required_fields:
            if rf not in submission:
                return {"status": "ERROR", "message": f"Missing required field: '{rf}'"}

        scores = submission["scores"]
        for crit in self.CRITERIA:
            if crit not in scores:
                return {"status": "ERROR", "message": f"Missing score for criterion: '{crit}'"}
            val = float(scores[crit])
            if val < 1.0 or val > 10.0:
                return {"status": "ERROR", "message": f"Score for '{crit}' must be between 1.0 and 10.0 (got {val})"}

        review_entry = {
            "reviewer_id": str(submission["reviewer_id"]),
            "reviewer_type": str(submission["reviewer_type"]),
            "blind_id": str(submission["blind_id"]),
            "scores": {k: float(v) for k, v in scores.items()},
            "comments": str(submission.get("comments", "")),
            "suggested_corrections": list(submission.get("suggested_corrections", []))
        }
        self.reviews.append(review_entry)
        return {"status": "SUCCESS", "message": "Review ingested successfully."}

    def compute_validation_report(self) -> Dict[str, Any]:
        """
        Compute aggregate statistics, reviewer agreement, and validation status.
        If no reviews have been submitted, returns PENDING status honestly.
        """
        if not self.reviews:
            return {
                "status": self.STATUS_PENDING,
                "total_reviews": 0,
                "message": (
                    "No external native speaker reviews have been recorded yet. "
                    "In accordance with UAS v2.4 Master Acceptance Criteria, automated algorithms "
                    "cannot declare Native Speaker Validation complete without real external human evaluations."
                ),
                "criteria_averages": {},
                "overall_average": 0.0,
                "reviewer_agreement": 0.0,
                "common_errors": [],
                "suggested_corrections": []
            }

        # Calculate averages per criterion
        crit_scores = {c: [] for c in self.CRITERIA}
        overall_scores = []
        for r in self.reviews:
            item_mean = sum(r["scores"].values()) / len(r["scores"])
            overall_scores.append(item_mean)
            for c in self.CRITERIA:
                crit_scores[c].append(r["scores"][c])

        averages = {c: round(statistics.mean(crit_scores[c]), 2) for c in self.CRITERIA}
        overall_avg = round(statistics.mean(overall_scores), 2)

        # Inter-rater agreement: std dev of item means (lower std dev = higher agreement)
        std_dev = statistics.stdev(overall_scores) if len(overall_scores) > 1 else 0.0
        agreement_score = round(max(0.0, 10.0 - std_dev), 2)

        # Collect corrections & errors
        all_corrections = []
        common_errors = []
        for r in self.reviews:
            if r.get("suggested_corrections"):
                all_corrections.extend(r["suggested_corrections"])
            if r.get("comments") and len(r["comments"]) > 5:
                common_errors.append(f"[{r['reviewer_type']}] {r['comments']}")

        # Status determination
        if overall_avg >= 7.5 and averages.get("grammatical_correctness", 0) >= 8.0:
            status = self.STATUS_PASS
        elif overall_avg >= 5.5:
            status = self.STATUS_PARTIAL
        else:
            status = self.STATUS_FAIL

        return {
            "status": status,
            "total_reviews": len(self.reviews),
            "overall_average": overall_avg,
            "criteria_averages": averages,
            "reviewer_agreement": agreement_score,
            "std_deviation": round(std_dev, 2),
            "common_errors": common_errors[:10],
            "suggested_corrections": all_corrections[:10],
            "confidence_statement": (
                f"Based on {len(self.reviews)} native speaker evaluation(s). Overall score: {overall_avg}/10."
            )
        }

    def generate_csv_template(self) -> str:
        """Generate CSV template for offline human reviewer data collection."""
        output = io.StringIO()
        writer = csv.writer(output)
        headers = ["reviewer_id", "reviewer_type", "blind_id"] + self.CRITERIA + ["comments", "suggested_corrections"]
        writer.writerow(headers)
        writer.writerow(["REV-01", ReviewerType.NATIVE_NEPALI_SPEAKER, "BLIND-ITEM-001", "9", "8", "8", "7", "9", "8", "8", "8", "9", "8", "Natural flow, good rhyme.", "Change line 2 verb to past tense."])
        return output.getvalue()

    def generate_json_template(self) -> str:
        """Generate JSON template for reviewer submissions."""
        template = {
            "reviewer_id": "REV-01",
            "reviewer_type": ReviewerType.BILINGUAL_LYRICIST,
            "blind_id": "BLIND-ITEM-001",
            "scores": {c: 8.0 for c in self.CRITERIA},
            "comments": "The Nepali-Hindi code-switching locks into the beat pocket naturally.",
            "suggested_corrections": ["In line 3, replace colloquial 'धेरै' with poetic 'अगाध'."]
        }
        return json.dumps(template, indent=2, ensure_ascii=False)
