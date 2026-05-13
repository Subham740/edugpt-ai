from app.core.settings import settings


def speech_status() -> dict:
    return {
        "offline": True,
        "workspace": str(settings.speech_dir),
        "speech_to_text": [
            {"engine": "Whisper.cpp", "real_time": True, "installed": False},
            {"engine": "Faster-Whisper", "real_time": True, "installed": False},
            {"engine": "Vosk", "real_time": True, "installed": False},
        ],
        "text_to_speech": [
            {"engine": "Piper TTS", "multilingual": True, "installed": False},
            {"engine": "Coqui TTS", "multilingual": True, "installed": False},
        ],
        "wake_word": {"phrase": "Hey EduGPT", "offline": True, "installed": False},
        "voice_assistant": ["voice commands", "voice tutoring", "lecture narration", "spoken quizzes"],
        "languages": ["English", "Hindi", "Bengali", "Tamil", "Marathi", "Urdu"],
        "ui": ["live waveform", "microphone controls", "speech activity indicator", "audio streaming"],
        "pipelines": ["lecture transcription", "voice assistant", "audio notes", "classroom commands"],
    }
