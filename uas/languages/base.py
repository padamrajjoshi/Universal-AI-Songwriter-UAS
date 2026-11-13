"""Abstract Base Language Provider for Universal AI Songwriter."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Tuple
import re
from uas.core.enums import Genre
from uas.core.models import PronunciationIssue


class BaseLanguageModule(ABC):
    """Abstract class defining linguistic, prosodic, and phonetic capabilities."""

    @property
    @abstractmethod
    def language_id(self) -> str:
        """Unique identifier (e.g. 'nepali', 'hindi', 'english')."""
        pass

    @property
    @abstractmethod
    def display_name(self) -> str:
        """User-friendly name."""
        pass

    @abstractmethod
    def count_syllables(self, text: str) -> int:
        """Calculate spoken syllable (akshara / syllable) count."""
        pass

    @abstractmethod
    def calculate_matras(self, text: str) -> int:
        """Calculate poetic weight / matras (Laghu=1, Guru=2)."""
        pass

    @abstractmethod
    def extract_rhyme_ending(self, word: str) -> str:
        """Extract the phonetic rhyme key (rime) for rhyming comparisons."""
        pass

    @abstractmethod
    def check_rhyme(self, word1: str, word2: str) -> Dict[str, Any]:
        """Evaluate rhyme quality between two words."""
        pass

    @abstractmethod
    def analyze_pronunciation(self, text: str, line_number: int = 1) -> List[PronunciationIssue]:
        """Detect singing obstacles, harsh consonant clusters, or awkward articulation."""
        pass

    @abstractmethod
    def get_poetic_vocabulary(self, genre: Genre) -> List[str]:
        """Return rich authentic lyrical imagery and vocabulary for a given genre."""
        pass

    def clean_text(self, text: str) -> str:
        """Strip punctuation and normalize whitespace."""
        # Keep letters, diacritics, and spaces
        cleaned = re.sub(r'[^\w\s\u0900-\u097F]', ' ', text, flags=re.UNICODE)
        return " ".join(cleaned.split())

    def split_words(self, text: str) -> List[str]:
        """Split text into individual clean words."""
        cleaned = self.clean_text(text)
        return [w for w in cleaned.split() if w]
