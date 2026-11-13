"""Language modules package for Universal AI Songwriter."""

from typing import Dict
from uas.core.enums import LanguageMode
from uas.languages.base import BaseLanguageModule
from uas.languages.nepali import NepaliLanguageModule
from uas.languages.hindi import HindiLanguageModule
from uas.languages.english import EnglishLanguageModule
from uas.languages.bilingual import BilingualLanguageModule

_LANGUAGE_MODULE_REGISTRY: Dict[str, BaseLanguageModule] = {}


def get_language_module(mode: LanguageMode) -> BaseLanguageModule:
    """Retrieve or initialize the linguistic module for the given LanguageMode."""
    key = mode.value if isinstance(mode, LanguageMode) else str(mode)
    if key not in _LANGUAGE_MODULE_REGISTRY:
        if key == LanguageMode.NEPALI.value:
            _LANGUAGE_MODULE_REGISTRY[key] = NepaliLanguageModule()
        elif key == LanguageMode.HINDI.value:
            _LANGUAGE_MODULE_REGISTRY[key] = HindiLanguageModule()
        elif key == LanguageMode.ENGLISH.value:
            _LANGUAGE_MODULE_REGISTRY[key] = EnglishLanguageModule()
        else:
            # Bilingual or Trilingual mode
            _LANGUAGE_MODULE_REGISTRY[key] = BilingualLanguageModule(mode)
    return _LANGUAGE_MODULE_REGISTRY[key]


__all__ = [
    "BaseLanguageModule",
    "NepaliLanguageModule",
    "HindiLanguageModule",
    "EnglishLanguageModule",
    "BilingualLanguageModule",
    "get_language_module",
]
