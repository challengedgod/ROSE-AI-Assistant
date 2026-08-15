"""Text-to-speech using OpenAI's TTS API."""

from typing import Optional


def synthesize_speech(text: str, voice: str = "alloy", output_path: Optional[str] = None) -> dict:
    """Convert text to speech audio using OpenAI's TTS model.

    If `output_path` is given, writes the audio bytes there and returns the
    path; otherwise returns the raw audio bytes.
    """
    try:
        from openai import OpenAI
        from rose.core.config import settings

        client = OpenAI(api_key=settings.openai_api_key)
        response = client.audio.speech.create(
            model="tts-1",
            voice=voice,
            input=text,
        )
        audio_bytes = response.content

        if output_path:
            with open(output_path, "wb") as f:
                f.write(audio_bytes)
            return {"path": output_path}

        return {"audio_bytes": audio_bytes}
    except Exception as e:
        return {"error": str(e)}
