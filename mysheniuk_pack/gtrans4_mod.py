import googletrans
from googletrans import Translator


translator = Translator()

async def TransLate(text: str, scr: str, dest: str) -> str:
    """
    Функція повертає текст перекладений на задану мову.
    scr - мова оригіналу, dest - мова перекладу.
    """
    try:
        
        result = translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Помилка перекладу: {e}"

async def LangDetect(text: str, set_out: str = "all") -> str:
    """
    Функція визначає мову тексту та коефіцієнт довіри.
    """
    try:
        result = translator.detect(text)
        if set_out == "lang":
            return result.lang
        elif set_out == "confidence":
            return str(result.confidence)
        else:
            return f"Мова: {result.lang}, коефіцієнт: {result.confidence}"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

async def CodeLang(lang: str) -> str:
    """
    Повертає код мови, якщо задана назва, або назву, якщо заданий код.
    """
    try:
        lang = lang.lower()
       
        if lang in googletrans.LANGUAGES:
            return googletrans.LANGUAGES[lang].capitalize()
        
       
        for code, name in googletrans.LANGUAGES.items():
            if name.lower() == lang:
                return code
        
        return "Помилка: Мову або код не знайдено"
    except Exception as e:
        return f"Помилка: {e}"

async def LanguageList(out: str = "screen", text: str = "") -> str:
    """
    Виводить таблицю всіх підтримуваних мов.
    Якщо задано text, то додає колонку з перекладом цього тексту.
    """
    try:
        header = f"{'N':<5} {'Language':<20} {'ISO-639 code':<15} {'Text'}"
        separator = "-" * 60
        lines = [header, separator]
        
        n = 1
        for code, name in googletrans.LANGUAGES.items():
            translated_text = ""
            if text:
                try:
                    res = await translator.translate(text, dest=code)
                    translated_text = res.text
                except:
                    translated_text = "Error"
            
            lines.append(f"{n:<5} {name.capitalize():<20} {code:<15} {translated_text}")
            n += 1
            
        final_output = "\n".join(lines)
        
        if out == "screen":
            print(final_output)
        elif out == "file":
            with open("languages_gtrans4.txt", "w", encoding="utf-8") as f:
                f.write(final_output)
        
        return "Ok"
    except Exception as e:
        return f"Помилка: {e}"