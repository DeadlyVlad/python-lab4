import sys

# Set UTF-8 encoding for console output
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

from translator_pkg import NAME, AUTHOR
from translator_pkg.deeptranslator_mod import TransLate, LangDetect, CodeLang, LanguageList


def main():
    text = "Добрий день"

    print(NAME)
    print(AUTHOR)
    print(LangDetect(text, "all"))
    print(CodeLang("german"))
    print(TransLate(text, "auto", "de"))
    # print(LanguageList("screen", text))  # Commented out: too many network requests


if __name__ == "__main__":
    main()