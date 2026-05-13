import mysheniuk_pack.deeptr_mod as dp

def main():
    print(f"--- Демонстрація модуля deeptr_mod ---")
    
    
    trans_result = dp.TransLate('Добрий день', 'uk', 'en')
    print(f"TransLate ('Добрий день' -> en): {trans_result}")
    
  
    detect_result = dp.LangDetect('Добрий день', 'all')
    print(f"LangDetect ('Добрий день'): {detect_result}")
    
    
    print(f"CodeLang ('english'): {dp.CodeLang('english')}")
    print(f"CodeLang ('uk'): {dp.CodeLang('uk')}")

   

if __name__ == "__main__":
    main()