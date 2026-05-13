import asyncio
import mysheniuk_pack.gtrans4_mod as g4

async def main():
    print(f"--- Демонстрація модуля gtrans4_mod ---")
    
    
    trans_result = await g4.TransLate('Добрий день', 'uk', 'en')
    print(f"TransLate ('Добрий день' -> en): {trans_result}")
    
  
    detect_result = await g4.LangDetect('Добрий день', 'all')
    print(f"LangDetect ('Добрий день'): {detect_result}")
    
    
    print(f"CodeLang ('english'): {await g4.CodeLang('english')}")
    print(f"CodeLang ('uk'): {await g4.CodeLang('uk')}")
    
    

if __name__ == "__main__":
    asyncio.run(main())