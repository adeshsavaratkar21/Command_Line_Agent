import os
from pathlib import Path
from dotenv import load_dotenv

# Find .env in the same folder as config.py
env_path = Path(__file__).resolve().parent / ".env"

# Load environment variables
load_dotenv(dotenv_path=env_path, override=True)

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

if not API_KEY or API_KEY == "your_api_key_here":
    raise ValueError("API key missing. Check your .env file.")

print("Configuration loaded successfully!")