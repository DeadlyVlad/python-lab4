from deep_translator import GoogleTranslator  # type: ignore
from langdetect import detect_langs  # type: ignore


LANG_MAP = {
    "uk": "ukrainian",
    "en": "english",
    "de": "german",
    "fr": "french",
    "pl": "polish",
    "es": "spanish",
    "it": "italian",
}


def _normalize_lang(lang: str) -> str:
    return lang.strip().lower()


def _lang_to_code_or_name(lang: str) -> str | None:
    value = _normalize_lang(lang)

    if value == "auto":
        return "auto"

    if value in LANG_MAP:
        return value

    for code, name in LANG_MAP.items():
        if name == value:
            return code

    return None


def CodeLang(lang: str) -> str:
    value = _normalize_lang(lang)

    if value in LANG_MAP:
        return LANG_MAP[value].title()

    for code, name in LANG_MAP.items():
        if name == value:
            return code

    return f"Помилка: мову '{lang}' не знайдено"


def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if not text.strip():
            return "Помилка: порожній текст"

        src_code = _lang_to_code_or_name(scr)
        dest_code = _lang_to_code_or_name(dest)

        if not src_code:
            return f"Помилка: невідома мова тексту '{scr}'"
        if not dest_code:
            return f"Помилка: невідома мова перекладу '{dest}'"

        translated = GoogleTranslator(source=src_code, target=dest_code).translate(text)
        return translated

    except Exception as e:
        return f"Помилка: {e}"


def LangDetect(text: str, set: str = "all") -> str:
    try:
        if not text.strip():
            return "Помилка: порожній текст"

        detected = detect_langs(text[:1000])
        if not detected:
            return "Помилка: мову не визначено"

        best = detected[0]
        lang_code = best.lang
        confidence = round(best.prob, 4)
        lang_name = LANG_MAP.get(lang_code, lang_code).title()

        if set == "lang":
            return f"{lang_name} ({lang_code})"
        if set == "confidence":
            return str(confidence)
        return f"{lang_name} ({lang_code}), confidence={confidence}"

    except Exception as e:
        return f"Помилка: {e}"


def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        lines = []

        if text:
            header = f"{'N':<3} {'Language':<20} {'ISO-639 code':<15} {'Text':<30}"
        else:
            header = f"{'N':<3} {'Language':<20} {'ISO-639 code':<15}"

        lines.append(header)
        lines.append("-" * len(header))

        for i, (code, name) in enumerate(LANG_MAP.items(), start=1):
            if text:
                translated = TransLate(text, "auto", code)
                line = f"{i:<3} {name.title():<20} {code:<15} {translated[:30]}"
            else:
                line = f"{i:<3} {name.title():<20} {code:<15}"
            lines.append(line)

        table = "\n".join(lines)

        if out == "screen":
            print(table)
        elif out == "file":
            with open("languages_deeptranslator.txt", "w", encoding="utf-8") as f:
                f.write(table)
        else:
            return "Помилка: параметр out повинен бути 'screen' або 'file'"

        return "Ok"

    except Exception as e:
        return f"Помилка: {e}"