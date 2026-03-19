from translator_pkg import NAME, AUTHOR
from translator_pkg.googletrans3_mod import TransLate, LangDetect, CodeLang, LanguageList


def main():
    text = "Добрий день"

    print(NAME)
    print(AUTHOR)
    print(LangDetect(text, "all"))
    print(CodeLang("german"))
    print(TransLate(text, "auto", "de"))
    print(LanguageList("screen", text))


if __name__ == "__main__":
    main()