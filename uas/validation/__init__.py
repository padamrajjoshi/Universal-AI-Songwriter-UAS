"""UAS v2.4 Validation Package.

Exports Native Speaker, Real Beat, Human Creativity, and Unified Dashboard validation frameworks.
"""

from uas.validation.native_speaker import NativeSpeakerValidationFramework, ReviewerType
from uas.validation.real_beat import RealBeatValidationFramework, RecordingReadiness
from uas.validation.human_creativity import HumanCreativityEvaluationFramework, ReviewerCohort
from uas.validation.dashboard import UnifiedValidationDashboard, ValidationStatus

__all__ = [
    "NativeSpeakerValidationFramework",
    "ReviewerType",
    "RealBeatValidationFramework",
    "RecordingReadiness",
    "HumanCreativityEvaluationFramework",
    "ReviewerCohort",
    "UnifiedValidationDashboard",
    "ValidationStatus"
]
