"""UAS v2.4 Human Creativity Evaluation & Blind Rating Framework.

Provides blind artistic quality review packages, 4 distinct reviewer cohort management
(Songwriters, Producers, General Listeners, Native Listeners), 12 artistic criteria scoring,
and human vs algorithmic preference comparative analysis.
"""

from typing import List, Dict, Any, Optional
import random
import statistics
import csv
import io
import json


class ReviewerCohort:
    SONGWRITERS = "professional_songwriters"
    PRODUCERS = "music_producers_composers"
    GENERAL = "general_listeners"
    NATIVE = "target_language_native_listeners"


class HumanCreativityEvaluationFramework:
    """Formal framework for measuring genuine artistic and creative quality by human listeners."""

    CRITERIA = [
        "originality",
        "emotional_depth",
        "storytelling",
        "memorable_lines",
        "hook_strength",
        "imagery_metaphor",
        "rhyme_quality",
        "musicality",
        "authenticity",
        "relatability",
        "replay_value",
        "overall_artistic_impact"
    ]

    STATUS_PENDING = "PENDING HUMAN CREATIVITY VALIDATION"
    STATUS_PASS = "PASS"
    STATUS_PARTIAL = "PARTIAL"
    STATUS_FAIL = "FAIL"

    def __init__(self):
        self.ratings: List[Dict[str, Any]] = []
        self.song_catalog: Dict[str, Dict[str, Any]] = {}

    def generate_blind_creativity_package(
        self,
        uas_songs: List[Dict[str, str]],
        reference_songs: Optional[List[Dict[str, str]]] = None,
        seed: Optional[int] = 42
    ) -> Dict[str, Any]:
        """Generate anonymized blind evaluation package for human reviewers."""
        if seed is not None:
            random.seed(seed)

        items = []
        for idx, s in enumerate(uas_songs, 1):
            blind_id = f"CREATIVE-UAS-{idx:03d}"
            entry = {
                "blind_id": blind_id,
                "title": s.get("title", f"Song {idx}"),
                "lyrics": s["lyrics"].strip(),
                "algorithmic_qc_score": float(s.get("algorithmic_qc_score", 85.0)),
                "is_reference": False
            }
            self.song_catalog[blind_id] = entry
            items.append({"blind_id": blind_id, "lyrics": entry["lyrics"]})

        if reference_songs:
            for idx, s in enumerate(reference_songs, 1):
                ref_id = f"CREATIVE-HUMAN-REF-{idx:03d}"
                entry = {
                    "blind_id": ref_id,
                    "title": s.get("title", f"Human Reference {idx}"),
                    "lyrics": s["lyrics"].strip(),
                    "algorithmic_qc_score": float(s.get("algorithmic_qc_score", 90.0)),
                    "is_reference": True
                }
                self.song_catalog[ref_id] = entry
                items.append({"blind_id": ref_id, "lyrics": entry["lyrics"]})

        random.shuffle(items)

        return {
            "total_items": len(items),
            "instructions": (
                "Rate each song from 1 to 10 across all 12 creative dimensions. "
                "Assess whether the song moves you emotionally, displays authentic artistry, "
                "and whether you would listen to it again."
            ),
            "criteria": self.CRITERIA,
            "items": items
        }

    def ingest_creative_rating(self, submission: Dict[str, Any]) -> Dict[str, Any]:
        """Ingest a completed human creativity review."""
        required = ["reviewer_id", "cohort", "blind_id", "ratings"]
        for r in required:
            if r not in submission:
                return {"status": "ERROR", "message": f"Missing required field: '{r}'"}

        cohort = submission["cohort"]
        valid_cohorts = (
            ReviewerCohort.SONGWRITERS,
            ReviewerCohort.PRODUCERS,
            ReviewerCohort.GENERAL,
            ReviewerCohort.NATIVE
        )
        if cohort not in valid_cohorts:
            return {"status": "ERROR", "message": f"Invalid cohort: '{cohort}'. Must be one of {valid_cohorts}."}

        ratings = submission["ratings"]
        for c in self.CRITERIA:
            if c not in ratings:
                return {"status": "ERROR", "message": f"Missing rating for criterion: '{c}'"}
            val = float(ratings[c])
            if val < 1.0 or val > 10.0:
                return {"status": "ERROR", "message": f"Score for '{c}' must be 1-10 (got {val})"}

        record = {
            "reviewer_id": str(submission["reviewer_id"]),
            "cohort": cohort,
            "blind_id": str(submission["blind_id"]),
            "ratings": {k: float(v) for k, v in ratings.items()},
            "hook_preference": submission.get("hook_preference", "None"),
            "standout_line": submission.get("standout_line", ""),
            "feedback": submission.get("feedback", "")
        }
        self.ratings.append(record)
        return {"status": "SUCCESS", "message": "Rating ingested successfully."}

    def compute_creativity_report(self) -> Dict[str, Any]:
        """
        Compute comparative creativity analysis across reviewer cohorts and compare
        human artistic scores with algorithmic scores.
        """
        if not self.ratings:
            return {
                "status": self.STATUS_PENDING,
                "total_ratings": 0,
                "message": (
                    "No human creativity ratings have been submitted yet. "
                    "In accordance with UAS v2.4 Master Acceptance Criteria, an algorithmic score "
                    "cannot substitute for authentic human artistic judgment."
                ),
                "cohort_breakdown": {},
                "criteria_averages": {},
                "human_vs_algorithmic": {},
                "qualitative_feedback": []
            }

        # Criteria averages
        crit_vals = {c: [] for c in self.CRITERIA}
        cohort_vals = {
            ReviewerCohort.SONGWRITERS: [],
            ReviewerCohort.PRODUCERS: [],
            ReviewerCohort.GENERAL: [],
            ReviewerCohort.NATIVE: []
        }
        item_scores = {}

        for r in self.ratings:
            mean_score = sum(r["ratings"].values()) / len(r["ratings"])
            cohort_vals[r["cohort"]].append(mean_score)
            b_id = r["blind_id"]
            if b_id not in item_scores:
                item_scores[b_id] = []
            item_scores[b_id].append(mean_score)

            for c in self.CRITERIA:
                crit_vals[c].append(r["ratings"][c])

        criteria_averages = {c: round(statistics.mean(crit_vals[c]), 2) for c in self.CRITERIA}
        all_means = [sum(r["ratings"].values()) / len(r["ratings"]) for r in self.ratings]
        overall_human_avg = round(statistics.mean(all_means), 2)

        # Cohort breakdown
        cohort_summary = {}
        for ch, vals in cohort_vals.items():
            if vals:
                cohort_summary[ch] = {
                    "count": len(vals),
                    "mean_rating": round(statistics.mean(vals), 2)
                }

        # Human vs Algorithmic comparison
        comparison = {}
        for b_id, scores in item_scores.items():
            catalog_entry = self.song_catalog.get(b_id, {})
            algo_score = catalog_entry.get("algorithmic_qc_score", 85.0)
            human_score_100 = (statistics.mean(scores) / 10.0) * 100.0
            diff = round(human_score_100 - algo_score, 1)
            comparison[b_id] = {
                "title": catalog_entry.get("title", b_id),
                "is_reference": catalog_entry.get("is_reference", False),
                "human_score_100": round(human_score_100, 1),
                "algorithmic_score": algo_score,
                "delta": diff,
                "note": "Human favored" if diff > 0 else "Algorithm favored"
            }

        status = self.STATUS_PASS if overall_human_avg >= 7.5 else (
            self.STATUS_PARTIAL if overall_human_avg >= 5.5 else self.STATUS_FAIL
        )

        feedback_list = [r["feedback"] for r in self.ratings if r.get("feedback")]

        return {
            "status": status,
            "total_ratings": len(self.ratings),
            "overall_human_average": overall_human_avg,
            "criteria_averages": criteria_averages,
            "cohort_breakdown": cohort_summary,
            "human_vs_algorithmic": comparison,
            "qualitative_feedback": feedback_list[:10]
        }

    def generate_csv_template(self) -> str:
        """Generate CSV template for collecting creativity ratings."""
        output = io.StringIO()
        writer = csv.writer(output)
        headers = ["reviewer_id", "cohort", "blind_id"] + self.CRITERIA + ["hook_preference", "standout_line", "feedback"]
        writer.writerow(headers)
        writer.writerow(["REV-CR-01", ReviewerCohort.SONGWRITERS, "CREATIVE-UAS-001", "8", "9", "8", "9", "9", "8", "8", "9", "8", "8", "9", "9", "Hook Archetype 1", "पसिनाको नुनिलो स्वादले मेटायो रातको भोक", "Vivid imagery and authentic grit."])
        return output.getvalue()

    def generate_json_template(self) -> str:
        """Generate JSON template for creativity submissions."""
        template = {
            "reviewer_id": "REV-CR-01",
            "cohort": ReviewerCohort.SONGWRITERS,
            "blind_id": "CREATIVE-UAS-001",
            "ratings": {c: 8.5 for c in self.CRITERIA},
            "hook_preference": "Melodic Anthem Hook",
            "standout_line": "काठमाडौँको चिसो सडकमा हिँड्दै गर्दा...",
            "feedback": "Outstanding poetic resonance and natural flow."
        }
        return json.dumps(template, indent=2, ensure_ascii=False)
