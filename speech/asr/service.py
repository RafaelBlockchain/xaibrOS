from faster_whisper import WhisperModel
import tempfile
import soundfile as sf

class ASRService:
    def __init__(self):
        self.model = WhisperModel("base")

    def transcribe(self, audio_bytes):
        with tempfile.NamedTemporaryFile(suffix=".wav") as f:
            f.write(audio_bytes)
            f.flush()

            segments, _ = self.model.transcribe(f.name)
            text = ""

            for seg in segments:
                text += seg.text

            return text.strip()
