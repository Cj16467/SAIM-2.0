import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    assistant_name: str = os.getenv("SAIM_NAME", "S.A.I.M.")
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    speech_language: str = os.getenv("SAIM_SPEECH_LANGUAGE", "en-US")
    tts_rate: int = int(os.getenv("SAIM_TTS_RATE", "180"))

settings = Settings()
