import os
from dotenv import load_dotenv

load_dotenv()

CONFIG = {
    "openai_key": os.getenv("OPENAI_API_KEY"),
    "groq_key": os.getenv("GROQ_API_KEY"),
    "hf_token": os.getenv("HF_TOKEN"),

    "provider": os.getenv("DEFAULT_PROVIDER", "groq"),
    "model": os.getenv("DEFAULT_MODEL", "llama3"),

    "theme_color": "#0A3D91",
    "app_name": "Enterprise Finance AI"
}