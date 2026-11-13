"""UAS v2.4 Unified Validation Dashboard.

Integrates all 11 quality, algorithmic, linguistic, musical, and human validation dimensions:
1. Automated Unit Tests
2. Regression Tests
3. Language Accuracy
4. Semantic Preservation
5. Phonetic Accuracy
6. Musical Timing Accuracy
7. MIDI Validation
8. Native Speaker Review
9. Real Beat Test
10. Vocalist Test
11. Human Creativity Review

Exports unified reports in Markdown, JSON, and CSV formats.
"""

from typing import List, Dict, Any, Optional
import json
import csv
import io


class ValidationStatus:
    PASS = "PASS"
    PARTIAL = "PARTIAL"
    FAIL = "FAIL"
    PENDING_HUMAN = "PENDING HUMAN VALIDATION"
    PENDING_AUDIO = "PENDING AUDIO VALIDATION"
    NOT_VERIFIED = "NOT VERIFIED"


class UnifiedValidationDashboard:
    """Consolidates automated, theoretical, physical, and human validation metrics."""

    DIMENSIONS = [
        "1. Automated Unit Tests",
        "2. Regression Tests",
        "3. Language Accuracy",
        "4. Semantic Preservation",
        "5. Phonetic Accuracy",
        "6. Musical Timing Accuracy",
        "7. MIDI Validation",
        "8. Native Speaker Review",
        "9. Real Beat Test",
        "10. Vocalist Test",
        "11. Human Creativity Review"
    ]

    def __init__(self):
        self.dimension_records: Dict[str, Dict[str, Any]] = {}
        # Prepopulate with defaults
        for dim in self.DIMENSIONS:
            self.dimension_records[dim] = {
                "dimension": dim,
                "status": ValidationStatus.NOT_VERIFIED,
                "score": 0.0,
                "details": "Awaiting evaluation execution."
            }

    def set_dimension(self, dimension: str, status: str, score: float = 0.0, details: str = "") -> None:
        """Update status and metrics for a specific validation dimension."""
        for key in self.DIMENSIONS:
            if dimension.lower() in key.lower():
                self.dimension_records[key] = {
                    "dimension": key,
                    "status": status,
                    "score": round(float(score), 1),
                    "details": details
                }
                return
        # If not matching standard list, add directly
        self.dimension_records[dimension] = {
            "dimension": dimension,
            "status": status,
            "score": round(float(score), 1),
            "details": details
        }

    def get_summary(self) -> Dict[str, Any]:
        """Generate high-level summary counts and verdict."""
        counts = {
            ValidationStatus.PASS: 0,
            ValidationStatus.PARTIAL: 0,
            ValidationStatus.FAIL: 0,
            ValidationStatus.PENDING_HUMAN: 0,
            ValidationStatus.PENDING_AUDIO: 0,
            ValidationStatus.NOT_VERIFIED: 0
        }
        for rec in self.dimension_records.values():
            st = rec["status"]
            if st in counts:
                counts[st] += 1
            else:
                counts[ValidationStatus.NOT_VERIFIED] += 1

        overall_verdict = "VERIFIED_WITH_HONEST_BOUNDARIES"
        if counts[ValidationStatus.FAIL] > 0:
            overall_verdict = "DEFECTS_DETECTED"

        return {
            "total_dimensions": len(self.dimension_records),
            "passed_count": counts[ValidationStatus.PASS],
            "partial_count": counts[ValidationStatus.PARTIAL],
            "failed_count": counts[ValidationStatus.FAIL],
            "pending_human_count": counts[ValidationStatus.PENDING_HUMAN],
            "pending_audio_count": counts[ValidationStatus.PENDING_AUDIO],
            "not_verified_count": counts[ValidationStatus.NOT_VERIFIED],
            "overall_verdict": overall_verdict,
            "dimensions": self.dimension_records
        }

    def to_markdown(self) -> str:
        """Render dashboard as GitHub Flavored Markdown table."""
        summary = self.get_summary()
        lines = [
            "# UAS v2.4 Unified Quality & Validation Dashboard",
            "",
            f"**Total Dimensions:** {summary['total_dimensions']} | "
            f"**PASS:** {summary['passed_count']} | "
            f"**PENDING HUMAN:** {summary['pending_human_count']} | "
            f"**PENDING AUDIO:** {summary['pending_audio_count']} | "
            f"**FAIL:** {summary['failed_count']}",
            "",
            "| Dimension | Status | Score / Metrics | Operational Verification Details |",
            "|---|---|---|---|"
        ]

        for dim in self.DIMENSIONS:
            rec = self.dimension_records.get(dim, {})
            st = rec.get("status", ValidationStatus.NOT_VERIFIED)
            sc = rec.get("score", 0.0)
            det = rec.get("details", "")
            sc_str = f"{sc}/100" if sc > 0 else "N/A"
            lines.append(f"| **{dim}** | `{st}` | {sc_str} | {det} |")

        lines.append("")
        lines.append("> [!NOTE]")
        lines.append("> Under UAS v2.4 rules, pending human and audio validations are reported with absolute transparency.")
        lines.append("> Automated unit tests never masquerade as human native-speaker or physical studio acoustic approval.")
        return "\n".join(lines)

    def to_json(self) -> str:
        """Render dashboard as structured JSON."""
        return json.dumps(self.get_summary(), indent=2)

    def to_csv(self) -> str:
        """Render dashboard as downloadable CSV."""
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Dimension", "Status", "Score", "Details"])
        for dim in self.DIMENSIONS:
            rec = self.dimension_records.get(dim, {})
            writer.writerow([dim, rec.get("status", ""), rec.get("score", 0.0), rec.get("details", "")])
        return output.getvalue()
