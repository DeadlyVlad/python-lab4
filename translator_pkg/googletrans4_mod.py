import asyncio
from googletrans import Translator, LANGUAGES


def _normalize_lang(lang: str) -> str:
    return lang.strip().lower()


def _get_lang_code(lang: str) -> str | None:
    value = _normalize_lang(lang)

    if value == "auto":
        return "auto"

    if value in LANGUAGES:
        return value

    for code, name in LANGUAGES.items():
        if name.lower() == value:
            return code

    return None


def _get_lang_name(lang: str) -> str | None:
    value = _normalize_lang(lang)

    if value in LANGUAGES:
        return LANGUAGES[value].title()

    for code, name in LANGUAGES.items():
        if name.lower() == value:
            return name.title()

    return None


async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if not text.strip():
            return "Помилка: порожній текст"

        src_code = _get_lang_code(scr)
        dest_code = _get_lang_code(dest)

        if scr != "auto" and not src_code:
            return f"Помилка: невідома мова тексту '{scr}'"

        if not dest_code:
            return f"Помилка: невідома мова перекладу '{dest}'"

        async with Translator() as translator:
            if scr == "auto":
                result = await translator.translate(text, dest=dest_code)
            else:
                result = await translator.translate(text, src=src_code, dest=dest_code)

        return result.text

    except Exception as e:
        return f"Помилка: {e}"


async def LangDetect(text: str, set: str = "all") -> str:
    try:
        if not text.strip():
            return "Помилка: порожній текст"

        sample = text[:1000]

        async with Translator() as translator:
            result = await translator.detect(sample)

        lang_code = getattr(result, "lang", "?")
        confidence = getattr(result, "confidence", "?")
        lang_name = LANGUAGES.get(lang_code, "Unknown").title()

        if set == "lang":
            return f"{lang_name} ({lang_code})"
        if set == "confidence":
            return str(confidence)
        return f"{lang_name} ({lang_code}), confidence={confidence}"

    except Exception as e:
        return f"Помилка: {e}"


def CodeLang(lang: str) -> str:
    value = _normalize_lang(lang)

    if value in LANGUAGES:
        return LANGUAGES[value].title()

    for code, name in LANGUAGES.items():
        if name.lower() == value:
            return code

    return f"Помилка: мову '{lang}' не знайдено"


async def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        lines = []

        if text:
            header = f"{'N':<3} {'Language':<20} {'ISO-639 code':<15} {'Text':<30}"
            lines.append(header)
            lines.append("-" * len(header))
        else:
            header = f"{'N':<3} {'Language':<20} {'ISO-639 code':<15}"
            lines.append(header)
            lines.append("-" * len(header))

        for i, (code, name) in enumerate(LANGUAGES.items(), start=1):
            if text:
                translated = await TransLate(text, "auto", code)
                line = f"{i:<3} {name.title():<20} {code:<15} {translated[:30]}"
            else:
                line = f"{i:<3} {name.title():<20} {code:<15}"
            lines.append(line)

        table = "\n".join(lines)

        if out == "screen":
            print(table)
        elif out == "file":
            with open("languages_googletrans4.txt", "w", encoding="utf-8") as f:
                f.write(table)
        else:
            return "Помилка: параметр out повинен бути 'screen' або 'file'"

        return "Ok"

    except Exception as e:
        return f"Помилка: {e}"