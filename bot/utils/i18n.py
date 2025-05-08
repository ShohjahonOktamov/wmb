# bot/utils/i18n.py
import os
import json
from typing import Self
from gettext import GNUTranslations


class LanguageService:
    _instance: Self | None = None
    _languages: dict[str, str] | None = None
    _translations: dict[str, GNUTranslations] = {}

    def __new__(cls) -> Self:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._languages = cls.load_languages()
        return cls._instance

    @staticmethod
    def load_languages() -> dict[str, str]:
        """Load languages from languages.json"""
        with open(file="locales/languages.json", mode="r", encoding="utf-8") as file:
            return json.load(fp=file)

    def get_languages(self) -> dict[str, str]:
        assert self._languages is not None, "Languages have not been loaded."
        return self._languages

    def load_translation(self, language_code: str) -> GNUTranslations:
        """Load the translation for the specified language."""
        if language_code not in self._translations:
            translation_dir: str = os.path.join("locales", language_code, "LC_MESSAGES")
            translation_file = os.path.join(translation_dir, "messages.mo")

            self._translations[language_code] = GNUTranslations(open(file=translation_file, mode="rb"))

        return self._translations[language_code]

    def translate(self, language_code: str, text: str) -> str:
        """Get the translated text for a given string in the specified language."""
        translation: GNUTranslations = self.load_translation(language_code=language_code)
        return translation.gettext(message=text)
