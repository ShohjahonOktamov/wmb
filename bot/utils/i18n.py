# bot/utils/i18n.py

import json


class LanguageService:
    _instance = None
    _languages = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._languages = cls.load_languages()
        return cls._instance

    @staticmethod
    def load_languages():
        """Load languages from languages.json"""
        with open(file="locales/languages.json", mode="r", encoding="utf-8") as file:
            return json.load(fp=file)

    def get_languages(self):
        return self._languages
