from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs


supported_langs = GoogleTranslator().get_supported_languages(as_dict=True)
reversed_langs = {v: k for k, v in supported_langs.items()}

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        translated = GoogleTranslator(source=scr, target=dest).translate(text)
        return translated
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set_out: str = "all") -> str:
    try:
        langs = detect_langs(text)
        best_match = langs[0]
        if set_out == "lang":
            return best_match.lang
        elif set_out == "confidence":
            return str(best_match.prob)
        else:
            return f"Language: {best_match.lang}, confidence: {best_match.prob}"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    try:
        lang = lang.lower()
        if lang in reversed_langs:
            return reversed_langs[lang].capitalize()
        elif lang in supported_langs:
            return supported_langs[lang]
        return "Error: Language or code not found"
    except Exception as e:
        return f"Error: {e}"

def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        headers = f"{'N':<5}{'Language':<20}{'Code':<15}{'Text'}"
        lines = [headers, "-"*60]
        n = 1
        for code, name in supported_langs.items():
            line_text = ""
            if text:
                try:
                    line_text = GoogleTranslator(source='auto', target=code).translate(text)
                except:
                    line_text = "Error"
            lines.append(f"{n:<5}{name.capitalize():<20}{code:<15}{line_text}")
            n += 1
            
        output_str = "\n".join(lines)
        if out == "screen":
            print(output_str)
        elif out == "file":
            with open("deeptr_language_list.txt", "w", encoding="utf-8") as f:
                f.write(output_str)
        return "Ok"
    except Exception as e:
        return f"Error: {e}"