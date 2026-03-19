import asyncio
import sys

# Set UTF-8 encoding for console output
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

from translator_pkg import NAME, AUTHOR
from translator_pkg.googletrans4_mod import TransLate, LangDetect, CodeLang, LanguageList


async def main():
    text = "Добрий день"

    print(NAME)
    print(AUTHOR)
    print(await LangDetect(text, "all"))
    print(CodeLang("german"))
    print(await TransLate(text, "auto", "de"))
    # print(await LanguageList("screen", text))  # Commented out: too many network requests


if __name__ == "__main__":
    asyncio.run(main())