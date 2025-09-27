import argparse
import os
import tomllib
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

__all__ = ["get_chat_completion"]

# Authenticate with Deepseek
myapi_key = os.getenv("DEEPSEEK_API_KEY") or os.environ.get('DEEPSEEK_API_KEY')
client = OpenAI(api_key=myapi_key,base_url="https://api.deepseek.com/v1")

# Load settings file
try:
 settings_path = Path("settings.toml")
 with settings_path.open("rb") as settings_file:
    SETTINGS = tomllib.load(settings_file)
except FileNotFoundError:
    print("archivo no encontrado: settings.toml")
    exit(1)

def parse_args() -> argparse.Namespace:
    """ lee el archivo de entrada"""
    parser = argparse.ArgumentParser(description="Procesa prompt usando deepseek")
    parser.add_argument("file_path", type=Path, help="ruta del prompt de entrada")
    return parser.parse_args()


def main(args: argparse.Namespace) -> None:
    try:
     file_content = args.file_path.read_text("utf-8")
     print(get_chat_completion(file_content))
    except FileNotFoundError:
        print(f"archivo no encontrado: {args.file_path}")
        exit(1)
    except Exception as e:
        print(f"error al leer el archivo: {e}")
        exit(1)


def get_chat_completion(content: str) -> str:
    """Send a request to the /chat/completions endpoint."""
    response = client.chat.completions.create(
        model=SETTINGS["general"]["model"],
        messages=_assemble_chat_messages(content),
        temperature=SETTINGS["general"]["temperature"],
    )
    return response.choices[0].message.content


def _assemble_chat_messages(content: str) -> list[dict]:
    """combina los prompts de 'settings.toml' con el contenido del archivo de entrada"""
    
    messages = [
        {"role": "system", "content": SETTINGS["prompts"]["role_prompt"]},
        {"role": "user", "content": SETTINGS["prompts"]["datos_productos"]},
        {"role": "system", "content": SETTINGS["prompts"]["instruction_devo"]},        
        {"role": "system", "content": SETTINGS["prompts"]["instruction_prompt"]}, 
        {"role": "user", "content": content},
    ]
    return messages


if __name__ == "__main__":
    main(parse_args())