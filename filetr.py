import os
import sys
import json
import re
import asyncio
from pathlib import Path

# Set UTF-8 encoding for console output
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

from translator_pkg.googletrans4_mod import TransLate as gt4_translate, LangDetect as gt4_detect, CodeLang as gt4_code
from translator_pkg.googletrans3_mod import TransLate as gt3_translate, LangDetect as gt3_detect, CodeLang as gt3_code
from translator_pkg.deeptranslator_mod import TransLate as deep_translate, LangDetect as deep_detect, CodeLang as deep_code


def split_sentences(text: str) -> list[str]:
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s for s in sentences if s.strip()]


async def main():
    try:
        with open("config.json", "r", encoding="utf-8") as f:
            config = json.load(f)
    except Exception as e:
        print(f"Помилка конфігурації: {e}")
        return

    filename = config.get("input_file")
    target_lang = config.get("target_lang")
    module_name = config.get("module")
    output = config.get("output")
    max_sentences = config.get("sentences")

    print(f"Назва файлу: {filename}")

    path = Path(filename)
    if not path.exists():
        print("Помилка: файл не знайдено")
        return

    try:
        text = path.read_text(encoding="utf-8")
    except Exception as e:
        print(f"Помилка читання файлу: {e}")
        return

    file_size = os.path.getsize(filename)
    sentences_all = split_sentences(text)

    print(f"Розмір файлу: {file_size} байт")
    print(f"Кількість символів: {len(text)}")
    print(f"Кількість речень у файлі: {len(sentences_all)}")

    selected_sentences = sentences_all[:max_sentences]
    selected_text = " ".join(selected_sentences)

    if module_name == "googletrans4":
        lang_info = await gt4_detect(selected_text, "all")
        translated = await gt4_translate(selected_text, "auto", target_lang)
        target_name = gt4_code(target_lang)
    elif module_name == "googletrans3":
        lang_info = gt3_detect(selected_text, "all")
        translated = gt3_translate(selected_text, "auto", target_lang)
        target_name = gt3_code(target_lang)
    elif module_name == "deeptranslator":
        lang_info = deep_detect(selected_text, "all")
        translated = deep_translate(selected_text, "auto", target_lang)
        target_name = deep_code(target_lang)
    else:
        print("Помилка: невідомий модуль")
        return

    print(f"Мова тексту: {lang_info}")

    if output == "screen":
        print(f"Мова перекладу: {target_name}")
        print(f"Модуль: {module_name}")
        print("Переклад:")
        print(translated)
    elif output == "file":
        output_file = f"{path.stem}_{target_lang}{path.suffix}"
        try:
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(translated)
            print("Ok")
        except Exception as e:
            print(f"Помилка запису у файл: {e}")
    else:
        print("Помилка: output повинен бути 'screen' або 'file'")


if __name__ == "__main__":
    asyncio.run(main())