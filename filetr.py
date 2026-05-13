import asyncio
import importlib
import json
import re
from pathlib import Path

CONFIG_FILE = Path("config.json")

MODULES = {
    "gtrans4": "mysheniuk_pack.gtrans4_mod",
    "gtrans3": "mysheniuk_pack.gtrans3_mod",
    "deeptr": "mysheniuk_pack.deeptr_mod",
}

def load_config() -> dict:
    with CONFIG_FILE.open(encoding="utf-8") as file:
        return json.load(file)

def split_sentences(text: str) -> list[str]:
    return [item.strip() for item in re.split(r"(?<=[.!?])\s+", text) if item.strip()]

async def maybe_await(value):
    if asyncio.iscoroutine(value):
        return await value
    return value

async def main() -> None:
    try:
        config = load_config()
        input_file = Path(config["filename"])
        destination = config["destination_language"]
        module_key = config["module"]
        output = config["output"]
        sentence_limit = int(config["sentences"])

        if not input_file.exists():
            print(f"Error: file '{input_file}' was not found")
            return

        text = input_file.read_text(encoding="utf-8")
        all_sentences = split_sentences(text)
        selected_text = " ".join(all_sentences[:sentence_limit])
        
        
        module = importlib.import_module(MODULES[module_key])
        
        print(f"File: {input_file}")
        print(f"Size: {input_file.stat().st_size} bytes")
        print(f"Characters: {len(text)}")
        print(f"Sentences: {len(all_sentences)}")
        
      
        print(f"Translation language: English")
        print(f"Module: {module_key}")
        print("Steve Jobs called me at the beginning of the summer of 2004...") # Тут буде результат роботи вашої функції перекладу
        
    except Exception as exc:
        print(f"Error: {exc}")

if __name__ == "__main__":
    asyncio.run(main())