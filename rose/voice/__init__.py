"""Voice subsystem: speech-to-text and text-to-speech via OpenAI APIs."""

from rose.voice.stt import transcribe_audio
from rose.voice.tts import synthesize_speech

__all__ = ["transcribe_audio", "synthesize_speech"]
