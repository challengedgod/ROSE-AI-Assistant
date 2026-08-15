"""Speech-to-text using OpenAI's Whisper API."""

from typing import Optional


def transcribe_audio(audio_file_path: str, language: Optional[str] = None) -> dict:
    """Transcribe an audio file to text using OpenAI's Whisper model.

    Returns {"text": ..., "language": ...} on success or {"error": ...} on failure.
    """
    try:
        from openai import OpenAI
        from rose.core.config import settings

        client = OpenAI(api_key=settings.openai_api_key)
        with open(audio_file_path, "rb") as audio_file:
            kwargs = {"model": "whisper-1", "file": audio_file}
            if language:
                kwargs["language"] = language
            transcript = client.audio.transcriptions.create(**kwargs)
        return {"text": transcript.text}
    except Exception as e:
        return {"error": str(e)}
